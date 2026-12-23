from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, IntegerField, SelectField, SubmitField
from wtforms.validators import DataRequired, Email, Length, NumberRange

class ContactForm(FlaskForm):
    nama = StringField("Nama Lengkap", validators=[DataRequired(message="Nama wajib diisi."), Length(min=3, max=100, message="Nama harus 3–100 karakter.")])
    email = StringField("Email", validators=[DataRequired(message="Email wajib diisi."), Email(message="Format email tidak valid.")])
    subjek = StringField("Subjek", validators=[DataRequired(message="Subjek wajib diisi."), Length(min=3, max=120, message="Subjek harus 3–120 karakter.")])
    pesan = TextAreaField("Pesan", validators=[DataRequired(message="Pesan wajib diisi."), Length(min=10, max=1000, message="Pesan harus 10–1000 karakter.")])
    submit = SubmitField("Kirim Pesan")

class MataKuliahForm(FlaskForm):
    kode = StringField("Kode Mata Kuliah", validators=[DataRequired(message="Kode wajib diisi."), Length(min=5, max=20, message="Kode harus 5–20 karakter.")])
    nama = StringField("Nama Mata Kuliah", validators=[DataRequired(message="Nama wajib diisi."), Length(min=3, max=120, message="Nama harus 3–120 karakter.")])
    semester = IntegerField("Semester", validators=[DataRequired(message="Semester wajib diisi."), NumberRange(min=1, max=14, message="Semester harus 1 sampai 14.")])
    sks = IntegerField("Jumlah SKS", validators=[DataRequired(message="SKS wajib diisi."), NumberRange(min=1, max=6, message="SKS harus 1 sampai 6.")])
    nilai = SelectField("Nilai", choices=[("A","A"),("AB","AB"),("B","B"),("BC","BC"),("C","C"),("D","D"),("E","E")], validators=[DataRequired(message="Nilai wajib dipilih.")])
    submit = SubmitField("Tambah Mata Kuliah")
