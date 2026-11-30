# Un único comando:  make        (tests + experimentos + gráficas)
PY ?= python3

all: test bench graficas

test:
	$(PY) tests/test_lcs.py

bench:
	$(PY) src/benchmark.py

graficas:
	$(PY) src/llamadas.py
	$(PY) src/graficas.py

rapido:       # versión corta (sin n=2000)
	$(PY) tests/test_lcs.py && $(PY) src/benchmark.py --rapido && $(PY) src/llamadas.py && $(PY) src/graficas.py
