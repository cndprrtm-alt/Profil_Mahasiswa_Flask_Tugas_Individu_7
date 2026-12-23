# Profil Mahasiswa - Flask (Tugas Individu 7)

Pengembangan dari Tugas Individu 6 dengan dua form Flask-WTF: form kontak dan form tambah mata kuliah.

## Menjalankan
1. Buat virtual environment: `python -m venv .venv`
2. Aktifkan (PowerShell): `.venv\Scripts\Activate.ps1`
3. Install: `pip install -r requirements.txt`
4. Jalankan: `python app.py`
5. Buka `http://127.0.0.1:5000`.

## Fitur
- Dua form menggunakan Flask-WTF.
- CSRF token melalui `form.hidden_tag()`.
- Validator: DataRequired, Length, Email, NumberRange.
- Pesan error ditampilkan di bawah field; nilai input tetap terisi saat validasi gagal.
- Flash message dan pola Post/Redirect/Get setelah submit sukses.

Catatan: data disimpan sementara di memori dan kembali ke awal saat server dimulai ulang. Ganti SECRET_KEY pada app.py dengan nilai acak sebelum deployment.
