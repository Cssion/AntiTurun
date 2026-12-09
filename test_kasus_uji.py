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


# ======================================================================
# STUDI KASUS DARI SPESIFIKASI (dipetakan ke Fitur Wajib 1-5)
# ======================================================================
class TestSesuaiSpesifikasi(unittest.TestCase):
    """Satu kelas yang menelusuri tabel CONTOH dan KASUS UJI WAJIB pada spesifikasi."""

    # --- Contoh 1: integral dasar --------------------------------------
    def test_contoh1_tak_tentu(self):
        h = engine.hitung({"jenis": "dasar", "koefisien": "3,-2,0"})
        self.assertTrue(sama(h["F_str"], x**3 - x**2))
        self.assertEqual(h["hasil_latex"], "x^{3} - x^{2} + C")

    def test_contoh1_tentu_0_sampai_2(self):
        # F(2) - F(0) = (8 - 4) - 0 = 4
        h = engine.hitung({"jenis": "dasar", "koefisien": "3,-2,0",
                           "batas_bawah": "0", "batas_atas": "2"})
        self.assertEqual(h["nilai_tentu_str"], "4")
        self.assertNotIn("C", h["hasil_latex"])

    # --- Contoh 2: substitusi 2 ----------------------------------------
    def test_contoh2_tak_tentu_dan_pilihan_u(self):
        h = engine.hitung({"jenis": "substitusi_kuadrat", "a": "1", "b": "1", "n": "3"})
        self.assertTrue(sama(h["F_str"], (x**2 + 1)**4 / 8))
        # Fitur 2: pemilihan u tampil pada langkah pertama (u = x^2 + 1)
        self.assertIn("u = x^{2} + 1", h["langkah"][0]["latex"])

    def test_contoh2_tentu_dan_perubahan_batas(self):
        h = engine.hitung({"jenis": "substitusi_kuadrat", "a": "1", "b": "1", "n": "3",
                           "batas_bawah": "0", "batas_atas": "1"})
        self.assertEqual(h["nilai_tentu_str"], "15/8")
        # Fitur 2: perubahan batas x=0 -> u=1 dan x=1 -> u=2
        judul = [l["judul"] for l in h["langkah"]]
        self.assertTrue(any("Perubahan batas" in j for j in judul))
        langkah_batas = next(l for l in h["langkah"] if "Perubahan batas" in l["judul"])
        self.assertIn("u=1", langkah_batas["latex"])
        self.assertIn("u=2", langkah_batas["latex"])

    # --- Contoh 3: parsial, n = 1 --------------------------------------
    def test_contoh3_parsial_hasil_persis_dan_setara(self):
        h = engine.hitung({"jenis": "parsial", "a": "1", "b": "1", "n": "1"})
        # Hasil pada spesifikasi: x(x+1)^2/2 - (x+1)^3/6 + C
        self.assertTrue(sama(h["F_str"], x*(x + 1)**2 / 2 - (x + 1)**3 / 6))
        # Setara dengan x^3/3 + x^2/2 + C: selisihnya konstanta (diserap oleh C)
        selisih = simplify(sympify(h["F_str"]) - (x**3/3 + x**2/2))
        self.assertTrue(selisih.is_number)

    def test_contoh3_langkah_memuat_u_dan_dv(self):
        h = engine.hitung({"jenis": "parsial", "a": "1", "b": "1", "n": "1"})
        self.assertIn("Pilih u dan dv", h["langkah"][0]["judul"])
        self.assertIn("dv", h["langkah"][0]["latex"])

    # --- Kasus uji wajib -----------------------------------------------
    def test_wajib_batas_terbalik_hasil_minus_2(self):
        h = engine.hitung({"jenis": "dasar", "koefisien": "1,0",
                           "batas_bawah": "2", "batas_atas": "0"})
        self.assertEqual(h["nilai_tentu_str"], "-2")

    def test_wajib_verifikasi_pada_x_0_1_2(self):
        h = engine.hitung({"jenis": "substitusi_kuadrat", "a": "1", "b": "1", "n": "3"})
        self.assertEqual([b["x"] for b in h["verifikasi"]], [0, 1, 2])
        self.assertTrue(all(b["status"] == "cocok" for b in h["verifikasi"]))
        self.assertTrue(h["verifikasi_ok"])

    # --- Fitur 5: penolakan harus disertai penjelasan -------------------
    def test_fitur5_n_minus_1_ditolak_dengan_penjelasan(self):
        with self.assertRaises(InputTidakDidukung) as konteks:
            engine.hitung({"jenis": "substitusi_linear", "a": "2", "b": "3", "n": "-1"})
        pesan = str(konteks.exception)
        self.assertIn("n = -1", pesan)
        self.assertIn("logaritma", pesan)


