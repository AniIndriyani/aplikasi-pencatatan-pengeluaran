# Aplikasi Pencatatan Pengeluaran

**Nama:** (Ani Indriyani) | **NPM:** (2371020055) | **Kelas:** (7E)
**Repositori GitHub:** (https://github.com/AniIndriyani/aplikasi-pencatatan-pengeluaran/tree/main/aplikasi_pencatatan_pengeluaran)
**Video Tutorial:** (https://drive.google.com/drive/folders/1YgTWxbV4pRIAGKuqynULN0gwHRzLgjZs)

Aplikasi web sederhana menggunakan Python Flask dan SQLite. Fitur: tambah dan hapus pengeluaran, daftar transaksi, total pengeluaran, serta REST API JSON.

## Menjalankan secara lokal
```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```
Buka http://localhost:5000

## Menjalankan dengan Docker
```bash
docker build -t catatan-pengeluaran .
docker run --rm -p 5000:5000 -v expense_data:/data catatan-pengeluaran
```
Atau: `docker compose up --build`

## REST API
- `GET /api/expenses` — daftar pengeluaran (JSON)
- `POST /api/expenses` — tambah pengeluaran (JSON)
  ```json
  {"title":"Makan siang","category":"Makanan","amount":25000,"expense_date":"2026-11-29"}
  ```
- `DELETE /api/expenses/<id>` — hapus pengeluaran

## Konsep tugas yang diterapkan
- Fundamental: variabel, tipe data, operator, percabangan, fungsi, list, dan perulangan pada tampilan.
- OOP: class `Expense`; encapsulation melalui atribut privat dan property; class method untuk membuat objek dari baris database.
- API: request/response JSON dan status code 200, 201, 400, 404, 500.
- Error handling: validasi input dan penanganan exception.
- Docker: Dockerfile dan docker-compose untuk menjalankan aplikasi dengan penyimpanan persisten.

## GitHub
Buat repositori publik, lalu commit bertahap (jangan satu kali unggah). Contoh:
1. `Buat struktur awal proyek Flask`
2. `Tambahkan model Expense dan database SQLite`
3. `Buat halaman daftar dan tambah pengeluaran`
4. `Tambahkan REST API dan validasi`
5. `Tambahkan Dockerfile dan dokumentasi`
