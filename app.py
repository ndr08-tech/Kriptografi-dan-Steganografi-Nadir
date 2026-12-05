from flask import Flask, render_template_string, request, redirect, url_for, flash
import mysql.connector
import os
from dotenv import load_dotenv
from crypto import encrypt, decrypt

load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv("ENCRYPTION_KEY", "development-flask-key")

SECRET_KEY = os.getenv("ENCRYPTION_KEY")

if not SECRET_KEY or len(SECRET_KEY) < 16:
    raise RuntimeError("ENCRYPTION_KEY minimal 16 karakter")

DB_CONFIG = {
    "host": os.getenv("DB_HOST", "localhost"),
    "user": os.getenv("DB_USER", "root"),
    "password": os.getenv("DB_PASSWORD", ""),
    "database": os.getenv("DB_NAME", "jadwal_pelajaran")
}


def koneksi():
    return mysql.connector.connect(**DB_CONFIG)


HTML = """
<!DOCTYPE html>
<html lang="id">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>Jadwal Pelajaran</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css"
          rel="stylesheet">
</head>

<body class="bg-light">

<div class="container py-5">

    <h2 class="text-center mb-2">
        Aplikasi Jadwal Pelajaran
    </h2>

    <p class="text-center text-muted mb-4">
        CRUD Stream XOR - Nadir - Unsia
    </p>

    {% with messages = get_flashed_messages() %}
      {% for message in messages %}
        <div class="alert alert-info">{{ message }}</div>
      {% endfor %}
    {% endwith %}

    <div class="card shadow-sm mb-4">
        <div class="card-header bg-primary text-white">
            {% if edit %}
                Edit Jadwal Pelajaran
            {% else %}
                Tambah Jadwal Pelajaran
            {% endif %}
        </div>

        <div class="card-body">

            <form method="POST"
                  action="{{ url_for('simpan') }}">

                <input type="hidden" name="id"
                       value="{{ edit.id if edit else '' }}">

                <div class="mb-3">
                    <label class="form-label">Hari</label>
                    <select name="hari" class="form-select" required>
                        {% for h in hari_list %}
                        <option value="{{ h }}"
                            {% if edit and edit.hari == h %}selected{% endif %}>
                            {{ h }}
                        </option>
                        {% endfor %}
                    </select>
                </div>

                <div class="mb-3">
                    <label class="form-label">Jam Pelajaran</label>
                    <input type="text" name="jam"
                           class="form-control"
                           placeholder="07.00 - 08.30"
                           value="{{ edit.jam if edit else '' }}"
                           required>
                </div>

                <div class="mb-3">
                    <label class="form-label">Mata Pelajaran</label>
                    <input type="text" name="mata_pelajaran"
                           class="form-control"
                           placeholder="Contoh: Matematika"
                           value="{{ edit.mata_pelajaran if edit else '' }}"
                           required>
                </div>

                <div class="mb-3">
                    <label class="form-label">Nama Guru</label>
                    <input type="text" name="nama_guru"
                           class="form-control"
                           placeholder="Contoh: Pak Andi"
                           value="{{ edit.nama_guru if edit else '' }}"
                           required>
                </div>

                <button type="submit" class="btn btn-primary">
                    Simpan Jadwal
                </button>

                <a href="/" class="btn btn-secondary">
                    Reset
                </a>

            </form>
        </div>
    </div>


    <div class="card shadow-sm">
        <div class="card-header bg-dark text-white">
            Daftar Jadwal Pelajaran
        </div>

        <div class="table-responsive">
        <table class="table table-bordered table-striped mb-0">

            <thead class="table-primary">
                <tr>
                    <th>No</th>
                    <th>Hari</th>
                    <th>Jam</th>
                    <th>Mata Pelajaran</th>
                    <th>Nama Guru</th>
                    <th>Aksi</th>
                </tr>
            </thead>

            <tbody>

            {% for data in jadwal %}
            <tr>
                <td>{{ loop.index }}</td>
                <td>{{ data.hari }}</td>
                <td>{{ data.jam }}</td>
                <td>{{ data.mata_pelajaran }}</td>
                <td>{{ data.nama_guru }}</td>

                <td>
                    <a href="/edit/{{ data.id }}"
                       class="btn btn-warning btn-sm">
                       Edit
                    </a>

                    <form action="/hapus/{{ data.id }}"
                          method="POST" class="d-inline"
                          onsubmit="return confirm('Hapus jadwal ini?')">

                        <button class="btn btn-danger btn-sm">
                            Hapus
                        </button>

                    </form>
                </td>
            </tr>

            {% else %}
            <tr>
                <td colspan="6" class="text-center">
                    Belum ada jadwal pelajaran.
                </td>
            </tr>
            {% endfor %}

            </tbody>
        </table>
        </div>
    </div>

    <div class="alert alert-success mt-4">
        <strong>Keamanan:</strong>
        Nama guru dienkripsi menggunakan Stream XOR
        sebelum disimpan ke database MySQL.
    </div>

</div>
</body>
</html>
"""


