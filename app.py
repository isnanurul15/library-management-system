from flask import Flask, render_template, request, jsonify
from models import Buku

app = Flask(__name__)

# Struktur data list
daftar_buku = [
    Buku(1, "Dasar Pemrograman", "Abdul Kadir", 10),
    Buku(2, "Sistem Informasi", "Jogiyanto", 5),
    Buku(3, "Basis Data", "Fathansyah", 10)
]

next_id = 4

# Halaman utama website
@app.route("/")
def index():
    return render_template("index.html")


# API menampilkan buku (READ)
@app.route("/api/buku", methods=["GET"])
def tampil_buku():
    return jsonify([buku.to_dict() for buku in daftar_buku])


# Validasi input
def validasi(data):
    if not isinstance(data, dict):
        raise ValueError("Format data tidak valid")

    judul = data.get("judul")
    penulis = data.get("penulis")
    stok = data.get("stok")

    if not isinstance(judul, str) or not judul.strip():
        raise ValueError("Judul wajib diisi")

    if not isinstance(penulis, str) or not penulis.strip():
        raise ValueError("Penulis wajib diisi")

    if type(stok) is not int or stok < 0:
        raise ValueError("Stok harus bilangan bulat positif atau nol")

    return judul.strip(), penulis.strip(), stok


# API menambahkan buku (CREATE)
@app.route("/api/buku", methods=["POST"])
def tambah_buku():
    global next_id

    try:
        data = request.get_json(silent=True)
        judul, penulis, stok = validasi(data)

        buku = Buku(next_id, judul, penulis, stok)

        daftar_buku.append(buku)
        next_id += 1

        return jsonify({
            "message": "Buku berhasil ditambahkan"
        }), 201

    except ValueError as e:
        return jsonify({"error": str(e)}), 400


# API mengedit buku (UPDATE)
@app.route("/api/buku/<int:id>", methods=["PUT"])
def edit_buku(id):
    try:
        data = request.get_json(silent=True)
        judul, penulis, stok = validasi(data)

        for buku in daftar_buku:
            if buku.id == id:
                buku.judul = judul
                buku.penulis = penulis
                buku.stok = stok

                return jsonify({
                    "message": "Buku berhasil diperbarui"
                }), 200

        return jsonify({
            "error": "Buku tidak ditemukan"
        }), 404

    except ValueError as e:
        return jsonify({"error": str(e)}), 400


# API menghapus buku (DELETE)
@app.route("/api/buku/<int:id>", methods=["DELETE"])
def hapus_buku(id):
    for buku in daftar_buku:
        if buku.id == id:
            daftar_buku.remove(buku)

            return jsonify({
                "message": "Buku berhasil dihapus"
            }), 200

    return jsonify({
        "error": "Buku tidak ditemukan"
    }), 404


# Menjalankan aplikasi
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)