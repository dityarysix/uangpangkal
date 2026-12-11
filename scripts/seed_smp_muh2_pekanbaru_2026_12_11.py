"""SMP Muhammadiyah 2 Pekanbaru (2026-12-11).

Source: Instagram post of the school's official account @smpmuhammadiyah2_pekanbaru, "PPDB SMP MUHAMMADIYAH 2 PEKANBARU",
30 April 2025, https://www.instagram.com/p/DJDe0POTALy/ (poster read 2026-12-11 in the owner's browser: "Peserta Didik Baru
Tahun Ajaran 2025/2026", programmes, extracurriculars, requirements, "Biaya masuk 3.800.000"; caption: promo discount on
the entry cost of up to Rp750.000). The academic year is printed on the poster. Older data (2025/2026), labelled as such.
The city (Kota Pekanbaru) is taken from the school's name and account; no street address was published in the post.
"""
from seedlib import *

SRC = {"title": "PPDB SMP Muhammadiyah 2 Pekanbaru TA 2025/2026 (Instagram resmi @smpmuhammadiyah2_pekanbaru, 30 Apr 2025)",
       "url": "https://www.instagram.com/p/DJDe0POTALy/", "published": "2025-04-30"}
CHK = "2026-12-11"

upsert("smp-muhammadiyah-2-pekanbaru", name="SMP Muhammadiyah 2 Pekanbaru", city="Kota Pekanbaru",
       level="SMP", year="2025/2026", source=SRC, checked=CHK, religion="Islam",
       entryFee={"min": 3800000},
       notes=L("Poster menulis \"Biaya masuk\" Rp3.800.000 tanpa rincian komponen; keterangan unggahan menyebut promo potongan uang masuk hingga Rp750.000. SPP tidak dicantumkan. Data lama (TA 2025/2026); tanyakan biaya terbaru ke sekolah.",
               "The poster prints an \"entry cost\" of Rp3,800,000 without a breakdown; the post caption mentions a promo discount on the entry cost of up to Rp750,000. Tuition is not stated. Older data (2025/2026); ask the school for current fees."))

add_admission("smp-muhammadiyah-2-pekanbaru", {"level": "SMP", "academicYear": "2025/2026",
    "steps": [L("Daftar dengan mengisi formulir pendaftaran dan menyerahkan berkas persyaratan ke sekolah.", "Register by filling in the registration form and handing in the required documents to the school.")],
    "documents": [L("Formulir pendaftaran", "Registration form"), L("Fotokopi akta kelahiran dan kartu keluarga", "Copy of birth certificate and family card"),
                  L("Fotokopi rapor", "Copy of report card"), L("Surat Keterangan Lulus (SKL)", "Certificate of graduation (SKL)"),
                  L("Pas foto 3x4 dan 6", "Passport photos 3x4 and 6")],
    "notes": L("Program unggulan: tahsin dan tahfizh Al-Qur'an, kelas BINSUS (bimbingan khusus), kelas olimpiade. Ekstrakurikuler: Tapak Suci, Hizbul Wathan, Paskibra, futsal, voli, seni. Sekolah terakreditasi A menurut poster. Data lama (TA 2025/2026).",
               "Flagship programmes: Qur'an tahsin and tahfizh, BINSUS (special guidance) class, olympiad class. Extracurriculars: Tapak Suci, Hizbul Wathan, Paskibra, futsal, volleyball, arts. Accredited A per the poster. Older data (2025/2026)."),
    "source": SRC, "checked": CHK})
