# Studi Kasus Pengujian Antiturun

Dokumen ini berisi skenario uji manual berdasarkan spesifikasi (Fitur Wajib 1–5, contoh input
dan hasil, serta kasus uji wajib). Semua nilai "Yang harus tampil" sudah dicocokkan dengan hasil
`kalkulus_engine.hitung()` dan dengan tes otomatis di `test_kasus_uji.py`.

Cara pakai: jalankan aplikasi (`uv run python app.py`), buka http://127.0.0.1:5000, kerjakan
setiap baris, lalu centang kolom **Lulus**.

Catatan penulisan input:
- Soal berbentuk ∫(ax+b)ⁿ dx diisi lewat kolom **a**, **b**, **n**. Suku x masuk ke **a**, konstanta masuk ke **b**.
- Integral dasar diisi lewat kolom koefisien, dari pangkat tertinggi ke terendah, dipisah koma (`3,-2,0` berarti 3x² − 2x).
- Batas diisi dengan mengaktifkan saklar **Hitung dengan batas**. Tanpa batas, jawaban integral tak tentu memakai `+ C`.

---

## A. Contoh dari tabel spesifikasi

| No | Soal | Cara input | Yang harus tampil | Lulus |
|---|---|---|---|---|
| A1 | ∫ (3x² − 2x) dx | Kartu **Integral dasar**, koefisien `3,-2,0`, saklar batas mati | **x³ − x² + C** | ☐ |
| A2 | ∫₀² (3x² − 2x) dx | Sama dengan A1, saklar batas aktif, batas **0** dan **2** | Jawaban **4**, tanpa C | ☐ |
| A3 | ∫ x(x² + 1)³ dx | Kartu **Substitusi kuadrat**, a=`1`, b=`1`, n=`3` | **(x²+1)⁴/8 + C**. Langkah 1 menampilkan **u = x² + 1** dan du = 2x dx | ☐ |
| A4 | ∫₀¹ x(x² + 1)³ dx | Sama dengan A3, saklar batas aktif, batas **0** dan **1** | Jawaban **15/8**. Ada langkah perubahan batas: x=0 → u=1, x=1 → u=2 | ☐ |
| A5 | ∫ x(x + 1) dx | Kartu **Integral parsial**, a=`1`, b=`1`, n=`1` | **x(x+1)²/2 − (x+1)³/6 + C**. Langkah 1 menampilkan **u = x** dan **dv = x + 1 dx** | ☐ |

## B. Kasus uji wajib

| No | Soal | Cara input | Yang harus tampil | Lulus |
|---|---|---|---|---|
| B1 | ∫₂⁰ x dx (batas terbalik) | **Integral dasar**, koefisien `1,0`, saklar batas aktif, batas bawah **2** dan batas atas **0** | Jawaban **−2**. Langkah terakhir memberi catatan bahwa batas bawah lebih besar dari batas atas | ☐ |
| B2 | Verifikasi (x²+1)⁴/8 | Ulangi A3, lalu buka tab **Cek hasil** | Lencana **✓ Hasil terverifikasi**, dan baris x = 0, 1, 2 semuanya berstatus **cocok** | ☐ |

## C. Satu skenario per Fitur Wajib

| Fitur | Skenario | Cara uji | Yang harus terlihat | Lulus |
|---|---|---|---|---|
| 1 | Pilih jenis, isi koefisien dan n | Klik tiap dari empat kartu, lalu hitung | Keempatnya menghasilkan jawaban tanpa galat | ☐ |
| 2 | u, dv, dan perubahan batas | A4 (substitusi tentu) dan A5 (parsial) | A4 menampilkan langkah perubahan batas, A5 menampilkan u dan dv | ☐ |
| 3 | F(b) − F(a) | A2 dan A4 | Langkah terakhir "Integral tentu: F(b) − F(a)" menampilkan kurung siku dengan batas, lalu hasilnya | ☐ |
| 4 | Verifikasi di x = 0, 1, 2 | Soal apa pun, buka tab **Cek hasil** | Tiga baris dengan nilai F′(x), f(x), dan selisih 0 | ☐ |
| 5 | Tolak input tak didukung | Substitusi linear, a=`2`, b=`3`, **n=`-1`** | Kartu merah menyebut n = −1 dan alasannya (hasilnya logaritma). Peringatan kuning sudah muncul sebelum tombol ditekan | ☐ |

## D. Input yang harus ditolak

Semuanya harus menampilkan kartu merah "Soal ini belum bisa dihitung" dengan penjelasan singkat.

| No | Cara input | Alasan penolakan | Lulus |
|---|---|---|---|
| D1 | Substitusi linear, a=`2`, b=`3`, **n=`-1`** | Hasilnya logaritma, belum didukung | ☐ |
| D2 | Substitusi linear, **a=`0`**, b=`3`, n=`2` | a tidak boleh 0 | ☐ |
| D3 | Substitusi linear, a=`1`, b=`0`, **n=`1/2`** | n harus bilangan bulat | ☐ |
| D4 | Integral dasar `1,0`, saklar aktif, **hanya batas bawah** diisi | Kedua batas harus diisi | ☐ |
| D5 | Substitusi linear, a=`1`, b=`0`, n=`-2`, batas **-1** dan **1** | x⁻² tidak terdefinisi di x = 0, yang berada di dalam selang | ☐ |
| D6 | Parsial, a=`1`, b=`1`, **n=`-2`** | n = −1 dan −2 tidak didukung untuk parsial | ☐ |
| D7 | Integral dasar, koefisien `3x^2+2x` | Koefisien harus berupa angka | ☐ |

---

## E. Soal bertingkat (mudah ke kompleks)

