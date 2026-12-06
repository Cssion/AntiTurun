"""
kalkulus/verifikasi.py
----------------------
Lapisan domain: turunkan F(x) lalu bandingkan dengan integran di x = 0, 1, 2.
"""

from sympy import latex, diff, simplify, zoo, nan, oo

from .konstanta import x, TITIK_UJI


def verifikasi(F, integran):
    """Bandingkan F'(t) dan f(t) untuk t = 0, 1, 2."""
    turunan = diff(F, x)
    baris = []
    for t in TITIK_UJI:
        nilai_turunan = turunan.subs(x, t)
        nilai_integran = integran.subs(x, t)
        # Titik di mana fungsi tak terdefinisi dilewati (mis. 1/x di x = 0)
        if nilai_turunan.has(zoo, nan, oo) or nilai_integran.has(zoo, nan, oo):
            status = "dilewati (tak terdefinisi)"
            selisih = "-"
        else:
            beda = simplify(nilai_turunan - nilai_integran)
            status = "cocok" if beda == 0 else "tidak cocok"
            selisih = latex(beda)
        baris.append({
            "x": t,
            "turunan": latex(nilai_turunan),
            "integran": latex(nilai_integran),
            "selisih": selisih,
            "status": status,
        })
    ok = (all(b["status"] != "tidak cocok" for b in baris)
          and any(b["status"] == "cocok" for b in baris))
    return baris, ok
