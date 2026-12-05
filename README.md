Aplikasi Jadwal Pelajaran dengan Kriptografi Stream XOR
Deskripsi

Aplikasi ini merupakan sistem informasi jadwal pelajaran sederhana berbasis Python Flask dan database MySQL. Aplikasi menerapkan kriptografi simetris menggunakan metode Stream XOR untuk melindungi data nama guru sebelum disimpan ke database.

Teknologi
Python
Flask
MySQL
HTML dan CSS
Bootstrap 5
Kriptografi Stream XOR
Fitur Aplikasi
Create: Menambahkan jadwal pelajaran.
Read: Menampilkan daftar jadwal pelajaran.
Update: Mengubah data jadwal pelajaran.
Delete: Menghapus jadwal pelajaran.
Enkripsi XOR: Mengenkripsi nama guru sebelum disimpan ke MySQL.
Dekripsi XOR: Mengembalikan nama guru saat ditampilkan di aplikasi.
Struktur Database

Nama database: jadwal_pelajaran

Nama tabel: jadwal

Kolom	Tipe Data
id	INT AUTO_INCREMENT
hari	VARCHAR(20)
jam	VARCHAR(30)
mata_pelajaran	VARCHAR(100)
nama_guru	TEXT
Cara Kerja Enkripsi XOR

Enkripsi dilakukan sebelum nama guru dimasukkan ke database.

Tahapan:

Pengguna memasukkan nama guru.
Program mengubah teks menjadi byte UTF-8.
Program melakukan operasi XOR dengan kunci rahasia.
Hasil enkripsi diubah menjadi Base64.
Ciphertext disimpan ke database MySQL.
Ketika data ditampilkan, program melakukan dekripsi sehingga nama guru kembali terbaca.

Rumus XOR:

C = P XOR K

Keterangan:

C = Ciphertext
P = Plaintext
K = Kunci enkripsi
Panduan Instalasi
1. Persiapan

Pastikan sudah menginstal:

Python 3
XAMPP
MySQL
Visual Studio Code
2. Clone Repository
bash
git clone https://github.com/USERNAME/aplikasi-jadwal-pelajaran-xor.git


Masuk ke folder:

bash
cd aplikasi-jadwal-pelajaran-xor

3. Membuat Virtual Environment
bash
python -m venv venv


Aktifkan di Windows:

bash
venv\Scripts\activate

4. Instal Library
bash
pip install -r requirements.txt

5. Konfigurasi Environment

Salin .env.example menjadi .env.

Atur konfigurasi:

env
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=
DB_NAME=jadwal_pelajaran

ENCRYPTION_KEY=rahasia_jadwal_pelajaran_2026


Sesuaikan password MySQL dengan konfigurasi komputer masing-masing.

Penting: Gunakan kunci yang sama selama data terenkripsi masih digunakan. Jika kunci berubah, data lama tidak dapat didekripsi dengan benar.

6. Import Database
Jalankan XAMPP.
Aktifkan MySQL.
Buka http://localhost/phpmyadmin.
Pilih menu Import.
Pilih file database.sql.
Klik Import.
7. Menjalankan Aplikasi

Jalankan perintah:

bash
python app.py


Buka browser:

http://127.0.0.1:5000

Pengujian Aplikasi
Pengujian Create

Masukkan jadwal pelajaran baru beserta nama guru, kemudian klik Tambah Jadwal.

Pengujian Read

Periksa apakah jadwal yang dimasukkan muncul di halaman aplikasi.

Pengujian Update

Klik tombol Edit, ubah nama guru atau jadwal, lalu simpan perubahan.

Pengujian Delete

Klik tombol Hapus dan konfirmasi penghapusan.

Pengujian Enkripsi

Buka phpMyAdmin dan jalankan:

sql
USE jadwal_pelajaran;

SELECT * FROM jadwal;


Periksa kolom nama_guru. Data yang tersimpan seharusnya berupa ciphertext Base64, bukan nama guru asli.

Kesimpulan

Aplikasi ini berhasil mengimplementasikan simulasi CRUD pada database MySQL dengan tambahan proses enkripsi dan dekripsi Stream XOR. Nama guru dienkripsi sebelum disimpan dan didekripsi ketika ditampilkan kembali melalui aplikasi.

Catatan Keamanan

Implementasi XOR pada proyek ini ditujukan untuk pembelajaran konsep kriptografi simetris. Penggunaan XOR dengan kunci berulang tidak aman untuk melindungi data sensitif dalam aplikasi produksi.
