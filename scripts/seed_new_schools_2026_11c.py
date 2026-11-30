"""New-school drive 2026-11-30 (targeted search per thin area; every figure checked by hand against the page/image).

Sources:
- HighScope Indonesia Palembang: school network page "SHI Palembang" on the official HighScope Indonesia site
  https://highscope.or.id/en/network-of-school/shi-palembang/10 (publish date not shown; read 2026-11-30).
  Fee tables are images, transcribed from the images. Page headings state "Fee Structure 2026/2027 Academic Year".
  Registration form: Rp350.000 (early childhood), Rp450.000 (elementary and middle). Deposit Rp2.000.000.
Rejected in this drive: Kalderanews 2023 Makassar list (figures belonged to Al-Akhyar, already in the data; SD Kristen YHS has none).
"""
from seedlib import *

CHK = "2026-11-30"
SRC = {"title": "SHI Palembang – Fee Structure 2026/2027 Academic Year (situs resmi Sekolah HighScope Indonesia)",
       "url": "https://highscope.or.id/en/network-of-school/shi-palembang/10"}
BASE = dict(name="HighScope Indonesia Palembang", city="Kota Palembang", district="Sukarami",
            address="Jl. Sukabangun II, Sukajaya, Kec. Sukarami, Kota Palembang, Sumatera Selatan 30151",
            website="https://highscope.or.id/en/network-of-school/shi-palembang/10", religion="Umum")
DEPOSIT = fee("Uang deposit", "Deposit payment", 2000000)

upsert("highscope-indonesia-palembang", level="TK", year="2026/2027", **BASE,
       registrationFee=350000, entryFee={"min": 15560400, "max": 18596400},
       otherFees=[fee("SPP per term (lama satu term tidak dirinci di halaman)", "Tuition per term (length of a term not stated on the page)", 6050000), DEPOSIT],
       notes=L("Biaya masuk bergantung usia: Toddler–TK (18 bln–6 th) Rp18.596.400; Preschool–TK (30 bln–6 th) Rp17.698.800; PreKindy–TK (4–6 th) Rp15.560.400. Satu angka SPP Rp6.050.000 per term untuk semua kelompok usia. Formulir pendaftaran Rp350.000. Tabel biaya berupa gambar di situs sekolah; tahun ajaran 2026/2027 sesuai judul halaman. Kampus TK kedua: Jl. Riau No.9, Bukit Besar.",
               "Enrollment fee depends on age: Toddler–Kindergarten (18 months–6 y/o) Rp18,596,400; Preschool–Kindergarten (30 months–6 y/o) Rp17,698,800; PreKindy–Kindergarten (4–6 y/o) Rp15,560,400. One tuition figure of Rp6,050,000 per term for all age groups. Registration form Rp350,000. The fee tables are images on the school site; academic year 2026/2027 as in the page heading. Second early-childhood campus: Jl. Riau No.9, Bukit Besar."),
       source=SRC, checked=CHK)

upsert("highscope-indonesia-palembang", level="SD", year="2026/2027", **BASE,
       registrationFee=450000, entryFee={"min": 22490000},
       tuition={"amount": 2780000, "period": "month"}, otherFees=[DEPOSIT],
       notes=L("Kelas 1–6: biaya masuk Rp22.490.000, SPP Rp2.780.000 per bulan. Sel SPP di tabel tertulis 'Grade K-6' pada baris kelas 1–6; dibaca sebagai SPP yang sama untuk kelas 1–6. Tabel berupa gambar di situs sekolah.",
               "Grades 1–6: enrollment fee Rp22,490,000, tuition Rp2,780,000 per month. The tuition cell reads 'Grade K-6' on the row for grades 1–6; read as the same tuition for grades 1–6. The table is an image on the school site."),
       source=SRC, checked=CHK)

upsert("highscope-indonesia-palembang", level="SMP", year="2026/2027", **BASE,
       registrationFee=450000, entryFee={"min": 25570000},
       tuition={"amount": 2850000, "period": "month"}, otherFees=[DEPOSIT],
       notes=L("Kelas 7–9: biaya masuk Rp25.570.000, SPP Rp2.850.000 per bulan. Tabel berupa gambar di situs sekolah.",
               "Grades 7–9: enrollment fee Rp25,570,000, tuition Rp2,850,000 per month. The table is an image on the school site."),
       source=SRC, checked=CHK)
