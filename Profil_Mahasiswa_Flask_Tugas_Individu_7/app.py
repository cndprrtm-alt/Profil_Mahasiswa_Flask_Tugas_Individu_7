from flask import Flask, render_template, redirect, url_for, flash
from forms import ContactForm, MataKuliahForm

app = Flask(__name__)
app.config["SECRET_KEY"] = "ganti-dengan-secret-key-acak-untuk-produksi"

# Data sementara dari website Profil Mahasiswa (Tugas Individu 1–2)
mahasiswa = {
    "nama": "Muchamad Cindu Pratama",
    "nim": "1482500051",
    "program_studi": "Sistem dan Teknologi Informasi",
    "semester": 3,
    "total_sks": 38,
    "ipk": 3.28
}

mata_kuliah = [
    {
        "kode": "14823274",
        "nama": "Pemrograman Berorientasi Objek",
        "semester": 2,
        "sks": 4,
        "nilai": "A"
    },
    {
        "kode": "14823313",
        "nama": "Sistem Basis Data",
        "semester": 2,
        "sks": 3,
        "nilai": "B"
    },
    {
        "kode": "14823192",
        "nama": "Arsitektur dan Organisasi Komputer",
        "semester": 2,
        "sks": 2,
        "nilai": "D"
    },
    {
        "kode": "14823333",
        "nama": "Algoritma dan Struktur Data",
        "semester": 2,
        "sks": 3,
        "nilai": "AB"
    },
    {
        "kode": "14823372",
        "nama": "Statistika dan Probabilitas",
        "semester": 2,
        "sks": 2,
        "nilai": "B"
    },
    {
        "kode": "14823153",
        "nama": "Teknologi Informasi dan Aplikasi Bisnis Berkembang",
        "semester": 2,
        "sks": 3,
        "nilai": "AB"
    },
    {
        "kode": "14823393",
        "nama": "Interaksi Manusia Komputer",
        "semester": 2,
        "sks": 3,
        "nilai": "B"
    },
    {
        "kode": "14823103",
        "nama": "Konsep dan Fondasi Sistem Informasi",
        "semester": 1,
        "sks": 3,
        "nilai": "AB"
    },
    {
        "kode": "14823352",
        "nama": "Matematika Diskrit",
        "semester": 1,
        "sks": 2,
        "nilai": "B"
    },
    {
        "kode": "14823323",
        "nama": "Dasar Pemrograman",
        "semester": 1,
        "sks": 3,
        "nilai": "B"
    },
    {
        "kode": "14823532",
        "nama": "Bahasa Inggris",
        "semester": 1,
        "sks": 2,
        "nilai": "A"
    },
    {
        "kode": "14823012",
        "nama": "Etika Pengembangan Teknologi Siber",
        "semester": 1,
        "sks": 2,
        "nilai": "A"
    },
    {
        "kode": "14823342",
        "nama": "Aljabar Linier",
        "semester": 1,
        "sks": 2,
        "nilai": "AB"
    },
    {
        "kode": "14823362",
        "nama": "Kalkulus",
        "semester": 1,
        "sks": 2,
        "nilai": "AB"
    },
    {
        "kode": "14823202",
        "nama": "Sistem Operasi",
        "semester": 1,
        "sks": 2,
        "nilai": "B"
    }
]



pesan_kontak = []

@app.route("/")
def index():
    return render_template("index.html", mahasiswa=mahasiswa, mata_kuliah=mata_kuliah)

@app.route("/admin")
def admin_dashboard():
    statistik = [
        {"label": "Mata Kuliah", "nilai": len(mata_kuliah), "warna": "primary"},
        {"label": "Total SKS", "nilai": mahasiswa["total_sks"], "warna": "success"},
        {"label": "Pengguna", "nilai": 1, "warna": "warning"}
    ]
    return render_template("admin/dashboard.html", mahasiswa=mahasiswa,
                           statistik=statistik, mata_kuliah=mata_kuliah)

@app.route("/admin/produk")
def admin_produk():
    return render_template("admin/produk.html", mahasiswa=mahasiswa, mata_kuliah=mata_kuliah)

@app.route("/kontak", methods=["GET", "POST"])
def kontak():
    form = ContactForm()
    if form.validate_on_submit():
        pesan_kontak.append({"nama": form.nama.data, "email": form.email.data,
                             "subjek": form.subjek.data, "pesan": form.pesan.data})
        flash("Pesan berhasil dikirim. Terima kasih telah menghubungi kami!", "success")
        return redirect(url_for("kontak"))
    return render_template("kontak.html", form=form, mahasiswa=mahasiswa)

@app.route("/admin/mata-kuliah/tambah", methods=["GET", "POST"])
def tambah_matakuliah():
    form = MataKuliahForm()
    if form.validate_on_submit():
        mata_kuliah.append({"kode": form.kode.data.strip(), "nama": form.nama.data.strip(),
                            "semester": form.semester.data, "sks": form.sks.data,
                            "nilai": form.nilai.data})
        mahasiswa["total_sks"] += form.sks.data
        flash("Mata kuliah berhasil ditambahkan!", "success")
        return redirect(url_for("admin_produk"))
    return render_template("tambah_matakuliah.html", form=form, mahasiswa=mahasiswa)

if __name__ == "__main__":
    app.run(debug=True)
