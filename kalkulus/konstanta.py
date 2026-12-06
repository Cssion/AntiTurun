"""
kalkulus/konstanta.py
---------------------
Pondasi bersama semua lapisan: simbol, konstanta, exception, dan format langkah.
Modul ini TIDAK boleh mengimpor modul lain dari paket kalkulus.
"""

from sympy import symbols

# Simbol matematika yang dipakai di seluruh modul
x = symbols("x")
u = symbols("u")

# Titik uji untuk verifikasi (sesuai ketentuan: a = 0, 1, dan 2)
TITIK_UJI = [0, 1, 2]

JENIS_LABEL = {
    "dasar": "Integral Dasar (kaidah pangkat)",
    "substitusi_linear": "Substitusi 1: ∫(ax+b)^n dx",
    "substitusi_kuadrat": "Substitusi 2: ∫x(ax²+b)^n dx",
    "parsial": "Parsial: ∫x(ax+b)^n dx",
}


class InputTidakDidukung(ValueError):
    """Dilempar jika input tidak valid / tidak didukung. Pesannya dikirim ke UI."""


def langkah(judul, rumus, catatan=""):
    """Bentuk standar satu langkah penyelesaian (dikirim ke UI sebagai JSON)."""
    return {"judul": judul, "latex": rumus, "catatan": catatan}
