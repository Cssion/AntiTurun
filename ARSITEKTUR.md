# Arsitektur: Layered Monolith

Satu aplikasi, satu proses, satu unit deployment (`python app.py`). Tidak ada
service terpisah, tidak ada frontend terpisah, tidak ada database/jaringan antar-komponen.
Pemisahan hanya berupa lapisan di dalam satu codebase.

```
Browser (Vue + Bootstrap + MathJax)         <- UI, disajikan Flask dari templates/
        │  HTTP / JSON
        ▼
┌──────────────────────────────────────────────────────────────┐
│ PRESENTATION   app.py                                        │
│   routing: GET /, POST /api/hitung, GET /health              │
├──────────────────────────────────────────────────────────────┤
│ SERVICE        kalkulus_engine.py                            │
│   hitung(): mengatur alur & menyusun hasil JSON              │
├──────────────────────────────────────────────────────────────┤
│ DOMAIN         kalkulus/ (SymPy, tanpa Flask)                │
│   konstanta.py       simbol, label, exception, format langkah│
│   validasi.py        baca & tolak input                      │
│   penyelesai.py      dasar / substitusi 1 & 2 / parsial      │
│   integral_tentu.py  singularitas, F(b) - F(a)               │
│   verifikasi.py      F'(x) vs f(x) di x = 0, 1, 2            │
└──────────────────────────────────────────────────────────────┘
```

## Aturan ketergantungan
- Panah hanya ke bawah: `app.py` → `kalkulus_engine.py` → `kalkulus/*`.
- Lapisan domain tidak boleh mengimpor Flask atau `app.py`.
- `kalkulus/konstanta.py` tidak boleh mengimpor modul lain dari paket.
- Menambah jenis integral baru: tambah fungsi di `penyelesai.py`, daftarkan di
  `JENIS_LABEL` dan percabangan `hitung()`.
