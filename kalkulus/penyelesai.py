"""
kalkulus/penyelesai.py
----------------------
Lapisan domain: penyelesaian tiap jenis integral (dasar, substitusi, parsial).
Setiap fungsi mengembalikan dict: integran, F, langkah, basis, n.
'basis' = bentuk yang tidak boleh nol bila n negatif (dipakai cek singularitas).

Templat substitusi dan parsial menerima pengali k opsional di depan integran
(contoh: 6(2x+1)^2 -> k = 6). Jika k kosong, dianggap 1 dan hasilnya sama seperti sebelumnya.
"""

from sympy import latex, Add, Integer

from .konstanta import x, InputTidakDidukung, langkah
from .validasi import ke_angka, ke_bilangan_bulat


# ----------------------------------------------------------------------
# Pengali k (opsional) di depan integran
# ----------------------------------------------------------------------
def baca_pengali(data):
    """Baca pengali k. Kosong = 1. Nol ditolak karena integrannya menjadi 0."""
    teks = data.get("k")
    if teks is None or str(teks).strip() == "":
        return Integer(1)
    k = ke_angka(teks, "Pengali k")
    if k == 0:
        raise InputTidakDidukung("Pengali k tidak boleh 0 (integrannya menjadi 0).")
    return k


def langkah_keluarkan_k(k, integran, inti):
    """Langkah awal: konstanta k dikeluarkan dari integral."""
    return langkah(
        "Keluarkan konstanta k",
        r"\int " + latex(integran) + r"\,dx = " + latex(k) + r"\int " + latex(inti) + r"\,dx",
        "Konstanta pengali boleh dikeluarkan dari integral, lalu dikalikan kembali di akhir.")


def langkah_kalikan_k(k, F0, F):
    """Langkah akhir: hasil tanpa k dikalikan kembali dengan k."""
    return langkah(
        "Kalikan kembali dengan k",
        "F(x) = " + latex(k) + r"\cdot\left(" + latex(F0) + r"\right) = " + latex(F))


def selesaikan_dasar(data):
    """Integral dasar: polinomial dengan kaidah pangkat per suku."""
    teks = str(data.get("koefisien", "")).strip()
    if teks == "":
        raise InputTidakDidukung("Koefisien wajib diisi (contoh: 3,-2,0).")

    # Koefisien ditulis dari pangkat tertinggi: "3,-2,0" => 3x^2 - 2x + 0
    koef = [ke_angka(k, "Koefisien") for k in teks.split(",")]
    if len(koef) > 8:
        raise InputTidakDidukung("Maksimal 8 koefisien (polinomial derajat 7).")

    derajat = len(koef) - 1
    suku = [c * x ** (derajat - i) for i, c in enumerate(koef) if c != 0]
    if not suku:
        raise InputTidakDidukung("Semua koefisien bernilai 0, tidak ada yang diintegralkan.")

    integran = Add(*suku)
    daftar = [langkah("Rumus kaidah pangkat",
                      r"\int x^k\,dx=\frac{x^{k+1}}{k+1}+C,\quad k\neq -1")]

    F = 0
    for s in suku:
        c, k = s.as_coeff_exponent(x)           # s = c * x^k
        Fs = c * x ** (k + 1) / (k + 1)          # k >= 0, jadi aman dari k = -1
        daftar.append(langkah(
            "Integralkan satu suku",
            r"\int " + latex(s) + r"\,dx = " + latex(Fs)))
        F += Fs

    daftar.append(langkah("Gabungkan semua suku", "F(x) = " + latex(F)))
    return {"integran": integran, "F": F, "langkah": daftar, "basis": None, "n": 0}


def selesaikan_substitusi_linear(data, batas):
    """Substitusi 1: integral (ax+b)^n dx dengan u = ax+b."""
    a = ke_angka(data.get("a"), "Koefisien a")
    b = ke_angka(data.get("b"), "Konstanta b")
    n = ke_bilangan_bulat(data.get("n"), "Pangkat n")
    k = baca_pengali(data)

    if a == 0:
        raise InputTidakDidukung("a tidak boleh 0 (bukan fungsi linear).")
    if n == -1:
        raise InputTidakDidukung(
            "n = -1 tidak didukung pada templat substitusi ini: hasilnya berbentuk "
            "logaritma ln|ax+b|, bukan rumus pangkat (n+1 = 0 membuat penyebut nol)."
        )

    basis = a * x + b
    inti = basis ** n                    # integran tanpa pengali k
    integran = k * inti
    F0 = basis ** (n + 1) / (a * (n + 1))
    F = k * F0
    nF = "F(x)" if k == 1 else "F_0(x)"

    daftar = [
        langkah("Pilih u dan hitung du",
                "u = " + latex(basis) + r",\quad du = " + latex(a) + r"\,dx"
                + r"\;\Rightarrow\; dx = \frac{du}{" + latex(a) + "}"),
        langkah("Ubah integral ke bentuk u",
                r"\int " + latex(inti) + r"\,dx = \frac{1}{" + latex(a)
                + r"}\int u^{" + latex(n) + r"}\,du"),
        langkah("Integralkan terhadap u",
                r"= \frac{1}{" + latex(a) + r"}\cdot\frac{u^{" + latex(n + 1) + "}}{"
                + latex(n + 1) + "}"),
        langkah("Substitusi balik u = " + str(basis).replace("**", "^"),
                nF + " = " + latex(F0)),
    ]
    if k != 1:
        daftar.insert(0, langkah_keluarkan_k(k, integran, inti))
        daftar.append(langkah_kalikan_k(k, F0, F))
    if batas:
        lo, hi = batas
        daftar.append(langkah(
            "Perubahan batas (jika dikerjakan dalam u)",
            "x=" + latex(lo) + r"\Rightarrow u=" + latex(basis.subs(x, lo))
            + r",\qquad x=" + latex(hi) + r"\Rightarrow u=" + latex(basis.subs(x, hi)),
            "Di aplikasi ini hasil akhir dihitung dari F(x) dengan batas x semula."))
    return {"integran": integran, "F": F, "langkah": daftar, "basis": basis, "n": n}


