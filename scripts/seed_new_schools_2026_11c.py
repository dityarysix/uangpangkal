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
- Assunnah Cirebon (Yayasan Assunnah), "PPDB Assunnah Cirebon 2027/2028 - Rincian Biaya Pendidikan" https://ppdb.assunnahcirebon.com/
  (undated; T.A. 2027/2028 stated). Address from the same page. Each tier shows "Total Biaya Masuk Awal" (an all-in first payment that
  includes uang pangkal, infak bangunan, first SPP, komite, uniforms, books, photo, eating utensils), "SPP Bulanan" and "Biaya Pendaftaran".
  Full-day and boarding tiers share one entry per level (entryFee min/max = full day..boarding; boarding SPP in otherFees).
  I'dad Lughoh (Rp22.600.000) and Ma'had Aly tiers are outside KB-SMA and not included.
- SD Integral Luqman Al-Hakim Jember, PPDB page image "Rincian Biaya SD Luqman Al-Hakim TA 2024/2025" https://lah.sch.id/ppdb
  (inden 1 Aug-31 Dec 2023, regular 1 Jan-30 Apr 2024). Image read by eye; totals reconcile. Older data, labelled as such.
- Sekolah Pelita Harapan Lippo Village, "Biaya Sekolah dan Informasi Pembayaran" https://sph.edu/id/pendaftaran/biaya
  (official SPH site; 2026/2027 stated; read 2026-11-30). The page has campus tabs (Lippo Village, Sentul City, Lippo Cikarang, Kemang Village,
  Pluit Village) but only the default tab (Lippo Village) is in the HTML, so only Lippo Village is updated. DPP is described as an ANNUAL fee
  with multi-year prepay discounts, so it goes to otherFees, not entryFee.
