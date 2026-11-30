"""
Número EXACTO de llamadas recursivas que haría la versión A (sin ejecutarla).
Se calcula con una tabla DP: N(i,j) = 1                       si i=0 o j=0
                                   N(i,j) = 1 + N(i-1,j-1)     si a[i-1]==b[j-1]
                                   N(i,j) = 1 + N(i-1,j) + N(i,j-1)  en otro caso
Usa las mismas cadenas (misma semilla) que benchmark.py.
"""
import csv, os, random, sys
sys.path.insert(0, os.path.dirname(__file__))
from benchmark import cadena, SEMILLA, TAMANOS, TAMANOS_A, OUT


def llamadas(a, b):
    m, n = len(a), len(b)
    prev = [1] * (n + 1)
    for i in range(1, m + 1):
        cur = [1] * (n + 1)
        for j in range(1, n + 1):
            cur[j] = 1 + (prev[j - 1] if a[i - 1] == b[j - 1] else prev[j] + cur[j - 1])
        prev = cur
    return prev[n]


def main():
    filas = []
    for exp, tams in (("principal", TAMANOS), ("escalado_A", TAMANOS_A)):
        rnd = random.Random(SEMILLA)
        for n in tams:
            a, b = cadena(n, rnd), cadena(n, rnd)
            c = llamadas(a, b)
            filas.append({"exp": exp, "n": n, "llamadas": str(c), "digitos": len(str(c))})
            print(exp, n, f"~10^{len(str(c)) - 1}")
    with open(os.path.join(OUT, "llamadas.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["exp", "n", "llamadas", "digitos"])
        w.writeheader(); w.writerows(filas)


if __name__ == "__main__":
    main()