def selesaikan_substitusi_kuadrat(data, batas):
    """Substitusi 2: integral x(ax^2+b)^n dx dengan u = ax^2+b."""
    a = ke_angka(data.get("a"), "Koefisien a")
    b = ke_angka(data.get("b"), "Konstanta b")
    n = ke_bilangan_bulat(data.get("n"), "Pangkat n")
    k = baca_pengali(data)

    if a == 0:
        raise InputTidakDidukung("a tidak boleh 0 (u menjadi konstanta, du = 0).")
    if n == -1:
        raise InputTidakDidukung(
            "n = -1 tidak didukung pada templat substitusi ini: hasilnya berbentuk "
            "logaritma, bukan rumus pangkat (n+1 = 0)."
        )

    basis = a * x ** 2 + b
    inti = x * basis ** n                # integran tanpa pengali k
    integran = k * inti
    F0 = basis ** (n + 1) / (2 * a * (n + 1))
    F = k * F0
    nF = "F(x)" if k == 1 else "F_0(x)"

    daftar = [
        langkah("Pilih u dan hitung du",
                "u = " + latex(basis) + r",\quad du = " + latex(2 * a) + r"x\,dx"
                + r"\;\Rightarrow\; x\,dx = \frac{du}{" + latex(2 * a) + "}"),
        langkah("Ubah integral ke bentuk u",
                r"\int " + latex(inti) + r"\,dx = \frac{1}{" + latex(2 * a)
                + r"}\int u^{" + latex(n) + r"}\,du"),
        langkah("Integralkan terhadap u",
                r"= \frac{1}{" + latex(2 * a) + r"}\cdot\frac{u^{" + latex(n + 1) + "}}{"
                + latex(n + 1) + "}"),
        langkah("Substitusi balik", nF + " = " + latex(F0)),
    ]
    if k != 1:
        daftar.insert(0, langkah_keluarkan_k(k, integran, inti))
        daftar.append(langkah_kalikan_k(k, F0, F))
    if batas:
        lo, hi = batas
        daftar.append(langkah(
            "Perubahan batas (jika dikerjakan dalam u)",
            "x=" + latex(lo) + r"\Rightarrow u=" + latex(basis.subs(x, lo))
            + r",\qquad x=" + latex(hi) + r"\Rightarrow u=" + latex(basis.subs(x, hi)),
            "Di aplikasi ini hasil akhir dihitung dari F(x) dengan batas x semula."))
    return {"integran": integran, "F": F, "langkah": daftar, "basis": basis, "n": n}


def selesaikan_parsial(data, batas):
    """Parsial: integral x(ax+b)^n dx dengan u = x, dv = (ax+b)^n dx."""
    a = ke_angka(data.get("a"), "Koefisien a")
    b = ke_angka(data.get("b"), "Konstanta b")
    n = ke_bilangan_bulat(data.get("n"), "Pangkat n")
    k = baca_pengali(data)

    if a == 0:
        raise InputTidakDidukung("a tidak boleh 0.")
    if n in (-1, -2):
        raise InputTidakDidukung(
            "n = -1 dan n = -2 tidak didukung pada templat parsial ini: rumus memuat "
            "(n+1) dan (n+2) di penyebut, dan hasilnya melibatkan logaritma."
        )

    basis = a * x + b
    inti = x * basis ** n                # integran tanpa pengali k
    integran = k * inti
    v = basis ** (n + 1) / (a * (n + 1))                    # v = integral dv
    integral_v = basis ** (n + 2) / (a ** 2 * (n + 1) * (n + 2))   # integral v dx
    F0 = x * v - integral_v
    F = k * F0
    nF = "F(x)" if k == 1 else "F_0(x)"

    daftar = [
        langkah("Pilih u dan dv",
                "u = x,\\quad dv = " + latex(basis ** n) + r"\,dx"),
        langkah("Hitung du dan v",
                r"du = dx,\quad v = \int dv = " + latex(v)),
        langkah("Rumus parsial", r"\int u\,dv = uv - \int v\,du"),
        langkah("Hitung ∫ v du", r"\int v\,du = " + latex(integral_v)),
        langkah("Susun hasil", nF + r" = x\cdot\left(" + latex(v) + r"\right) - \left("
                + latex(integral_v) + r"\right)"),
        langkah("Bentuk akhir", nF + " = " + latex(F0)),
    ]
    if k != 1:
        daftar.insert(0, langkah_keluarkan_k(k, integran, inti))
        daftar.append(langkah_kalikan_k(k, F0, F))
    if batas:
        daftar.append(langkah(
            "Catatan integral tentu",
            r"\left[uv\right]_a^b - \int_a^b v\,du",
            "Suku uv dievaluasi di batas, lalu dikurangi integral v du; "
            "hasilnya sama dengan F(b) − F(a)."))
    return {"integran": integran, "F": F, "langkah": daftar, "basis": basis, "n": n}