HARI = [
    "Senin", "Selasa", "Rabu",
    "Kamis", "Jumat", "Sabtu"
]


def ambil_jadwal():
    conn = koneksi()
    cursor = conn.cursor(dictionary=True)

    try:
        cursor.execute("SELECT * FROM jadwal ORDER BY id DESC")
        rows = cursor.fetchall()

        hasil = []

        for row in rows:
            hasil.append({
                "id": row["id"],
                "hari": row["hari"],
                "jam": row["jam"],
                "mata_pelajaran": row["mata_pelajaran"],
                "nama_guru": decrypt(row["nama_guru"], SECRET_KEY)
            })

        return hasil
    finally:
        cursor.close()
        conn.close()


@app.route("/")
def index():
    try:
        jadwal = ambil_jadwal()
    except Exception:
        app.logger.exception("Gagal membaca jadwal")
        flash("Gagal membaca data. Periksa database dan kunci enkripsi.")
        jadwal = []

    return render_template_string(
        HTML,
        jadwal=jadwal,
        edit=None,
        hari_list=HARI
    )


# CREATE DAN UPDATE
@app.route("/simpan", methods=["POST"])
def simpan():
    hari = request.form.get("hari", "")
    jam = request.form.get("jam", "").strip()
    mapel = request.form.get("mata_pelajaran", "").strip()
    guru = request.form.get("nama_guru", "").strip()
    user_id = request.form.get("id", "").strip()

    if hari not in HARI or not jam or not mapel or not guru:
        flash("Semua data wajib diisi dengan benar.")
        return redirect(url_for("index"))

    # Enkripsi nama guru sebelum disimpan
    guru_enkripsi = encrypt(guru, SECRET_KEY)

    conn = koneksi()
    cursor = conn.cursor()

    try:
        if user_id:
            cursor.execute(
                """
                UPDATE jadwal
                SET hari=%s, jam=%s,
                    mata_pelajaran=%s, nama_guru=%s
                WHERE id=%s
                """,
                (hari, jam, mapel, guru_enkripsi, user_id)
            )
            flash("Jadwal berhasil diperbarui!")
        else:
            cursor.execute(
                """
                INSERT INTO jadwal
                (hari, jam, mata_pelajaran, nama_guru)
                VALUES (%s, %s, %s, %s)
                """,
                (hari, jam, mapel, guru_enkripsi)
            )
            flash("Jadwal berhasil ditambahkan!")

        conn.commit()

    except Exception:
        conn.rollback()
        raise

    finally:
        cursor.close()
        conn.close()

    return redirect(url_for("index"))


# READ DAN FORM EDIT
@app.route("/edit/<int:id>")
def edit(id):
    conn = koneksi()
    cursor = conn.cursor(dictionary=True)

    try:
        cursor.execute(
            "SELECT * FROM jadwal WHERE id=%s", (id,)
        )
        row = cursor.fetchone()

        if not row:
            flash("Jadwal tidak ditemukan.")
            return redirect(url_for("index"))

        row["nama_guru"] = decrypt(
            row["nama_guru"], SECRET_KEY
        )

        jadwal = ambil_jadwal()

        return render_template_string(
            HTML,
            jadwal=jadwal,
            edit=row,
            hari_list=HARI
        )

    finally:
        cursor.close()
        conn.close()


# DELETE
@app.route("/hapus/<int:id>", methods=["POST"])
def hapus(id):
    conn = koneksi()
    cursor = conn.cursor()

    try:
        cursor.execute(
            "DELETE FROM jadwal WHERE id=%s", (id,)
        )
        conn.commit()
        flash("Jadwal berhasil dihapus!")

    except Exception:
        conn.rollback()
        raise

    finally:
        cursor.close()
        conn.close()

    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=False)
