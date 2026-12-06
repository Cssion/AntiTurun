"""
app.py
------
PRESENTATION LAYER (titik masuk aplikasi monolit).
Hanya mengurus HTTP: routing, baca JSON, kirim JSON. Tidak ada logika matematika di sini;
semuanya didelegasikan ke kalkulus_engine (service layer).
"""

from flask import Flask, jsonify, render_template, request

import kalkulus_engine as engine

app = Flask(__name__)


@app.route("/")
def beranda():
    """Tampilkan halaman utama (UI Vue ada di templates/index.html)."""
    return render_template("index.html")


@app.route("/api/hitung", methods=["POST"])
def api_hitung():
    """Terima JSON soal, kembalikan JSON hasil (atau pesan error)."""
    data = request.get_json(silent=True) or {}
    try:
        return jsonify(engine.hitung(data))
    except engine.InputTidakDidukung as err:
        # Input ditolak -> kirim penjelasan singkat ke UI
        return jsonify({"error": str(err)}), 400
    except Exception as err:  # jaga-jaga agar server tidak crash
        return jsonify({"error": f"Terjadi kesalahan tak terduga: {err}"}), 500


@app.route("/health")
def health():
    """Cek cepat bahwa aplikasi hidup."""
    return jsonify({"status": "ok"})


if __name__ == "__main__":
    app.run(debug=True)
