"""
Experimentos: tiempo de CPU y memoria máxima de las tres versiones de LCS.

* Cada medida se hace en un proceso hijo independiente (aislamiento + timeout).
* Tiempo  -> time.process_time() (CPU del proceso), sin tracemalloc activo.
* Memoria -> pico de tracemalloc (bytes asignados por Python) en una ejecución aparte.
* Cadenas -> ADN aleatorio (ACGT) con semilla fija (reproducible).
"""
import csv, os, random, sys, time, tracemalloc, json
import multiprocessing as mp

sys.path.insert(0, os.path.dirname(__file__))
sys.setrecursionlimit(100000)
from lcs import ALGORITMOS, es_subsecuencia

OUT = os.path.join(os.path.dirname(__file__), "..", "resultados")
TIMEOUT = 20          # segundos máx. para la versión A
SEMILLA = 2026
TAMANOS = [10, 100, 250, 500, 1000, 2000]          # parejas (n, n) de longitud creciente
TAMANOS_A = [4, 6, 8, 10, 12, 14, 16, 18]                  # escalado exponencial de la versión A


def cadena(n, rnd):
    return "".join(rnd.choice("ACGT") for _ in range(n))


def _worker(clave, a, b, modo, q):
    f = ALGORITMOS[clave][1]
    try:
        if modo == "tiempo":
            t0 = time.process_time()
            r = f(a, b)
            t = time.process_time() - t0
            q.put({"ok": True, "t": t, "len": len(r), "valida": es_subsecuencia(r, a) and es_subsecuencia(r, b)})
        else:
            tracemalloc.start()
            r = f(a, b)
            _, pico = tracemalloc.get_traced_memory()
            tracemalloc.stop()
            q.put({"ok": True, "mem": pico, "len": len(r)})
    except RecursionError:
        q.put({"ok": False, "motivo": "RecursionError"})
    except MemoryError:
        q.put({"ok": False, "motivo": "MemoryError"})


def medir(clave, a, b, modo, timeout):
    q = mp.Queue()
    p = mp.Process(target=_worker, args=(clave, a, b, modo, q))
    p.start()
    p.join(timeout)
    if p.is_alive():
        p.terminate(); p.join()
        return {"ok": False, "motivo": f"timeout>{timeout}s"}
    return q.get() if not q.empty() else {"ok": False, "motivo": "error"}


def experimento(tamanos, claves, repeticiones, timeout_A, etiqueta):
    rnd = random.Random(SEMILLA)
    filas = []
    for n in tamanos:
        a, b = cadena(n, rnd), cadena(n, rnd)
        for c in claves:
            to = timeout_A if c == "A" else 600
            ts, lens, valida, fallo = [], set(), True, None
            for _ in range(repeticiones):
                r = medir(c, a, b, "tiempo", to)
                if not r["ok"]:
                    fallo = r["motivo"]; break
                ts.append(r["t"]); lens.add(r["len"]); valida &= r["valida"]
            if fallo:
                fila = dict(exp=etiqueta, n=n, alg=c, t_s="", mem_kib="", lcs="", valida="", nota=fallo)
            else:
                m = medir(c, a, b, "mem", to)
                ts.sort()
                fila = dict(exp=etiqueta, n=n, alg=c, t_s=f"{ts[0]:.6f}",
                            mem_kib=f"{m['mem']/1024:.1f}", lcs=lens.pop(),
                            valida=valida, nota="")
            print(fila, flush=True)
            filas.append(fila)
    return filas


def main():
    os.makedirs(OUT, exist_ok=True)
    rapido = "--rapido" in sys.argv
    tam = [10, 100, 250, 500, 1000] if rapido else TAMANOS
    filas = experimento(tam, ["A", "B", "C"], 7, TIMEOUT, "principal")
    filas += experimento(TAMANOS_A, ["A", "B", "C"], 1, 120, "escalado_A")
    with open(os.path.join(OUT, "resultados.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["exp", "n", "alg", "t_s", "mem_kib", "lcs", "valida", "nota"])
        w.writeheader(); w.writerows(filas)
    print("CSV escrito en resultados/resultados.csv")


if __name__ == "__main__":
    main()
