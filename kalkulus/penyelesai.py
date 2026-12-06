"""
kalkulus/penyelesai.py
----------------------
Lapisan domain: penyelesaian tiap jenis integral (dasar, substitusi, parsial).
Setiap fungsi mengembalikan dict: integran, F, langkah, basis, n.
'basis' = bentuk yang tidak boleh nol bila n negatif (dipakai cek singularitas).
"""

from sympy import latex, Add

from .konstanta import x, InputTidakDidukung, langkah
from .validasi import ke_angka, ke_bilangan_bulat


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

    if a == 0:
        raise InputTidakDidukung("a tidak boleh 0 (bukan fungsi linear).")
    if n == -1:
        raise InputTidakDidukung(
            "n = -1 tidak didukung pada templat substitusi ini: hasilnya berbentuk "
            "logaritma ln|ax+b|, bukan rumus pangkat (n+1 = 0 membuat penyebut nol)."
        )

    basis = a * x + b
    integran = basis ** n
    F = basis ** (n + 1) / (a * (n + 1))

    daftar = [
        langkah("Pilih u dan hitung du",
                "u = " + latex(basis) + r",\quad du = " + latex(a) + r"\,dx"
                + r"\;\Rightarrow\; dx = \frac{du}{" + latex(a) + "}"),
        langkah("Ubah integral ke bentuk u",
                r"\int " + latex(integran) + r"\,dx = \frac{1}{" + latex(a)
                + r"}\int u^{" + latex(n) + r"}\,du"),
        langkah("Integralkan terhadap u",
                r"= \frac{1}{" + latex(a) + r"}\cdot\frac{u^{" + latex(n + 1) + "}}{"
                + latex(n + 1) + "}"),
        langkah("Substitusi balik u = " + str(basis).replace("**", "^"),
                "F(x) = " + latex(F)),
    ]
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

    if a == 0:
        raise InputTidakDidukung("a tidak boleh 0 (u menjadi konstanta, du = 0).")
    if n == -1:
        raise InputTidakDidukung(
            "n = -1 tidak didukung pada templat substitusi ini: hasilnya berbentuk "
            "logaritma, bukan rumus pangkat (n+1 = 0)."
        )

    basis = a * x ** 2 + b
    integran = x * basis ** n
    F = basis ** (n + 1) / (2 * a * (n + 1))

    daftar = [
        langkah("Pilih u dan hitung du",
                "u = " + latex(basis) + r",\quad du = " + latex(2 * a) + r"x\,dx"
                + r"\;\Rightarrow\; x\,dx = \frac{du}{" + latex(2 * a) + "}"),
        langkah("Ubah integral ke bentuk u",
                r"\int " + latex(integran) + r"\,dx = \frac{1}{" + latex(2 * a)
                + r"}\int u^{" + latex(n) + r"}\,du"),
        langkah("Integralkan terhadap u",
                r"= \frac{1}{" + latex(2 * a) + r"}\cdot\frac{u^{" + latex(n + 1) + "}}{"
                + latex(n + 1) + "}"),
        langkah("Substitusi balik", "F(x) = " + latex(F)),
    ]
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

    if a == 0:
        raise InputTidakDidukung("a tidak boleh 0.")
    if n in (-1, -2):
        raise InputTidakDidukung(
            "n = -1 dan n = -2 tidak didukung pada templat parsial ini: rumus memuat "
            "(n+1) dan (n+2) di penyebut, dan hasilnya melibatkan logaritma."
        )

    basis = a * x + b
    integran = x * basis ** n
    v = basis ** (n + 1) / (a * (n + 1))                    # v = integral dv
    integral_v = basis ** (n + 2) / (a ** 2 * (n + 1) * (n + 2))   # integral v dx
    F = x * v - integral_v

    daftar = [
        langkah("Pilih u dan dv",
                "u = x,\\quad dv = " + latex(basis ** n) + r"\,dx"),
        langkah("Hitung du dan v",
                r"du = dx,\quad v = \int dv = " + latex(v)),
        langkah("Rumus parsial", r"\int u\,dv = uv - \int v\,du"),
        langkah("Hitung ∫ v du", r"\int v\,du = " + latex(integral_v)),
        langkah("Susun hasil", r"F(x) = x\cdot\left(" + latex(v) + r"\right) - \left("
                + latex(integral_v) + r"\right)"),
        langkah("Bentuk akhir", "F(x) = " + latex(F)),
    ]
    if batas:
        daftar.append(langkah(
            "Catatan integral tentu",
            r"\left[uv\right]_a^b - \int_a^b v\,du",
            "Suku uv dievaluasi di batas, lalu dikurangi integral v du; "
            "hasilnya sama dengan F(b) − F(a)."))
    return {"integran": integran, "F": F, "langkah": daftar, "basis": basis, "n": n}
