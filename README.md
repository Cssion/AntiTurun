# Antiturun — kalkulator integral dengan langkah

Antiturun menyelesaikan integral dasar, substitusi, dan parsial, lengkap dengan langkah
penyelesaian, perhitungan integral tentu, dan verifikasi hasil dengan menurunkan kembali F(x).

Aplikasi ini berupa satu monolit: Flask melayani halaman (Vue + Bootstrap + MathJax)
sekaligus API JSON, dan SymPy menghitung semuanya. Detail lapisannya ada di
[ARSITEKTUR.md](ARSITEKTUR.md).

## Menjalankan aplikasi

Project ini memakai [uv](https://docs.astral.sh/uv/) untuk mengelola Python dan dependensi,
jadi tidak perlu membuat virtual environment atau `pip install` secara manual.

### 1. Pasang uv (sekali saja)

```bash
# macOS / Linux
curl -LsSf https://astral.sh/uv/install.sh | sh

# Windows (PowerShell)
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

Cara pasang lain (Homebrew, pipx, winget, dll.) ada di
[dokumentasi uv](https://docs.astral.sh/uv/getting-started/installation/).
Cek dengan `uv --version`.

### 2. Ambil kode dan pasang dependensi

```bash
git clone <url-repositori-ini>
cd <nama-folder-hasil-clone>
uv sync
```

`uv sync` membuat folder `.venv/` dan memasang `flask` dan `sympy` sesuai `pyproject.toml`
(dan `uv.lock` bila ada). Jika Python 3.10 atau lebih baru belum ada di komputer Anda,
uv akan mengunduhnya sendiri.

### 3. Jalankan

```bash
uv run python app.py
```

Buka **http://127.0.0.1:5000** di browser. Tekan `Ctrl+C` di terminal untuk menghentikan.

Catatan:
- Halaman memuat Vue, Bootstrap, dan MathJax dari CDN, jadi komputer perlu terhubung ke internet.
- Di macOS, port 5000 kadang dipakai AirPlay Receiver. Jika muncul error "Address already in use",
  matikan AirPlay Receiver di Pengaturan Sistem, atau jalankan di port lain:
  `uv run flask --app app run --port 5001`.
- `python app.py` menjalankan mode debug: server otomatis dimuat ulang saat kode diubah.
  Jangan dipakai apa adanya untuk produksi.

## Menjalankan test

```bash
uv run python -m unittest -v
```

Semua test harus lulus sebelum Anda membuat pull request.

Untuk uji manual lewat browser, ikuti skenario di [STUDI_KASUS.md](STUDI_KASUS.md)
(contoh dari spesifikasi, kasus uji wajib, input yang harus ditolak, dan soal bertingkat).

## Berkontribusi

### Struktur project

```
app.py                  # Presentation: routing Flask + API JSON
kalkulus_engine.py      # Service: hitung() mengatur alur
kalkulus/               # Domain: logika SymPy (tanpa Flask)
  konstanta.py          #   simbol, label jenis, exception, format langkah
  validasi.py           #   baca & tolak input
  penyelesai.py         #   dasar / substitusi / parsial
  integral_tentu.py     #   singularitas, F(b) - F(a)
  verifikasi.py         #   F'(x) vs f(x) di x = 0, 1, 2
templates/index.html    # UI (Vue + Bootstrap + MathJax)
test_kasus_uji.py       # unit test
STUDI_KASUS.md          # skenario uji manual + jawaban yang diharapkan
pyproject.toml          # metadata & dependensi (dikelola uv)
```

Ketergantungan hanya mengalir ke bawah: `app.py` → `kalkulus_engine.py` → `kalkulus/`.
Lapisan `kalkulus/` tidak boleh mengimpor Flask.

### Alur kerja

1. Buat branch baru dari `main`.
2. Ubah kode, lalu jalankan `uv run python -m unittest -v`.
3. Perubahan di UI: jalankan aplikasi dan coba langsung di browser.
4. Buat pull request dengan deskripsi singkat tentang apa yang berubah dan alasannya.

### Tugas umum

| Tujuan | Cara |
|---|---|
| Menambah dependensi | `uv add nama-paket` (otomatis memperbarui `pyproject.toml` dan `uv.lock`) |
| Menghapus dependensi | `uv remove nama-paket` |
| Menyamakan environment setelah `git pull` | `uv sync` |
| Menambah jenis integral baru | Tambah fungsi `selesaikan_...` di `kalkulus/penyelesai.py`, daftarkan di `JENIS_LABEL` (`kalkulus/konstanta.py`) dan percabangan `hitung()` di `kalkulus_engine.py`, lalu tambah kartu di `index.html` dan test-nya |
| Menambah test | Tambah kelas atau metode di `test_kasus_uji.py` |

Commit `pyproject.toml` dan `uv.lock` setiap kali dependensi berubah, supaya semua developer
memakai versi yang sama.

## Pemecahan masalah

- **`uv: command not found`** — tutup dan buka ulang terminal setelah memasang uv, atau tambahkan
  folder instalasi uv ke `PATH`.
- **Halaman kosong atau rumus tidak muncul** — periksa koneksi internet (CDN) lalu muat ulang dengan
  `Ctrl+Shift+R`.
- **Muncul tulisan `[[ ... ]]` mentah** — Vue gagal dimuat dari CDN; periksa koneksi atau blokir jaringan.
- **Ingin memakai pip biasa** — `requirements.txt` tetap disediakan:
  `python -m venv .venv`, aktifkan, lalu `pip install -r requirements.txt`.
