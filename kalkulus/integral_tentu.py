"""
kalkulus/integral_tentu.py
--------------------------
Lapisan domain: pemeriksaan singularitas dan perhitungan F(b) - F(a).
"""

from sympy import latex, simplify, Interval, solveset, S

from .konstanta import x, InputTidakDidukung, langkah


def periksa_singularitas(hasil, batas):
    """Tolak jika n < 0 dan basis bernilai 0 di dalam selang integrasi."""
    basis, n = hasil["basis"], hasil["n"]
    if basis is None or n >= 0:
        return
    lo, hi = batas
    selang = Interval(min(lo, hi), max(lo, hi))
    if solveset(basis, x, selang) != S.EmptySet:   # ada akar di dalam selang
        raise InputTidakDidukung(
            "Integran tak terdefinisi di dalam selang batas (penyebut bernilai 0), "
            "sehingga integral tentu tidak dapat dihitung."
        )


def hitung_tentu(F, batas, daftar_langkah):
    """Hitung F(b) - F(a) dan tambahkan langkahnya."""
    lo, hi = batas
    F_hi = F.subs(x, hi)
    F_lo = F.subs(x, lo)
    nilai = simplify(F_hi - F_lo)

    catatan = ""
    if lo > hi:
        catatan = ("Batas bawah lebih besar dari batas atas, sehingga hasilnya "
                   "berlawanan tanda dari integral dengan batas yang diurutkan.")
    daftar_langkah.append(langkah(
        "Integral tentu: F(b) − F(a)",
        r"\left[" + latex(F) + r"\right]_{" + latex(lo) + "}^{" + latex(hi) + "}"
        + " = " + latex(F_hi) + r" - \left(" + latex(F_lo) + r"\right) = " + latex(nilai),
        catatan))
    return nilai
