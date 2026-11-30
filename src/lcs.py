"""
Tres algoritmos para la subsecuencia común más larga (LCS).

    A) lcs_recursivo   -> recursión directa, sin memorización.   O(2^(m+n)) tiempo
    B) lcs_hirschberg  -> divide y conquista (Hirschberg, 1975).  O(m·n) tiempo, O(min(m,n)) espacio
    C) lcs_dinamico    -> programación dinámica tabular.          O(m·n) tiempo, O(m·n) espacio

Todas devuelven la propia subsecuencia (str), no solo su longitud.
No se usa ninguna librería específica de LCS.
"""
from typing import List


# --------------------------------------------------------------------------
# Versión A: recursión directa (sin memorización)
# --------------------------------------------------------------------------
def lcs_recursivo(a: str, b: str) -> str:
    """
    L(i, j) = ""                                   si i = 0 o j = 0
    L(i, j) = L(i-1, j-1) + a[i-1]                 si a[i-1] == b[j-1]
    L(i, j) = la más larga de L(i-1, j), L(i, j-1) en otro caso

    Recurrencia del coste en el peor caso (a[i] != b[j] siempre), con s = i + j:
        T(s) = 2·T(s-1) + c   ->   (x-2)(x-1) = 0   ->   T(s) = Θ(2^s)
    """
    def rec(i: int, j: int) -> str:
        if i == 0 or j == 0:
            return ""
        if a[i - 1] == b[j - 1]:
            return rec(i - 1, j - 1) + a[i - 1]
        x = rec(i - 1, j)
        y = rec(i, j - 1)
        return x if len(x) >= len(y) else y

    return rec(len(a), len(b))


# --------------------------------------------------------------------------
# Versión C: programación dinámica tabular
# --------------------------------------------------------------------------
def lcs_dinamico(a: str, b: str) -> str:
    """
    Tabla L[(m+1) x (n+1)], L[i][j] = longitud de la LCS de a[:i] y b[:j].
    Se rellena por filas (arriba->abajo, izquierda->derecha) y la
    subsecuencia se reconstruye recorriendo la tabla desde L[m][n].
    """
    m, n = len(a), len(b)
    L = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(1, m + 1):
        ai = a[i - 1]
        fila, previa = L[i], L[i - 1]
        for j in range(1, n + 1):
            if ai == b[j - 1]:
                fila[j] = previa[j - 1] + 1
            else:
                fila[j] = previa[j] if previa[j] >= fila[j - 1] else fila[j - 1]

    # Reconstrucción de la solución (paso 4 de la programación dinámica)
    res: List[str] = []
    i, j = m, n
    while i > 0 and j > 0:
        if a[i - 1] == b[j - 1]:
            res.append(a[i - 1])
            i -= 1
            j -= 1
        elif L[i - 1][j] >= L[i][j - 1]:
            i -= 1
        else:
            j -= 1
    return "".join(reversed(res))


# --------------------------------------------------------------------------
# Versión B: Hirschberg (divide y conquista con espacio lineal)
# --------------------------------------------------------------------------
def _fila_lcs(a: str, b: str) -> List[int]:
    """Última fila de la tabla DP de (a, b) usando solo dos filas: O(len(b)) espacio."""
    n = len(b)
    previa = [0] * (n + 1)
    for ai in a:
        actual = [0] * (n + 1)
        for j in range(1, n + 1):
            if ai == b[j - 1]:
                actual[j] = previa[j - 1] + 1
            else:
                actual[j] = previa[j] if previa[j] >= actual[j - 1] else actual[j - 1]
        previa = actual
    return previa


def lcs_hirschberg(a: str, b: str) -> str:
    """
    DIVIDE:    se parte a por la mitad: a = a1 + a2.
    CONQUISTA: se halla el punto de corte k de b que maximiza
               LCS(a1, b[:k]) + LCS(a2, b[k:])  con dos pasadas de espacio lineal
               (una hacia delante sobre a1 y otra hacia atrás sobre a2 invertida).
    COMBINA:   lcs(a1, b[:k]) + lcs(a2, b[k:]).

    T(m, n) = T(m/2, k) + T(m/2, n-k) + c·m·n  ->  O(m·n)   (serie geométrica, <= 2·c·m·n)
    Espacio: O(n) para las filas + O(log m) de pila de recursión.
    """
    m, n = len(a), len(b)
    if m == 0 or n == 0:
        return ""
    if m == 1:                       # caso base: un solo símbolo
        return a if a in b else ""

    mid = m // 2
    a1, a2 = a[:mid], a[mid:]
    izq = _fila_lcs(a1, b)                       # LCS(a1, b[:k]) para todo k
    der = _fila_lcs(a2[::-1], b[::-1])           # LCS(a2, b[k:]) = der[n-k]

    k = max(range(n + 1), key=lambda t: izq[t] + der[n - t])   # corte óptimo
    return lcs_hirschberg(a1, b[:k]) + lcs_hirschberg(a2, b[k:])


# --------------------------------------------------------------------------
# Utilidades de verificación
# --------------------------------------------------------------------------
def es_subsecuencia(s: str, t: str) -> bool:
    """True si s es subsecuencia de t."""
    it = iter(t)
    return all(c in it for c in s)


def longitud_lcs(a: str, b: str) -> int:
    """Longitud de la LCS con DP de dos filas (oráculo para los tests)."""
    return _fila_lcs(a, b)[-1]


ALGORITMOS = {
    "A": ("Recursiva directa", lcs_recursivo),
    "B": ("Hirschberg (D&C)", lcs_hirschberg),
    "C": ("Prog. dinámica", lcs_dinamico),
}