Tambahan untuk menguji ketahanan di berbagai jenis soal. Jawaban integral tak tentu selalu ditambah `+ C`.

### Level 1: Integral dasar

| No | Soal | Cara input | Jawaban | Lulus |
|---|---|---|---|---|
| E1 | ∫ 6x dx | `6,0` | 3x² + C | ☐ |
| E2 | ∫ (4x³ + 2) dx | `4,0,0,2` | x⁴ + 2x + C | ☐ |
| E3 | ∫ (3x² + 2x + 1) dx | `3,2,1` | x³ + x² + x + C | ☐ |
| E4 | ∫ (x³ − ½x² + 5) dx | `1,-1/2,0,5` | x⁴/4 − x³/6 + 5x + C | ☐ |
| E5 | ∫₀² (3x² − 2x) dx | `3,-2,0`, batas 0 dan 2 | **4** | ☐ |
| E6 | ∫₂⁰ x dx | `1,0`, batas bawah 2 dan atas 0 | **−2** | ☐ |

### Level 2: Substitusi linear

| No | Soal | a | b | n | Jawaban | Lulus |
|---|---|---|---|---|---|---|
| E7 | ∫ (2x + 3)⁵ dx | `2` | `3` | `5` | (2x+3)⁶/12 + C | ☐ |
| E8 | ∫ (5 − 3x)⁴ dx | `-3` | `5` | `4` | −(5−3x)⁵/15 + C | ☐ |
| E9 | ∫₀¹ (2x + 3)⁵ dx | `2` | `3` | `5` | **3724/3** (batas 0 dan 1) | ☐ |
| E10 | ∫ (x + 1)⁻² dx | `1` | `1` | `-2` | −1/(x+1) + C | ☐ |
| E11 | ∫₁² (x + 1)⁻² dx | `1` | `1` | `-2` | **1/6** (batas 1 dan 2) | ☐ |
| E12 | ∫ (½x + 1)³ dx | `1/2` | `1` | `3` | (x+2)⁴/32 + C | ☐ |

### Level 3: Substitusi kuadrat

| No | Soal | a | b | n | Jawaban | Lulus |
|---|---|---|---|---|---|---|
| E13 | ∫ x(x² + 1)³ dx | `1` | `1` | `3` | (x²+1)⁴/8 + C | ☐ |
| E14 | ∫ x(3x² − 2)⁴ dx | `3` | `-2` | `4` | (3x²−2)⁵/30 + C | ☐ |
| E15 | ∫₀¹ x(x² + 1)³ dx | `1` | `1` | `3` | **15/8** (batas 0 dan 1) | ☐ |

### Level 4: Integral parsial

| No | Soal | a | b | n | Jawaban | Lulus |
|---|---|---|---|---|---|---|
| E16 | ∫ x(x + 1)² dx | `1` | `1` | `2` | (x+1)³(3x−1)/12 + C | ☐ |
| E17 | ∫ x(2x − 1)³ dx | `2` | `-1` | `3` | (2x−1)⁴(8x+1)/80 + C | ☐ |
| E18 | ∫₀¹ x(x + 1)² dx | `1` | `1` | `2` | **17/12** (batas 0 dan 1) | ☐ |
| E19 | ∫ x(x + 2)⁻³ dx | `1` | `2` | `-3` | −(x+1)/(x+2)² + C | ☐ |
| E20 | ∫₀¹ x(x + 2)⁻³ dx | `1` | `2` | `-3` | **1/36** (batas 0 dan 1) | ☐ |

### Kasus tepi: verifikasi yang dilewati

| No | Soal | Cara input | Yang harus tampil | Lulus |
|---|---|---|---|---|
| E21 | ∫ x⁻² dx | Substitusi linear, a=`1`, b=`0`, n=`-2` | Hasil −1/x + C. Di tab **Cek hasil**, baris x = 0 berstatus *dilewati (tak terdefinisi)*, baris x = 1 dan 2 berstatus *cocok*, dan hasil tetap terverifikasi | ☐ |
| E22 | ∫₁³ x⁻² dx | Sama dengan E21, batas 1 dan 3 | **2/3** | ☐ |

---

## Catatan saat mencocokkan hasil

1. **Bentuk jawaban bisa berbeda tetapi ekuivalen.** Pada E8 misalnya, aplikasi menampilkan
   −(5−3x)⁵/15, sedangkan SymPy bisa memfaktorkannya menjadi (3x−5)⁵/15.
2. **Soal parsial bisa berbeda konstanta.** Pada A5, aplikasi berbeda dari x³/3 + x²/2 + C sebesar
   konstanta −1/6, yang diserap oleh C. Keduanya benar sebagai antiturunan, dan angka integral
   tentunya sama.
3. **Tampilan F(b) − F(a).** Spesifikasi menulis (8 − 4) − 0 untuk A2, sedangkan aplikasi
   menampilkan `4 − (0) = 4`. Nilainya sama; langkah antaranya tidak ditampilkan.
4. **Pegangan paling pasti** adalah lencana **Hasil terverifikasi** dan tab **Cek hasil**:
   aplikasi menurunkan jawabannya, lalu mencocokkannya dengan soal.

## Pemetaan ke tes otomatis

| Skenario | Kelas tes di `test_kasus_uji.py` |
|---|---|
| A1–A5, B1, B2, Fitur 2 dan 5 | `TestSesuaiSpesifikasi` |
| Jalur HTTP (200 untuk valid, 400 dengan pesan untuk ditolak) | `TestApiHttp` |
| D1–D7 | `TestInputDitolak` |
| Jenis-jenis integral (E-level) | `TestIntegralDasar`, `TestSubstitusi`, `TestParsial` |

Jalankan semuanya dengan `uv run python -m unittest -v`.