- Sekolah Maitreyawira Palembang (SD), image "Rincian Biaya Sistem Penerimaan Murid Baru SD Maitreyawira TP 2027/2028" in an Instagram post by
  @pusat.info.sumsel (third-party info account labelled "AI content", NOT the school's account; post dated 5 May 2026), supplied as a screenshot by the
  owner on 2026-11-30. The table looks like the school's own document; items add up (10.500.000 + 115.000 + 800.000 = 11.415.000). Year 2027/2028 stated.
  Post URL read from the screenshot address bar: https://www.instagram.com/p/DX8D-P0zK9K/
- Yayasan Pendidikan Harapan Medan, Kampus 1 (Jl. Imam Bonjol No.35): image "Pendaftaran Peserta Didik Baru Kampus 1 / TA 2026-2027" in the Instagram
  post https://www.instagram.com/p/DSo_rZhE0bv/ by the foundation's OWN account @yaspendharmedan (posted 24 Dec 2025), supplied as a screenshot by the
  owner on 2026-11-30. Columns are separate school units on the campus (TK 1, SD 1, SD 2, SMP 1, SMP 2, SMA 1). Each column's total equals the sum of
  its items. Kampus II (Johor, Deli Tua) is listed in the caption but has no fee table, so it is not included. Year 2026/2027 stated.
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


# --- Assunnah Cirebon (Kota Cirebon): KB/TK, SD, SMP, SMA - 2027/2028
ASN = dict(name="Assunnah Cirebon", city="Kota Cirebon", district="Kesambi",
           address="Jl. Kalitanjung No. 52B, Karyamulya, Kesambi, Kota Cirebon, Jawa Barat 45131",
           religion="Islam", curriculum=["Nasional"], website="https://ppdb.assunnahcirebon.com")
ASN_SRC = {"title": "PPDB Assunnah Cirebon 2027/2028 – Rincian Biaya Pendidikan (situs resmi)", "url": "https://ppdb.assunnahcirebon.com/"}
ASN_INC_ID = "Biaya masuk = 'Total Biaya Masuk Awal' di halaman, sudah termasuk uang pangkal & pengembangan fasilitas, infak bangunan, SPP perdana Juli 2027, komite, seragam, buku, foto/kartu, dan peralatan makan; rinciannya tidak dipisah per komponen."
ASN_INC_EN = "Entry fee = the page's 'Total Biaya Masuk Awal' (all-in first payment): it includes uang pangkal & facility development, building contribution, first SPP (July 2027), school committee, uniforms, books, photo/card and eating utensils; the components are not itemised."
upsert("assunnah-cirebon", level="TK", year="2027/2028", **ASN, registrationFee=300000, entryFee={"min": 9755000},
       tuition={"amount": 900000, "period": "month"}, source=ASN_SRC, checked=CHK,
       notes=L("PG/TKIT full day. " + ASN_INC_ID, "PG/TKIT full day. " + ASN_INC_EN))
upsert("assunnah-cirebon", level="SD", year="2027/2028", **ASN, registrationFee=500000, entryFee={"min": 17050000},
       tuition={"amount": 1050000, "period": "month"}, source=ASN_SRC, checked=CHK,
       notes=L("SDIT full day. " + ASN_INC_ID, "SDIT full day. " + ASN_INC_EN))
upsert("assunnah-cirebon", level="SMP", year="2027/2028", **ASN, registrationFee=550000, entryFee={"min": 19500000, "max": 23250000},
       tuition={"amount": 1100000, "period": "month"},
       otherFees=[fee("SPP bulanan program boarding/asrama", "Monthly tuition, boarding programme", 1900000)], source=ASN_SRC, checked=CHK,
       notes=L("MTs. Biaya masuk Rp19.500.000 (full day) sampai Rp23.250.000 (boarding); SPP full day Rp1.100.000, boarding Rp1.900.000 per bulan. " + ASN_INC_ID,
               "MTs. Entry fee Rp19,500,000 (full day) to Rp23,250,000 (boarding); tuition Rp1,100,000 full day, Rp1,900,000 boarding per month. " + ASN_INC_EN))
upsert("assunnah-cirebon", level="SMA", year="2027/2028", **ASN, registrationFee=550000, entryFee={"min": 20350000, "max": 24100000},
       tuition={"amount": 1100000, "period": "month"},
       otherFees=[fee("SPP bulanan program boarding/asrama", "Monthly tuition, boarding programme", 1900000)], source=ASN_SRC, checked=CHK,
       notes=L("MA. Biaya masuk Rp20.350.000 (full day) sampai Rp24.100.000 (boarding); SPP full day Rp1.100.000, boarding Rp1.900.000 per bulan. " + ASN_INC_ID,
               "MA. Entry fee Rp20,350,000 (full day) to Rp24,100,000 (boarding); tuition Rp1,100,000 full day, Rp1,900,000 boarding per month. " + ASN_INC_EN))

# --- SD Integral Luqman Al-Hakim Jember: 2024/2025 (older, from the school's own PPDB image)
upsert("sd-integral-luqman-al-hakim-jember", name="SD Integral Luqman Al-Hakim Jember", city="Kabupaten Jember", district="Sumbersari",
       address="Jl. Kaliurang No. 5, Krajan Barat, Sumbersari, Kabupaten Jember", religion="Islam", website="https://lah.sch.id",
       level="SD", year="2024/2025", registrationFee=150000, entryFee={"min": 5500000, "max": 7500000},
       tuition={"amount": 525000, "period": "month"},
       otherFees=[fee("Kegiatan (per tahun)", "Activities (per year)", 700000), fee("Seragam putri (sekali)", "Uniform, girls (once)", 1200000),
                  fee("Seragam putra (sekali)", "Uniform, boys (once)", 1150000), fee("Buku (per tahun)", "Books (per year)", 850000),
                  fee("Multimedia pembelajaran (sekali)", "Learning multimedia (once)", 300000),
                  fee("Sampul rapor + foto (sekali)", "Report cover + photo (once)", 75000), fee("Kalender (per tahun)", "Calendar (per year)", 30000)],
       notes=L("Gelombang inden (1 Agu–31 Des 2023): pendaftaran Rp150.000 (sudah termasuk potongan 50%), pengembangan gedung Rp5.500.000, total Rp9.330.000 (putri) / Rp9.280.000 (putra). Gelombang reguler (1 Jan–30 Apr 2024): pendaftaran Rp300.000, pengembangan gedung Rp7.500.000, total Rp11.480.000 / Rp11.430.000. Data lama (2024/2025); lembar 2026/2027 belum ditemukan. Tabel berupa gambar di situs sekolah.",
               "Early (inden) wave (1 Aug–31 Dec 2023): registration Rp150,000 (includes a 50% discount), building development Rp5,500,000, total Rp9,330,000 (girls) / Rp9,280,000 (boys). Regular wave (1 Jan–30 Apr 2024): registration Rp300,000, building development Rp7,500,000, total Rp11,480,000 / Rp11,430,000. Older data (2024/2025); a 2026/2027 sheet was not found. The table is an image on the school site."),
       source={"title": "SD Luqman Al-Hakim Jember – PPDB: Rincian Biaya TA 2024/2025 (situs resmi)", "url": "https://lah.sch.id/ppdb"}, checked=CHK)


# --- Sekolah Pelita Harapan Lippo Village: official 2026/2027 fees (existing school)
SPH = dict(name="Sekolah Pelita Harapan Lippo Village", city="Kabupaten Tangerang", district="Kelapa Dua",
           address="Jl. Boulevard Palem Raya No.2500, Lippo Village, Kelapa Dua, Kabupaten Tangerang", curriculum=["Internasional"])
SPH_SRC = {"title": "Biaya Sekolah dan Informasi Pembayaran 2026/2027 (situs resmi SPH)", "url": "https://sph.edu/id/pendaftaran/biaya"}
SPH_DPP = fee("Dana Pengembangan Pendidikan (DPP) per tahun akademik, K1–Kelas 12", "Education Development Fund (DPP) per academic year, K1–Grade 12", 56500000)
SPH_NOTE_ID = " Biaya aplikasi Rp3.000.000 (saudara kandung Rp1.500.000), tidak dapat dikembalikan. DPP adalah biaya TAHUNAN (Rp56.500.000 per tahun akademik; bayar di muka: 2 tahun Rp99.500.000, 3 tahun Rp128.000.000, 4 tahun Rp157.000.000, 5 tahun Rp185.000.000, 6 tahun Rp214.200.000), tidak berlaku untuk Baby Eagles, Eaglets, dan Pra-TK. Halaman resmi memuat beberapa kampus (tab); hanya tab bawaan (Lippo Village) yang terbaca. Biaya lain (mata pelajaran pilihan, kunjungan lapangan, Discovery Academy) dikenakan terpisah."
SPH_NOTE_EN = " Application fee Rp3,000,000 (siblings Rp1,500,000), non-refundable. DPP is an ANNUAL fee (Rp56,500,000 per academic year; prepaid: 2 years Rp99,500,000, 3 years Rp128,000,000, 4 years Rp157,000,000, 5 years Rp185,000,000, 6 years Rp214,200,000), not charged for Baby Eagles, Eaglets and Pre-K. The official page covers several campuses (tabs); only the default tab (Lippo Village) is readable. Other charges (elective courses, field trips, Discovery Academy) are billed separately."
upsert("sekolah-pelita-harapan-lippo-village", level="TK", year="2026/2027", **SPH, registrationFee=3000000,
       tuition={"amount": 130000000, "period": "year"}, otherFees=[SPH_DPP], source=SPH_SRC, checked=CHK,
       notes=L("SPP per tahun (EYFS): Baby Eagles Rp37.000.000; Pra-TK Rp84.000.000; K1 half day Rp130.000.000 / full day Rp144.000.000; K2 half day Rp132.000.000 / full day Rp144.000.000; K3 Rp144.000.000. Angka SPP di kolom adalah K1 half day (terendah K1–K3)." + SPH_NOTE_ID,
               "Tuition per year (EYFS): Baby Eagles Rp37,000,000; Pre-K Rp84,000,000; K1 half day Rp130,000,000 / full day Rp144,000,000; K2 half day Rp132,000,000 / full day Rp144,000,000; K3 Rp144,000,000. The tuition figure shown is K1 half day (lowest of K1–K3)." + SPH_NOTE_EN))
upsert("sekolah-pelita-harapan-lippo-village", level="SD", year="2026/2027", **SPH, registrationFee=3000000,
       tuition={"amount": 229000000, "period": "year"},
       otherFees=[SPH_DPP, fee("SPP per tahun Kelas 3–6", "Tuition per year, Grades 3–6", 239000000)], source=SPH_SRC, checked=CHK,
       notes=L("IB PYP. SPP per tahun: Kelas 1–2 Rp229.000.000; Kelas 3–6 Rp239.000.000." + SPH_NOTE_ID,
               "IB PYP. Tuition per year: Grades 1–2 Rp229,000,000; Grades 3–6 Rp239,000,000." + SPH_NOTE_EN))
upsert("sekolah-pelita-harapan-lippo-village", level="SMP", year="2026/2027", **SPH, registrationFee=3000000,
       tuition={"amount": 304000000, "period": "year"}, otherFees=[SPH_DPP], source=SPH_SRC, checked=CHK,
       notes=L("IB MYP, Kelas 7–9: SPP Rp304.000.000 per tahun." + SPH_NOTE_ID, "IB MYP, Grades 7–9: tuition Rp304,000,000 per year." + SPH_NOTE_EN))
upsert("sekolah-pelita-harapan-lippo-village", level="SMA", year="2026/2027", **SPH, registrationFee=3000000,
       tuition={"amount": 342000000, "period": "year"},
       otherFees=[SPH_DPP, fee("SPP per tahun Kelas 11–12 (IB Diploma)", "Tuition per year, Grades 11–12 (IB Diploma)", 411000000)], source=SPH_SRC, checked=CHK,
       notes=L("Kelas 10 (IB MYP): SPP Rp342.000.000 per tahun; Kelas 11–12 (IB Diploma): Rp411.000.000 per tahun." + SPH_NOTE_ID,
               "Grade 10 (IB MYP): tuition Rp342,000,000 per year; Grades 11–12 (IB Diploma): Rp411,000,000 per year." + SPH_NOTE_EN))


# --- Sekolah Maitreyawira Palembang: SD 2027/2028 (fee table image reposted on Instagram by a third-party account)
upsert("sekolah-maitreyawira-palembang", name="Sekolah Maitreyawira Palembang", city="Kota Palembang", level="SD", year="2027/2028",
       religion="Buddha", registrationFee=200000, entryFee={"min": 10500000},
       tuition={"amount": 800000, "period": "month"},
       otherFees=[fee("Biaya administrasi (tahunan)", "Administration fee (annual)", 80000), fee("Asuransi (tahunan)", "Insurance (annual)", 35000)],
       notes=L("Biaya pangkal Rp10.500.000 sama untuk semua gelombang; total pembayaran awal Rp11.415.000 (pangkal + biaya tahunan Rp115.000 + SPP Juli 2027 Rp800.000). Promo potongan uang pangkal: Early Bird Intern 25% (17 Nov 2025–31 Mar 2026, khusus peserta dari TK Maitreyawira), Early Bird Ekstern 10% (17 Nov 2025–31 Mar 2026, dari TK umum), Gelombang I Intern 15% (1 Apr–30 Sep 2026); potongan saudara kandung Rp500.000 (semua gelombang, sampai kuota terpenuhi). Formulir pendaftaran Rp200.000. Belum termasuk seragam dan buku paket (dibeli di Koperasi Sekolah). Tidak ada uang pangkal saat naik kelas. HATI-HATI: gambar rincian ini diunggah akun pihak ketiga (@pusat.info.sumsel, berlabel 'AI content'), bukan akun resmi sekolah; konfirmasi ke sekolah (CP Admin SD 085380808003 tertera di dokumen).",
               "Entry (pangkal) fee Rp10,500,000 is the same in every wave; first-payment total Rp11,415,000 (entry fee + annual fees Rp115,000 + July 2027 tuition Rp800,000). Entry-fee discounts: Early Bird Intern 25% (17 Nov 2025–31 Mar 2026, for pupils from Maitreyawira kindergarten), Early Bird External 10% (17 Nov 2025–31 Mar 2026, other kindergartens), Wave I Intern 15% (1 Apr–30 Sep 2026); sibling discount Rp500,000 (all waves, while quota lasts). Registration form Rp200,000. Uniforms and textbooks not included (bought at the school cooperative). No entry fee on moving up a grade. CAUTION: this fee table was posted by a third-party account (@pusat.info.sumsel, labelled 'AI content'), not the school's official account; confirm with the school (admin contact 085380808003 is printed on the document)."),
       source={"title": "Rincian Biaya SPMB SD Maitreyawira TP 2027/2028 (unggahan Instagram @pusat.info.sumsel, 5 Mei 2026)", "url": "https://www.instagram.com/p/DX8D-P0zK9K/", "published": "2026-05-05"},
       checked=CHK)


# --- Yayasan Pendidikan Harapan Medan, Kampus 1: six units, TA 2026/2027 (official Instagram account)
HRP_SRC = {"title": "Pendaftaran Peserta Didik Baru Kampus 1 TA 2026-2027 – rincian biaya (Instagram resmi @yaspendharmedan, 24 Des 2025)",
           "url": "https://www.instagram.com/p/DSo_rZhE0bv/", "published": "2025-12-24"}
HRP = dict(city="Kota Medan", district="Medan Maimun", website="https://www.harapan.ac.id",
           address="Jl. Imam Bonjol No.35, Jati, Kec. Medan Maimun, Kota Medan, Sumatera Utara 20152")
HRP_UNITS = [  # slug, name, level, sarana, pangkal, spp, total
    ("tk-harapan-1-medan", "TK Harapan 1 Medan", "TK", 1000000, 4000000, 650000, 6150000),
    ("sd-harapan-1-medan", "SD Harapan 1 Medan", "SD", 1250000, 4500000, 750000, 7000000),
    ("sd-harapan-2-medan", "SD Harapan 2 Medan", "SD", 1500000, 4500000, 850000, 7350000),
    ("smp-harapan-1-medan", "SMP Harapan 1 Medan", "SMP", 1500000, 5500000, 850000, 8350000),
    ("smp-harapan-2-medan", "SMP Harapan 2 Medan", "SMP", 1100000, 5200000, 800000, 7600000),
    ("sma-harapan-1-medan", "SMA Harapan 1 Medan", "SMA", 1750000, 6500000, 1000000, 9750000),
]
def rp(n): return "Rp" + f"{n:,}".replace(",", ".")
for slug, name, lvl, sarana, pangkal, spp, total in HRP_UNITS:
    upsert(slug, name=name, level=lvl, year="2026/2027", **HRP, registrationFee=500000, entryFee={"min": pangkal},
           tuition={"amount": spp, "period": "month"}, otherFees=[fee("Uang sarana pendidikan (sekali bayar)", "Education facilities fee (one-off)", sarana)],
           notes=L(f"Rincian Kampus 1 (Jl. Imam Bonjol No.35) TA 2026/2027: pendaftaran Rp500.000, uang sarana pendidikan {rp(sarana)}, uang pangkal {rp(pangkal)}, uang sekolah {rp(spp)} per bulan; total biaya awal {rp(total)} (termasuk uang sekolah bulan pertama). Diskon uang pangkal 50% untuk pendaftaran 17 Nov 2025–28 Feb 2026 (syarat dan ketentuan berlaku). Kampus II (Johor, Deli Tua) tidak tercantum dalam tabel ini. Sumber: unggahan Instagram resmi Yayasan Pendidikan Harapan.",
                   f"Campus 1 (Jl. Imam Bonjol No.35) breakdown for 2026/2027: registration Rp500,000, education facilities fee {rp(sarana)}, entry fee {rp(pangkal)}, tuition {rp(spp)} per month; total initial payment {rp(total)} (including the first month's tuition). 50% entry-fee discount for registration 17 Nov 2025–28 Feb 2026 (terms apply). Campus II (Johor, Deli Tua) is not in this table. Source: official Instagram post of Yayasan Pendidikan Harapan."),
           source=HRP_SRC, checked=CHK)
