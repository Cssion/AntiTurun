"""
kalkulus_engine.py
------------------
SERVICE LAYER (fasad). Satu-satunya pintu masuk dari lapisan presentasi (app.py)
ke lapisan domain (paket kalkulus/). Fungsi hitung() hanya mengatur alur:

  1. validasi input         -> kalkulus.validasi
  2. selesaikan per jenis   -> kalkulus.penyelesai
  3. integral tentu         -> kalkulus.integral_tentu
  4. verifikasi turunan     -> kalkulus.verifikasi
  5. susun hasil JSON
"""

from sympy import latex

from kalkulus.konstanta import JENIS_LABEL, InputTidakDidukung, x, TITIK_UJI   # noqa: F401
from kalkulus.validasi import baca_batas
from kalkulus.penyelesai import (
    selesaikan_dasar, selesaikan_substitusi_linear,
    selesaikan_substitusi_kuadrat, selesaikan_parsial,
)
from kalkulus.integral_tentu import periksa_singularitas, hitung_tentu
from kalkulus.verifikasi import verifikasi


def hitung(data):
    """Terima dict input dari UI, kembalikan dict hasil siap di-JSON-kan."""
    jenis = data.get("jenis")
    if jenis not in JENIS_LABEL:
        raise InputTidakDidukung("Jenis integral tidak dikenal.")

    batas = baca_batas(data.get("batas_bawah"), data.get("batas_atas"))

    # Pilih penyelesai sesuai jenis
    if jenis == "dasar":
        hasil = selesaikan_dasar(data)
    elif jenis == "substitusi_linear":
        hasil = selesaikan_substitusi_linear(data, batas)
    elif jenis == "substitusi_kuadrat":
        hasil = selesaikan_substitusi_kuadrat(data, batas)
    else:
        hasil = selesaikan_parsial(data, batas)

    integran, F, daftar = hasil["integran"], hasil["F"], hasil["langkah"]

    # Integral tentu (jika batas diisi)
    nilai_tentu = None
    if batas:
        periksa_singularitas(hasil, batas)
        nilai_tentu = hitung_tentu(F, batas, daftar)

    # Verifikasi hasil
    tabel, ok = verifikasi(F, integran)

    # Konstanta C hanya untuk integral tak tentu
    hasil_tak_tentu = latex(F) + " + C"
    if batas:
        lo, hi = batas
        soal = r"\int_{" + latex(lo) + "}^{" + latex(hi) + "} " + latex(integran) + r"\,dx"
    else:
        soal = r"\int " + latex(integran) + r"\,dx"

    return {
        "jenis_label": JENIS_LABEL[jenis],
        "soal_latex": soal,
        "langkah": daftar,
        "tentu": batas is not None,
        # Tampilkan C hanya di hasil tak tentu
        "hasil_latex": (latex(nilai_tentu) if batas else hasil_tak_tentu),
        "F_latex": latex(F),
        "F_str": str(F),
        "nilai_tentu_str": str(nilai_tentu) if nilai_tentu is not None else None,
        "verifikasi": tabel,
        "verifikasi_ok": ok,
    }
