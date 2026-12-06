"""
kalkulus/validasi.py
--------------------
Lapisan validasi: membaca teks input dan menolak input yang tidak didukung.
"""

from sympy import Rational, Integer

from .konstanta import InputTidakDidukung


def ke_angka(teks, nama):
    """Ubah teks (mis. '3', '-2', '1/2', '0.5') menjadi bilangan Rational."""
    if teks is None or str(teks).strip() == "":
        raise InputTidakDidukung(f"{nama} wajib diisi.")
    try:
        return Rational(str(teks).strip().replace(",", "."))
    except Exception:
        raise InputTidakDidukung(f"{nama} harus berupa angka (contoh: 2, -3, 1/2).")


def ke_bilangan_bulat(teks, nama):
    """Sama seperti ke_angka, tetapi hasilnya wajib bilangan bulat."""
    nilai = ke_angka(teks, nama)
    if not nilai.is_integer:
        raise InputTidakDidukung(f"{nama} harus bilangan bulat pada templat ini.")
    return Integer(nilai)


def baca_batas(bawah, atas):
    """
    Kembalikan (lo, hi) bila kedua batas diisi, atau None bila keduanya kosong
    (artinya integral tak tentu). Jika hanya satu yang diisi -> ditolak.
    """
    kosong_bawah = bawah is None or str(bawah).strip() == ""
    kosong_atas = atas is None or str(atas).strip() == ""
    if kosong_bawah and kosong_atas:
        return None
    if kosong_bawah or kosong_atas:
        raise InputTidakDidukung(
            "Batas bawah dan batas atas harus diisi keduanya (atau kosongkan keduanya)."
        )
    return ke_angka(bawah, "Batas bawah"), ke_angka(atas, "Batas atas")
