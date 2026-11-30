import os, random, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from lcs import (lcs_recursivo, lcs_hirschberg, lcs_dinamico,
                 es_subsecuencia, longitud_lcs)

TODAS = [lcs_recursivo, lcs_hirschberg, lcs_dinamico]


class TestLCS(unittest.TestCase):
    def test_casos_limite(self):
        for f in TODAS:
            self.assertEqual(f("", ""), "")
            self.assertEqual(f("abc", ""), "")
            self.assertEqual(f("", "abc"), "")
            self.assertEqual(f("abc", "abc"), "abc")
            self.assertEqual(f("abc", "xyz"), "")
            self.assertEqual(f("a", "bab"), "a")

    def test_clasico(self):
        for f in TODAS:
            self.assertEqual(len(f("AGGTAB", "GXTXAYB")), 4)      # GTAB
            self.assertEqual(len(f("ABCBDAB", "BDCABA")), 4)      # CLRS

    def test_aleatorio_pequeno(self):
        rnd = random.Random(7)
        for _ in range(300):
            a = "".join(rnd.choice("ACGT") for _ in range(rnd.randint(0, 9)))
            b = "".join(rnd.choice("ACGT") for _ in range(rnd.randint(0, 9)))
            esperado = longitud_lcs(a, b)
            for f in TODAS:
                r = f(a, b)
                self.assertEqual(len(r), esperado, (f.__name__, a, b))
                self.assertTrue(es_subsecuencia(r, a) and es_subsecuencia(r, b))

    def test_B_y_C_aleatorio_medio(self):
        rnd = random.Random(11)
        for _ in range(60):
            a = "".join(rnd.choice("ACGT") for _ in range(rnd.randint(0, 120)))
            b = "".join(rnd.choice("ACGT") for _ in range(rnd.randint(0, 120)))
            esperado = longitud_lcs(a, b)
            for f in (lcs_hirschberg, lcs_dinamico):
                r = f(a, b)
                self.assertEqual(len(r), esperado)
                self.assertTrue(es_subsecuencia(r, a) and es_subsecuencia(r, b))

    def test_ejemplo_tema3(self):
        """Ejemplo del Entrenamiento 3 (Tema 3)."""
        A = "ACCGGTCGAGTGCGCGGAAGCCGGCCGAA"
        B = "GTCGTTCGGAATGCCGTTGCTCTGTAAA"
        esperado = longitud_lcs(A, B)
        print("LCS Tema 3 =", esperado)
        for f in (lcs_hirschberg, lcs_dinamico):
            r = f(A, B)
            self.assertEqual(len(r), esperado)
            self.assertTrue(es_subsecuencia(r, A) and es_subsecuencia(r, B))
        self.assertEqual(len(lcs_recursivo(A[:12], B[:12])), longitud_lcs(A[:12], B[:12]))


if __name__ == "__main__":
    unittest.main(verbosity=2)
