# Antiturun — kalkulator integral dengan langkah

Web app monolitik: satu aplikasi Flask yang menyajikan halaman UI (Vue) sekaligus API JSON.

## Struktur (layered monolith, lihat ARSITEKTUR.md)
```
kasus_e_monolitik/
├── app.py                 # Presentation: routing Flask + API JSON
├── kalkulus_engine.py     # Service: hitung() mengatur alur
├── kalkulus/              # Domain: logika SymPy
│   ├── konstanta.py
│   ├── validasi.py
│   ├── penyelesai.py
│   ├── integral_tentu.py
│   └── verifikasi.py
├── templates/index.html   # UI Vue + Bootstrap 5 + MathJax
├── test_kasus_uji.py
├── requirements.txt
├── ARSITEKTUR.md
└── README.md
```

## Menjalankan
```bash
pip install -r requirements.txt
python -m unittest -v
python app.py
```
Buka http://127.0.0.1:5000
