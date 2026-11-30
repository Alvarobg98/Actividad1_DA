# LCS: recursiva vs. Hirschberg (divide y conquista) vs. programación dinámica

Actividad 1 · Diseño avanzado de algoritmos

## Requisitos
* Python 3.9 o superior
* `matplotlib` (solo para las gráficas): `pip install matplotlib`
* No se usa ninguna librería de LCS. Los algoritmos solo usan la librería estándar.

## Ejecución (un único comando)
```bash
make            # tests + experimentos completos + gráficas  (≈ 6-8 min por los timeouts de la versión A)
make rapido     # versión corta (sin n = 2000)
```
Sin `make`: `python3 tests/test_lcs.py && python3 src/benchmark.py && python3 src/graficas.py`

## Estructura
```
src/lcs.py          Las tres versiones: lcs_recursivo (A), lcs_hirschberg (B), lcs_dinamico (C)
src/benchmark.py    Experimentos (tiempo CPU y pico de memoria, procesos aislados)
src/graficas.py     Gráficas y tablas a partir de resultados/resultados.csv
tests/test_lcs.py   Pruebas unitarias (casos límite, aleatorios, ejemplo del Tema 3)
resultados/         CSV, tablas y gráficas generadas
```
## Metodología de medida
* Tiempo: `time.process_time()` (CPU), mínimo de 7 ejecuciones, en un proceso hijo por medida.
* Memoria: pico de `tracemalloc` (memoria asignada por Python) en una ejecución aparte.
* Versión A: límite de 20 s por ejecución (la recursión sin memorización es exponencial).
* Cadenas aleatorias sobre {A,C,G,T} con semilla fija (2026): resultados reproducibles.
