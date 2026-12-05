
# Aplikasi Jadwal Pelajaran dengan Kriptografi Stream XOR

## Deskripsi Proyek

Aplikasi Jadwal Pelajaran merupakan aplikasi berbasis web yang dibuat menggunakan Python Flask dan database MySQL.

Aplikasi ini digunakan untuk mengelola data jadwal pelajaran sekolah melalui proses CRUD (Create, Read, Update, Delete).

Selain itu, aplikasi menerapkan algoritma kriptografi simetris Stream XOR untuk mengenkripsi nama guru sebelum data disimpan ke dalam database MySQL.

## Tujuan

1. Membuat aplikasi CRUD menggunakan database MySQL.
2. Menerapkan konsep kriptografi simetris Stream XOR.
3. Melindungi data nama guru menggunakan proses enkripsi.
4. Memahami proses enkripsi dan dekripsi pada aplikasi berbasis web.

## Teknologi yang Digunakan

- Python 3
- Flask
- MySQL
- HTML
- CSS
- Bootstrap 5
- Stream XOR
- phpMyAdmin

## Fitur Aplikasi

- Menambahkan jadwal pelajaran.
- Melihat seluruh jadwal pelajaran.
- Mengedit jadwal pelajaran.
- Menghapus jadwal pelajaran.
- Mengenkripsi nama guru sebelum disimpan ke database.
- Mendekripsi nama guru ketika ditampilkan pada halaman aplikasi.

## Struktur Folder

```text
aplikasi-jadwal-pelajaran-xor/
│
├── app.py
├── crypto.py
├── database.sql
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Struktur Database

Nama database: `jadwal_pelajaran`

Nama tabel: `jadwal`

| Nama Kolom | Tipe Data | Keterangan |
|---|---|---|
| id | INT | Primary Key, Auto Increment |
| hari | VARCHAR(20) | Hari pelajaran |
| jam | VARCHAR(30) | Jam pelajaran |
| mata_pelajaran | VARCHAR(100) | Nama mata pelajaran |
| nama_guru | TEXT | Nama guru dalam bentuk ciphertext |

## Implementasi Kriptografi Stream XOR

Aplikasi menggunakan operasi XOR untuk mengenkripsi nama guru.

Proses enkripsi dilakukan sebelum data nama guru dimasukkan ke database MySQL.

Rumus enkripsi:

C = P XOR K

Keterangan:

- C = Ciphertext (hasil enkripsi)
- P = Plaintext (data asli)
- K = Key (kunci rahasia)

### Proses Enkripsi

1. Pengguna memasukkan nama guru melalui formulir.
2. Program mengubah teks menjadi byte UTF-8.
3. Program melakukan operasi XOR antara plaintext dan kunci.
4. Hasil enkripsi dikonversi menjadi format Base64.
5. Hasil enkripsi disimpan ke database MySQL.

### Proses Dekripsi

1. Program mengambil ciphertext dari database.
2. Ciphertext dikonversi kembali menjadi byte.
3. Program melakukan operasi XOR menggunakan kunci yang sama.
4. Hasil dekripsi dikembalikan menjadi teks asli.
5. Nama guru ditampilkan pada aplikasi.

## Persyaratan Instalasi

Pastikan perangkat sudah memiliki:

- Python 3
- XAMPP
- MySQL
- Visual Studio Code
- Browser

## Panduan Instalasi dan Menjalankan Aplikasi

### 1. Clone Repository

Buka terminal dan jalankan:

```bash
git clone https://github.com/ndr08-tech/Kriptografi-dan-Steganografi-Nadir.git
```

Masuk ke folder proyek:

```bash
cd Kriptografi-dan-Steganografi-Nadir
```

Ganti `USERNAME` dengan username GitHub pemilik repository.

### 2. Membuat Virtual Environment

```bash
python -m venv venv
```

Aktifkan virtual environment pada Windows:

```bash
venv\Scripts\activate
```

### 3. Instal Library

Jalankan:

```bash
pip install -r requirements.txt
```

### 4. Konfigurasi File Environment

Salin file `.env.example` menjadi `.env`.

Isi konfigurasi:

```env
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=
DB_NAME=jadwal_pelajaran

ENCRYPTION_KEY=rahasia_jadwal_pelajaran_2026
```

Sesuaikan konfigurasi dengan MySQL yang digunakan.

Catatan: Gunakan kunci enkripsi yang sama dengan kunci saat data disimpan. Jangan mengunggah file `.env` ke GitHub.

### 5. Membuat Database MySQL

1. Buka XAMPP.
2. Aktifkan Apache dan MySQL.
3. Buka browser.
4. Masuk ke http://localhost/phpmyadmin.
5. Pilih menu Import.
6. Pilih file `database.sql`.
7. Klik Import.

Database `jadwal_pelajaran` akan dibuat beserta tabel `jadwal`.

### 6. Menjalankan Aplikasi

Buka terminal pada folder proyek dan jalankan:

```bash
python app.py
```

Jika berhasil, buka browser dan akses:

```text
http://127.0.0.1:5000
```

Aplikasi Jadwal Pelajaran siap digunakan.

## Pengujian Aplikasi

### Pengujian Create

Masukkan hari, jam, mata pelajaran, dan nama guru. Klik tombol Tambah Jadwal.

### Pengujian Read

Periksa apakah data jadwal yang telah dimasukkan muncul pada tabel aplikasi.

### Pengujian Update

Klik tombol Edit, ubah data jadwal, kemudian simpan perubahan.

### Pengujian Delete

Klik tombol Hapus dan konfirmasi penghapusan data.

### Pengujian Enkripsi XOR

Buka phpMyAdmin dan jalankan perintah:

```sql
USE jadwal_pelajaran;

SELECT * FROM jadwal;
```

Periksa kolom `nama_guru`.

Data nama guru seharusnya tersimpan dalam bentuk ciphertext Base64, bukan teks nama asli.

## Kesimpulan

Aplikasi Jadwal Pelajaran ini mengimplementasikan proses CRUD pada database MySQL dengan menerapkan konsep kriptografi simetris XOR.

Nama guru dienkripsi sebelum disimpan ke database dan didekripsi kembali ketika ditampilkan pada aplikasi.

Melalui aplikasi ini, pengguna dapat memahami penerapan dasar kriptografi simetris dalam pengelolaan data menggunakan Python, Flask, dan MySQL.

## Catatan Keamanan

Implementasi XOR dengan kunci berulang dalam proyek ini ditujukan untuk pembelajaran. Metode ini tidak menyediakan autentikasi integritas dan tidak direkomendasikan untuk melindungi data sensitif dalam aplikasi produksi.

---

**Nama Proyek:** Aplikasi Jadwal Pelajaran dengan Kriptografi Stream XOR

**Bahasa Pemrograman:** Python

**Database:** MySQL

**Framework:** Flask