class TestApiHttp(unittest.TestCase):
    """Uji lewat HTTP seperti yang dilakukan UI: 200 untuk soal valid, 400 + pesan untuk ditolak."""

    def setUp(self):
        import app as aplikasi
        self.klien = aplikasi.app.test_client()

    def test_halaman_utama(self):
        self.assertEqual(self.klien.get("/").status_code, 200)

    def test_soal_valid_status_200(self):
        r = self.klien.post("/api/hitung", json={"jenis": "dasar", "koefisien": "3,-2,0",
                                                  "batas_bawah": "0", "batas_atas": "2"})
        self.assertEqual(r.status_code, 200)
        self.assertEqual(r.get_json()["nilai_tentu_str"], "4")

    def test_input_ditolak_status_400_dengan_pesan(self):
        r = self.klien.post("/api/hitung", json={"jenis": "substitusi_linear",
                                                  "a": "2", "b": "3", "n": "-1"})
        self.assertEqual(r.status_code, 400)
        self.assertIn("n = -1", r.get_json()["error"])

    def test_json_kosong_tidak_membuat_server_error(self):
        r = self.klien.post("/api/hitung", data="bukan json", content_type="text/plain")
        self.assertEqual(r.status_code, 400)


# ======================================================================
# FITUR PENGALI k (opsional) DI DEPAN INTEGRAN
# ======================================================================
class TestPengaliK(unittest.TestCase):
    """k opsional pada substitusi & parsial: 6(2x+1)^2, 4x(x^2+1), dst."""

    def test_6_kali_2x_plus_1_kuadrat(self):
        # 6 * (2x+1)^3 / 6 = (2x+1)^3
        h = engine.hitung({"jenis": "substitusi_linear", "k": "6", "a": "2", "b": "1", "n": "2"})
        self.assertTrue(sama(h["F_str"], (2*x + 1)**3))
        self.assertTrue(h["verifikasi_ok"])

    def test_6_kali_2x_plus_1_tentu(self):
        # sama dengan integral dasar 24x^2 + 24x + 6 pada [0,1] = 26
        h = engine.hitung({"jenis": "substitusi_linear", "k": "6", "a": "2", "b": "1", "n": "2",
                           "batas_bawah": "0", "batas_atas": "1"})
        self.assertEqual(h["nilai_tentu_str"], "26")

    def test_4x_kali_x2_plus_1(self):
        h = engine.hitung({"jenis": "substitusi_kuadrat", "k": "4", "a": "1", "b": "1", "n": "1"})
        self.assertTrue(sama(h["F_str"], (x**2 + 1)**2))
        self.assertTrue(h["verifikasi_ok"])

    def test_4x_kali_x2_plus_1_tentu(self):
        h = engine.hitung({"jenis": "substitusi_kuadrat", "k": "4", "a": "1", "b": "1", "n": "1",
                           "batas_bawah": "0", "batas_atas": "1"})
        self.assertEqual(h["nilai_tentu_str"], "3")

    def test_parsial_dengan_k(self):
        # 2 * 17/12 = 17/6
        h = engine.hitung({"jenis": "parsial", "k": "2", "a": "1", "b": "1", "n": "2",
                           "batas_bawah": "0", "batas_atas": "1"})
        self.assertEqual(h["nilai_tentu_str"], "17/6")
        self.assertTrue(h["verifikasi_ok"])

    def test_k_negatif_dan_pecahan(self):
        h = engine.hitung({"jenis": "substitusi_linear", "k": "-3", "a": "2", "b": "1", "n": "2"})
        self.assertTrue(sama(h["F_str"], -(2*x + 1)**3 / 2))
        h = engine.hitung({"jenis": "substitusi_linear", "k": "1/2", "a": "2", "b": "1", "n": "2"})
        self.assertTrue(sama(h["F_str"], (2*x + 1)**3 / 12))
        self.assertTrue(h["verifikasi_ok"])

    def test_k_kosong_atau_1_sama_dengan_tanpa_k(self):
        dasar = {"jenis": "substitusi_linear", "a": "2", "b": "3", "n": "5"}
        tanpa = engine.hitung(dasar)
        for nilai in ("", "  ", "1", None):
            dengan = engine.hitung(dict(dasar, k=nilai))
            self.assertEqual(dengan["F_str"], tanpa["F_str"])
            self.assertEqual([l["judul"] for l in dengan["langkah"]],
                             [l["judul"] for l in tanpa["langkah"]])

    def test_langkah_keluarkan_dan_kalikan_k(self):
        h = engine.hitung({"jenis": "substitusi_linear", "k": "6", "a": "2", "b": "1", "n": "2"})
        judul = [l["judul"] for l in h["langkah"]]
        self.assertEqual(judul[0], "Keluarkan konstanta k")
        self.assertIn("Kalikan kembali dengan k", judul)

    def test_k_nol_ditolak(self):
        with self.assertRaises(InputTidakDidukung):
            engine.hitung({"jenis": "substitusi_linear", "k": "0", "a": "2", "b": "1", "n": "2"})

    def test_k_bukan_angka_ditolak(self):
        with self.assertRaises(InputTidakDidukung):
            engine.hitung({"jenis": "parsial", "k": "abc", "a": "1", "b": "1", "n": "2"})

    def test_k_tetap_menolak_n_minus_1(self):
        with self.assertRaises(InputTidakDidukung):
            engine.hitung({"jenis": "substitusi_linear", "k": "6", "a": "2", "b": "3", "n": "-1"})

    def test_k_lewat_api(self):
        import app as aplikasi
        r = aplikasi.app.test_client().post(
            "/api/hitung", json={"jenis": "substitusi_linear", "k": "6", "a": "2", "b": "1", "n": "2"})
        self.assertEqual(r.status_code, 200)
        self.assertTrue(r.get_json()["verifikasi_ok"])


if __name__ == "__main__":
    unittest.main()
