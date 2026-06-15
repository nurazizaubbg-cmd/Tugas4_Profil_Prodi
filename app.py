from flask import Flask, render_template

app = Flask(__name__)

dosen = [
    "Atha irrahman, S.Si., M.T",
    "Nazuarsyah, ST, MT ",
    "Mohd. Iqbal Muttaqin",
    "Mukhroji, S.ST., M.T",
    "Mulyati, S.Si, M.Kom",
    "Zharifah Muhthi'ah, S.T., M.T",
    "Oktalia Triananda Lovita, S.ST. MT"
]

mahasiswa = [
    {"nama": "Aziza", "status": "Aktif"},
    {"nama": "Ria", "status": "Aktif"},
    {"nama": "Susi", "status": "Aktif"},
    {"nama": "Rani", "status": "Aktif"},
    {"nama": "Laila", "status": "Aktif"},
    {"nama": "Dara", "status": "Aktif"},
    {"nama": "Rahma", "status": "Aktif"},
    {"nama": "Ecy", "status": "Aktif"},
    {"nama": "Evy", "status": "Aktif"},
    {"nama": "Azalia", "status": "Aktif"},
    {"nama": "Reva", "status": "Aktif"},
    {"nama": "Najla", "status": "Aktif"},
    {"nama": "mutia", "status": "Aktif"}

]

@app.route("/")
def home():
    return render_template(
        "home.html",
        prodi="Ilmu Komputer",
        kampus="Universitas Bina Bangsa Getsempena"
    )

@app.route("/profil")
def profil():
    return render_template("profil.html")

@app.route("/dosen")
def dosen_page():
    return render_template("dosen.html", dosen=dosen)

@app.route("/mahasiswa")
def mahasiswa_page():
    return render_template("mahasiswa.html", mahasiswa=mahasiswa)

if __name__ == "__main__":
    app.run(debug=True)