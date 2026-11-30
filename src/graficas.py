"""Genera tablas (Markdown) y gráficas a partir de resultados/resultados.csv"""
import csv, os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

OUT = os.path.join(os.path.dirname(__file__), "..", "resultados")
NOM = {"A": "A · Recursiva", "B": "B · Hirschberg", "C": "C · Prog. dinámica"}
COL = {"A": "#c0392b", "B": "#2471a3", "C": "#1e8449"}
MK = {"A": "o", "B": "s", "C": "^"}


def leer():
    with open(os.path.join(OUT, "resultados.csv")) as f:
        return list(csv.DictReader(f))


def serie(rows, exp, alg, campo):
    xs, ys = [], []
    for r in rows:
        if r["exp"] == exp and r["alg"] == alg and r[campo] != "":
            xs.append(int(r["n"])); ys.append(float(r[campo]))
    return xs, ys


def grafica(rows, exp, campo, ylabel, fichero, titulo, logx=True):
    plt.figure(figsize=(5.6, 3.5))
    for a in "ABC":
        x, y = serie(rows, exp, a, campo)
        if x:
            plt.plot(x, y, marker=MK[a], color=COL[a], label=NOM[a], lw=1.6)
    if exp == "principal":
        plt.annotate("A: timeout (>20 s) para n ≥ 100", xy=(0.04, 0.04), xycoords="axes fraction",
                     fontsize=7.5, color=COL["A"])
    plt.yscale("log")
    if logx: plt.xscale("log")
    plt.xlabel("Longitud n de cada cadena"); plt.ylabel(ylabel); plt.title(titulo, fontsize=10)
    plt.grid(True, which="both", alpha=.3); plt.legend(fontsize=8); plt.tight_layout()
    plt.savefig(os.path.join(OUT, fichero), dpi=200); plt.close()


def main():
    rows = leer()
    grafica(rows, "principal", "t_s", "Tiempo de CPU (s)", "tiempo.png", "Tiempo de CPU, mínimo de 7 ejecuciones (log-log)")
    grafica(rows, "principal", "mem_kib", "Pico de memoria (KiB)", "memoria.png", "Memoria máxima (escala log-log)")
    grafica(rows, "escalado_A", "t_s", "Tiempo de CPU (s)", "escalado_A.png",
            "Crecimiento exponencial de la versión A", logx=False)
    # tabla markdown
    with open(os.path.join(OUT, "tablas.md"), "w") as f:
        for exp in ("principal", "escalado_A"):
            f.write(f"## {exp}\n\n| n | alg | t (s) | mem (KiB) | |LCS| | nota |\n|---|---|---|---|---|---|\n")
            for r in rows:
                if r["exp"] == exp:
                    f.write(f"| {r['n']} | {r['alg']} | {r['t_s']} | {r['mem_kib']} | {r['lcs']} | {r['nota']} |\n")
            f.write("\n")
    print("Gráficas y tablas generadas en resultados/")


if __name__ == "__main__":
    main()
