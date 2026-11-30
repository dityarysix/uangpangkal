"""New-school drive 2026-11-30 (targeted search per thin area; every figure checked by hand against the page/image).

Sources:
- HighScope Indonesia Palembang: school network page "SHI Palembang" on the official HighScope Indonesia site
  https://highscope.or.id/en/network-of-school/shi-palembang/10 (publish date not shown; read 2026-11-30).
  Fee tables are images, transcribed from the images. Page headings state "Fee Structure 2026/2027 Academic Year".
  Registration form: Rp350.000 (early childhood), Rp450.000 (elementary and middle). Deposit Rp2.000.000.
- Perguruan Islam Al-Ulum Terpadu Medan, "Info Pendaftaran SPMB TP. 2027/2028" https://alulumterpadu.sch.id/ppdb/persyaratan
  (registration opened 2 Nov 2026; page undated; year 2027/2028 stated). The page's totals equal registration + SPP + "Biaya SPMB",
  so "Biaya SPMB" is read as the one-off entry fee and SPP as monthly (period not written; the total includes one SPP).
- SD Dian Didaktika Cinere, "PSB Info Pendaftaran SD" https://infopsb.diandidaktika.sch.id/sd (undated; 2027/2028 stated in the
  agenda). City Depok / Cinere confirmed on the school's own site https://diandidaktika.sch.id. Form A = pupils from Dian Didaktika,
  Form B = external pupils. Both totals (Rp40.220.000 / Rp44.270.000) equal the sum of the listed items.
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


# --- Perguruan Islam Al-Ulum Terpadu Medan: 2027/2028 for RA (TK), SD, SMP, SMA (existing school, new entries)
ULUM = dict(name="Perguruan Islam Al-Ulum Terpadu Medan", city="Kota Medan", district="Medan Tembung",
            address="Jl. Tuasan No.35, Sidorejo Hilir, Kec. Medan Tembung, Kota Medan", religion="Islam",
            website="https://alulumterpadu.sch.id")
ULUM_SRC = {"title": "Info Pendaftaran SPMB TP. 2027/2028 – Biaya Pendidikan (situs resmi Al-Ulum Terpadu)",
            "url": "https://alulumterpadu.sch.id/ppdb/persyaratan"}
ULUM_NOTE = lambda unit: L(
    f"{unit}: 'Biaya SPMB' dibaca sebagai biaya masuk sekali bayar; total di halaman = biaya pendaftaran + SPP + biaya SPMB. Periode SPP tidak tertulis; dibaca bulanan karena total sudah memuat satu SPP. Pendaftaran dibuka 2 Nov 2026 sampai Juli 2027; brosur 2027/2028 masih diproses.",
    f"{unit}: 'Biaya SPMB' is read as the one-off entry fee; the total on the page = registration + SPP + SPMB fee. The SPP period is not written; read as monthly because the total already includes one SPP. Registration runs 2 Nov 2026 to July 2027; the 2027/2028 brochure is still in preparation.")
for lvl, unit, reg, spp, spmb in [("TK", "Unit RA (setara TK)", 200000, 350000, 5700000), ("SD", "Unit SD", 300000, 700000, 8700000),
                                  ("SMP", "Unit SMP", 300000, 800000, 9000000), ("SMA", "Unit SMA", 300000, 800000, 8800000)]:
    upsert("perguruan-islam-al-ulum-terpadu-medan", level=lvl, year="2027/2028", **ULUM,
           registrationFee=reg, entryFee={"min": spmb}, tuition={"amount": spp, "period": "month"},
           notes=ULUM_NOTE(unit), source=ULUM_SRC, checked=CHK)

# --- SD Dian Didaktika Cinere: 2027/2028 from the school's own PSB page
upsert("sd-dian-didaktika-cinere", name="SD Dian Didaktika Cinere", city="Depok", district="Cinere", level="SD", year="2027/2028",
       address="Jl. Rajawali Blok F No.10 & 16, Cinere, Depok", religion="Islam", website="https://diandidaktika.sch.id",
       registrationFee=550000, entryFee={"min": 28000000, "max": 32000000},
       tuition={"amount": 2800000, "period": "month"},
       otherFees=[fee("Pakaian seragam", "School uniforms", 1850000), fee("Buku paket", "Textbooks", 2750000),
                  fee("Kegiatan tahunan", "Annual activities", 4250000), fee("Iuran BP3 (bulanan)", "BP3 contribution (monthly)", 20000)],
       notes=L("Form A (calon siswa dari Dian Didaktika): pendaftaran & psikotes Rp550.000, uang pangkal Rp28.000.000, total pembayaran awal Rp40.220.000. Form B (dari luar): Rp600.000, Rp32.000.000, total Rp44.270.000. Total sama dengan jumlah semua komponen di halaman. SPP Rp2.800.000 dan iuran BP3 Rp20.000 adalah kewajiban bulanan.",
               "Form A (pupils from Dian Didaktika): registration & psychological test Rp550,000, entry fee Rp28,000,000, first-payment total Rp40,220,000. Form B (external pupils): Rp600,000, Rp32,000,000, total Rp44,270,000. Totals equal the sum of all listed items. Tuition Rp2,800,000 and BP3 contribution Rp20,000 are monthly obligations."),
       source={"title": "PSB Dian Didaktika – Info Pendaftaran SD, Biaya Sekolah (situs resmi)", "url": "https://infopsb.diandidaktika.sch.id/sd"},
       checked=CHK)
