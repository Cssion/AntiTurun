"""
test_kasus_uji.py
-----------------
Unit test untuk kalkulus_engine. Jalankan:  python -m unittest -v
"""

import unittest
from sympy import symbols, simplify, sympify

import kalkulus_engine as engine
from kalkulus_engine import InputTidakDidukung

x = symbols("x")


def sama(teks_F, harapan):
    """True jika ekspresi F (berupa teks) sama dengan ekspresi harapan."""
    return simplify(sympify(teks_F) - harapan) == 0


class TestIntegralDasar(unittest.TestCase):
    def test_polinomial(self):
        # ∫(3x² − 2x)dx = x³ − x² + C
        h = engine.hitung({"jenis": "dasar", "koefisien": "3,-2,0"})
        self.assertTrue(sama(h["F_str"], x**3 - x**2))
        self.assertTrue(h["hasil_latex"].endswith("+ C"))   # tak tentu -> ada C
        self.assertTrue(h["verifikasi_ok"])

    def test_batas_terbalik(self):
        # ∫ dari 2 ke 0 dari x dx = -2 (batas terbalik)
        h = engine.hitung({"jenis": "dasar", "koefisien": "1,0",
                           "batas_bawah": "2", "batas_atas": "0"})
        self.assertEqual(h["nilai_tentu_str"], "-2")

    def test_tentu_tanpa_konstanta_c(self):
        h = engine.hitung({"jenis": "dasar", "koefisien": "3,-2,0",
                           "batas_bawah": "0", "batas_atas": "1"})
        self.assertNotIn("C", h["hasil_latex"])
        self.assertEqual(h["nilai_tentu_str"], "0")          # 1 - 1 = 0


class TestSubstitusi(unittest.TestCase):
    def test_linear(self):
        # ∫(2x+3)^5 dx = (2x+3)^6 / 12
        h = engine.hitung({"jenis": "substitusi_linear", "a": "2", "b": "3", "n": "5"})
        self.assertTrue(sama(h["F_str"], (2*x + 3)**6 / 12))
        self.assertTrue(h["verifikasi_ok"])

    def test_linear_tentu(self):
        # (5^6 - 3^6)/12 = 3724/3
        h = engine.hitung({"jenis": "substitusi_linear", "a": "2", "b": "3", "n": "5",
                           "batas_bawah": "0", "batas_atas": "1"})
        self.assertEqual(h["nilai_tentu_str"], "3724/3")

    def test_kuadrat(self):
        # ∫x(x²+1)³ dx = (x²+1)^4 / 8
        h = engine.hitung({"jenis": "substitusi_kuadrat", "a": "1", "b": "1", "n": "3"})
        self.assertTrue(sama(h["F_str"], (x**2 + 1)**4 / 8))
        self.assertTrue(h["verifikasi_ok"])

    def test_kuadrat_tentu(self):
        # (2^4 - 1^4)/8 = 15/8
        h = engine.hitung({"jenis": "substitusi_kuadrat", "a": "1", "b": "1", "n": "3",
                           "batas_bawah": "0", "batas_atas": "1"})
        self.assertEqual(h["nilai_tentu_str"], "15/8")


class TestParsial(unittest.TestCase):
    def test_tak_tentu(self):
        h = engine.hitung({"jenis": "parsial", "a": "1", "b": "1", "n": "2"})
        self.assertTrue(h["verifikasi_ok"])

    def test_tentu(self):
        # ∫0..1 x(x+1)^2 dx = 1/4 + 2/3 + 1/2 = 17/12
        h = engine.hitung({"jenis": "parsial", "a": "1", "b": "1", "n": "2",
                           "batas_bawah": "0", "batas_atas": "1"})
        self.assertEqual(h["nilai_tentu_str"], "17/12")


class TestInputDitolak(unittest.TestCase):
    def test_n_minus_satu_substitusi(self):
        for jenis in ("substitusi_linear", "substitusi_kuadrat"):
            with self.assertRaises(InputTidakDidukung):
                engine.hitung({"jenis": jenis, "a": "2", "b": "3", "n": "-1"})

    def test_n_minus_dua_parsial(self):
        with self.assertRaises(InputTidakDidukung):
            engine.hitung({"jenis": "parsial", "a": "1", "b": "1", "n": "-2"})

    def test_a_nol(self):
        with self.assertRaises(InputTidakDidukung):
            engine.hitung({"jenis": "substitusi_linear", "a": "0", "b": "3", "n": "2"})

    def test_n_bukan_bulat(self):
        with self.assertRaises(InputTidakDidukung):
            engine.hitung({"jenis": "substitusi_linear", "a": "1", "b": "0", "n": "1/2"})

    def test_hanya_satu_batas(self):
        with self.assertRaises(InputTidakDidukung):
            engine.hitung({"jenis": "dasar", "koefisien": "1,0", "batas_bawah": "0"})

    def test_singularitas_di_selang(self):
        # ∫0..1 x^-2 dx tak terdefinisi di x = 0
        with self.assertRaises(InputTidakDidukung):
            engine.hitung({"jenis": "substitusi_linear", "a": "1", "b": "0", "n": "-2",
                           "batas_bawah": "0", "batas_atas": "1"})

    def test_koefisien_bukan_angka(self):
        with self.assertRaises(InputTidakDidukung):
            engine.hitung({"jenis": "dasar", "koefisien": "3,abc"})


if __name__ == "__main__":
    unittest.main()
