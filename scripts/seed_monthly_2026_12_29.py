"""Monthly data update, 29 December 2026. All sources are the schools' own sites/portals, read 2026-12-29.

Thin-school checklist and follow-up:
- SD Muhammadiyah 4 Pucang Surabaya: SPMB assistant https://mudipat.sch.id/spmb/chat (fees, requirements, waves and flow
  embedded in the page). The fee text states no year; 2027/2028 comes from the age cut-off (1 July 2027), the 2026-2027
  waves and the SPMB login page "SPMB 2027/2028" (yearAssumed). Address from https://mudipat.co/ppdb (article of 2020).
- Islamic Brilliant School (TK) Batu: https://islamicbrilliant.sch.id/kegiatan/pmb-tk-ibs-2027-2028/ and its "Rincian Biaya
  Pendidikan 2027/2028" PDF (stated year).
- SD Islam Abu Dzar Ciputat: https://spmb.abudzar.sch.id/index.php/persyaratan-sd-islam (2027/2028 admission) and the
  school's 2026/2027 SD brochure (image PDF on Google Drive, linked from the SPMB site).
- SMP Semen Gresik: https://ppdb.smpsemengresik.sch.id/ (2027/2028 registration steps).
- SDIT Padang Islamic School: https://spmb.surauminang.sch.id (2027/2028 requirements and waves).
- Sekolah Islam Nurus Sunnah Semarang: https://nurussunnah.sch.id/2026/08/06/spmb-nurus-sunnah-2027-2028/ (published
  2026-08-06) and https://nurussunnah.sch.id/ppdb/ (flow and documents).
- SMA Santa Angela Bandung: "Panduan SPMB Online TA 2027/2028" (image PDF) linked from the campus SPMB page.
- Admission pages that state no academic year (entered as 2026/2027 and flagged in the notes):
  https://www.tunasglobaldepok.com/biaya-pendidikan-pendaftaran-online ,
  https://charisglobalschool.com/tes-ppdb-3/ , https://sna.sch.id/enrolment ,
  https://stella-maris.sch.id/admission.html , https://globalprestasi.sch.id/elementary-school/
"""
from seedlib import *

CHK = "2026-12-29"


def steps(*pairs):
    return [L(i, e) for i, e in pairs]


NOYEAR_ID = "Halaman resmi tidak menyebut tahun ajaran; dicatat sebagai 2026/2027 (asumsi saat dicek). Konfirmasi ke sekolah."
NOYEAR_EN = "The official page states no academic year; recorded as 2026/2027 (assumed at the time of checking). Confirm with the school."


def noyear(extra_id="", extra_en=""):
    return L((NOYEAR_ID + " " + extra_id).strip(), (NOYEAR_EN + " " + extra_en).strip())


# --- SD Muhammadiyah 4 Pucang Surabaya
MU = {"title": "SPMB MUDIPAT Assistant – SD Muhammadiyah 4 Pucang (situs resmi)", "url": "https://mudipat.sch.id/spmb/chat"}
upsert("sd-muhammadiyah-4-pucang-surabaya", name="SD Muhammadiyah 4 Pucang Surabaya", city="Surabaya", level="SD",
       year="2027/2028", source=MU, checked=CHK, yearAssumed=True, address="Jl. Pucang Anom 93, Surabaya",
       registrationFee=700000, entryFee={"min": 17500000, "max": 18000000}, tuition={"amount": 1550000, "period": "month"},
       otherFees=[fee("BKS (program reguler)", "BKS fee (regular programme)", 4742000),
                  fee("Seragam putra", "Uniforms (boys)", 3690000), fee("Seragam putri", "Uniforms (girls)", 4660000)],
       notes=L("DPP: reguler dan tahfidz Rp17,5 juta, CIP (Cambridge) Rp18 juta. SPP: reguler Rp1,55 juta, tahfidz Rp1,7 juta, CIP Rp1,85 juta. BKS: reguler Rp4,742 juta, tahfidz Rp5,392 juta, CIP Rp5,417 juta. Subsidi DPP untuk lulusan TK ABA/mitra/umum: gelombang 1 Rp3/2,5/2 juta, gelombang 2 Rp2/1,5/1 juta. Tahun ajaran disimpulkan dari portal SPMB 2027/2028 (batas usia per 1 Juli 2027).",
               "Development fee (DPP): regular and tahfidz Rp17.5M, CIP (Cambridge) Rp18M. Tuition: regular Rp1.55M, tahfidz Rp1.7M, CIP Rp1.85M per month. BKS: regular Rp4.742M, tahfidz Rp5.392M, CIP Rp5.417M. DPP discount for ABA/partner/other kindergarten leavers: wave 1 Rp3M/2.5M/2M, wave 2 Rp2M/1.5M/1M. Academic year inferred from the 2027/2028 SPMB portal (age cut-off 1 July 2027)."))
add_admission("sd-muhammadiyah-4-pucang-surabaya", {"level": "SD", "academicYear": "2027/2028",
    "period": L("Gelombang 1: daftar September–Oktober 2026, pemetaan dan pengumuman November 2026. Gelombang 2: daftar November–Desember 2026, pemetaan dan pengumuman Januari 2027.",
                "Wave 1: register September–October 2026, assessment and results November 2026. Wave 2: register November–December 2026, assessment and results January 2027."),
    "steps": steps(("Masukkan nomor WA, nama dan tanggal lahir anak pada aplikasi SPMB.", "Enter your WhatsApp number and the child's name and birth date in the SPMB app."),
                   ("Terima nomor virtual account lewat WA dan bayar formulir.", "Receive a virtual account number by WhatsApp and pay the form fee."),
                   ("Login, isi data siswa dan unggah berkas.", "Log in, fill in the student data and upload the documents."),
                   ("Ikuti pemetaan/observasi.", "Attend the assessment/observation."),
                   ("Lihat pengumuman dan informasi daftar ulang di grup WA.", "Get the results and re-registration details in the WhatsApp group.")),
    "documents": steps(("Usia minimal 5 tahun 10 bulan per 1 Juli 2027", "Minimum age 5 years 10 months on 1 July 2027"), ("Foto", "Photo"), ("Akta lahir", "Birth certificate"),
                       ("Kartu keluarga", "Family card"), ("Surat keterangan TK", "Kindergarten letter")),
    "test": L("Pemetaan/observasi.", "Assessment/observation."),
    "source": MU, "checked": CHK})

# --- Islamic Brilliant School (TK) Batu
IBS_OLD = {"title": "Penerimaan Murid Baru TK Islamic Brilliant School 2027/2028 (situs resmi)", "url": "https://islamicbrilliant.sch.id/"}
IBS = {"title": "PMB TK IBS 2027/2028 dan Rincian Biaya Pendidikan (situs resmi)", "url": "https://islamicbrilliant.sch.id/kegiatan/pmb-tk-ibs-2027-2028/"}
IBS_NAME = dict(name="Islamic Brilliant School (IBS) Batu", city="Kota Batu", level="TK", year="2027/2028", checked=CHK)
upsert("islamic-brilliant-school-batu", **IBS_NAME, source=IBS_OLD, tuition={"amount": 300000, "period": "month"},
       notes=L("Entri dari halaman depan situs; rincian lengkap termasuk uang pangkal ada pada entri rincian biaya 2027/2028.",
               "Entry from the home page; the full breakdown, including the entry fee, is in the 2027/2028 fee-schedule entry."))
upsert("islamic-brilliant-school-batu", **IBS_NAME, source=IBS, address="Jl. Sutan Hasan Halim No. 100, Sisir, Kota Batu",
       registrationFee=250000, entryFee={"min": 4500000}, tuition={"amount": 300000, "period": "month"},
       otherFees=[fee("Seragam & atribut", "Uniforms & accessories", 1200000), fee("Buku paket tematik & modul (per tahun)", "Textbooks & modules (per year)", 750000),
                  fee("Alat peraga & bahan belajar (per tahun)", "Teaching aids & materials (per year)", 400000),
                  fee("Kegiatan siswa (per tahun)", "Student activities (per year)", 700000),
                  fee("Asuransi & UKS (per tahun)", "Insurance & school health (per year)", 150000)],
       notes=L("Uang pangkal (sarana & prasarana) Rp4,5 juta, bisa dicicil 2 kali. Diskon uang pangkal 30% (daftar s.d. Desember 2026) atau 20% (s.d. Maret 2027; PDF menulis 'Maret 2026', dibaca 2027 sesuai halaman PMB). Diskon 10%/7% untuk keluarga pengurus/staf/jamaah. Opsional: katering Rp300.000/bulan, antar-jemput sekitar Rp350.000/bulan.",
               "Entry fee (facilities) Rp4.5M, payable in 2 instalments. 30% off the entry fee (register by December 2026) or 20% (by March 2027; the PDF says 'March 2026', read as 2027 per the admission page). 10%/7% discounts for foundation/staff/congregation families. Optional: catering Rp300,000/month, shuttle about Rp350,000/month."))
add_admission("islamic-brilliant-school-batu", {"level": "TK", "academicYear": "2027/2028",
    "steps": steps(("Konsultasi dan tanya jawab dengan admin (WhatsApp) atau kunjungan sekolah.", "Consult the admin (WhatsApp) or visit the school."),
                   ("Isi formulir pendaftaran dan pilih skema pembayaran.", "Fill in the registration form and choose a payment scheme."),
                   ("Observasi dan asesmen kesiapan belajar anak.", "Observation and school-readiness assessment."),
                   ("Daftar ulang dan pengambilan seragam.", "Re-registration and uniform collection.")),
    "documents": [], "test": L("Observasi dan asesmen dalam suasana bermain.", "Play-based observation and assessment."),
    "source": IBS, "checked": CHK})

# --- SD Islam Abu Dzar Ciputat
ABU = {"title": "Persyaratan SPMB SD Islam Abu Dzar (situs resmi)", "url": "https://spmb.abudzar.sch.id/index.php/persyaratan-sd-islam"}
ABU26 = {"title": "Brosur SPMB SD Islam Abu Dzar 2026/2027 (situs SPMB resmi)", "url": "https://spmb.abudzar.sch.id/"}
upsert("sd-islam-abu-dzar-ciputat", name="SD Islam Abu Dzar Ciputat", city="Tangerang Selatan", level="SD", year="2026/2027",
       source=ABU26, checked=CHK, registrationFee=500000, entryFee={"min": 22000000}, tuition={"amount": 1000000, "period": "month"},
       notes=L("Data lama dari brosur 2026/2027: formulir Rp500.000, uang masuk Rp22 juta, SPP Rp1 juta per bulan.",
               "Older data from the 2026/2027 brochure: form Rp500,000, entry fee Rp22M, tuition Rp1M per month."))
add_admission("sd-islam-abu-dzar-ciputat", {"level": "SD", "academicYear": "2027/2028",
    "period": L("Pendaftaran 27 Agustus–25 Oktober 2026; berkas 2–6 November; ujian 7 November; pengumuman 13 November; daftar ulang 13–20 November 2026 (sudah lewat saat dicek).",
                "Registration 27 August–25 October 2026; documents 2–6 November; test 7 November; results 13 November; re-registration 13–20 November 2026 (already closed when checked)."),
    "steps": steps(("Isi formulir daring dan bayar biaya formulir.", "Fill in the online form and pay the form fee."),
                   ("Serahkan berkas dan ikuti ujian seleksi.", "Submit documents and sit the selection test."),
                   ("Lihat pengumuman lalu daftar ulang.", "Check the results, then re-register.")),
    "documents": steps(("Usia minimal 6 tahun pada 1 Juli 2027", "Minimum age 6 on 1 July 2027"), ("Fotokopi akta kelahiran", "Copy of birth certificate"),
                       ("Fotokopi KTP orang tua", "Copy of parents' ID cards"), ("Fotokopi kartu keluarga", "Copy of family card"),
                       ("Pasfoto 3x4 (2 lembar), latar merah", "Two 3x4 photos, red background")),
    "test": L("Membaca, menulis, berhitung; mengaji dasar; kematangan/kemandirian; kuesioner orang tua.",
              "Reading, writing, arithmetic; basic Quran reading; maturity/independence; parent questionnaire."),
    "source": ABU, "checked": CHK})

# --- SMP Semen Gresik
SIG = {"title": "SPMB SMP SIG (Semen Gresik) 2027/2028 (situs resmi)", "url": "https://ppdb.smpsemengresik.sch.id/"}
add_admission("smp-sig-semen-gresik", {"level": "SMP", "academicYear": "2027/2028",
    "steps": steps(("Klik Daftar Sekarang di portal SPMB.", "Click 'Register now' on the SPMB portal."), ("Isi biodata.", "Fill in the personal data."),
                   ("Submit dan cetak kartu pendaftaran.", "Submit and print the registration card."),
                   ("Bayar lewat transfer atau tunai di kantor TU sekolah.", "Pay by transfer or in cash at the school office.")),
    "documents": [], "source": SIG, "checked": CHK})

# --- SDIT Padang Islamic School
PAD = {"title": "SPMB 2027/2028 Yayasan Pendidikan Surau Minang (situs resmi)", "url": "https://spmb.surauminang.sch.id"}
add_admission("sdit-padang-islamic-school-padang", {"level": "SD", "academicYear": "2027/2028",
    "period": L("Pembukaan 11 November 2026. Gelombang 1: Nov 2026–Jan 2027; gelombang 2: Feb–Apr 2027; gelombang 3: Mei–Juli 2027 (ditutup bila kuota penuh).",
                "Opens 11 November 2026. Wave 1: Nov 2026–Jan 2027; wave 2: Feb–Apr 2027; wave 3: May–July 2027 (closes when full)."),
    "steps": [],
    "documents": steps(("Usia minimal 5 tahun 6 bulan", "Minimum age 5 years 6 months"), ("Ijazah TK/RA (bisa menyusul)", "TK/RA certificate (may follow)"),
                       ("Fotokopi akta lahir", "Copy of birth certificate"), ("Fotokopi kartu keluarga", "Copy of family card"), ("Pasfoto 3x4 (4 lembar)", "Four 3x4 photos")),
    "notes": L("Situs menulis batas usia per '1 Juli 2026' walaupun untuk tahun ajaran 2027/2028 (kemungkinan salah ketik).",
               "The site gives the age cut-off as '1 July 2026' although this is the 2027/2028 intake (probably a typo)."),
    "source": PAD, "checked": CHK})

# --- Sekolah Islam Nurus Sunnah Semarang
NS_OLD = {"title": "PPDB Sekolah Islam Nurus Sunnah Semarang (situs resmi)", "url": "https://nurussunnah.sch.id/ppdb/"}
NS = {"title": "SPMB Nurus Sunnah 2027/2028 (situs resmi)", "url": "https://nurussunnah.sch.id/2026/08/06/spmb-nurus-sunnah-2027-2028/", "published": "2026-08-06"}
add_admission("sekolah-islam-nurus-sunnah-semarang", {"level": "SD", "academicYear": "2027/2028",
    "period": L("Gelombang I: 1 Agustus–30 September 2026; gelombang II: 1 Oktober–31 Desember 2026.",
                "Wave I: 1 August–30 September 2026; wave II: 1 October–31 December 2026."),
    "steps": steps(("Lengkapi biodata lewat tautan pendaftaran.", "Complete the personal data through the registration link."),
                   ("Wawancara calon siswa dan orang tua.", "Interview with the child and parents."),
                   ("Pengumuman hasil.", "Results announcement."), ("Daftar ulang dengan melunasi pembayaran.", "Re-register by settling the payment.")),
    "documents": steps(("Fotokopi/scan akta kelahiran", "Copy of birth certificate"), ("Fotokopi/scan kartu keluarga", "Copy of family card"),
                       ("Foto formal 3x4 latar merah", "Formal 3x4 photo, red background"), ("Fotokopi/scan KTP orang tua", "Copy of parents' ID cards"),
                       ("SKTM (bagi yang tidak mampu)", "Low-income letter (if applicable)"), ("Ijazah (dikumpulkan saat terbit)", "Certificate (submit once issued)")),
    "notes": L("Alur dan dokumen dari halaman PPDB (halaman itu masih memuat jadwal 2025); jadwal dari pengumuman SPMB 2027/2028. Ada potongan biaya untuk alumni (s.d. Rp4 juta) dan umum (s.d. Rp2 juta), syarat berlaku. Tes tertulis hanya untuk SMP ke atas.",
               "Flow and documents from the PPDB page (which still shows 2025 dates); schedule from the 2027/2028 announcement. Discounts up to Rp4M (alumni) and Rp2M (others), conditions apply. The written test is only for SMP and above."),
    "source": NS, "checked": CHK})
upsert("sekolah-islam-nurus-sunnah-semarang", name="Sekolah Islam Nurus Sunnah Semarang", city="Kota Semarang", level="SD",
       year="2027/2028", source=NS_OLD, checked=CHK, registrationFee=275000,
       notes=L("Program SD Reguler (target hafalan 3 juz) dan SD Tahfidz (12 juz). Situs hanya mencantumkan biaya pendaftaran; ada potongan untuk siswa berprestasi. Uang pangkal dan SPP tidak dipublikasikan.",
               "Regular SD (memorisation target 3 juz) and Tahfidz SD (12 juz). Only the registration fee is published; there are discounts for achievers. Entry fee and tuition are not published."))

# --- SMA Santa Angela Bandung
SA = {"title": "Panduan SPMB Online TA 2027/2028 – Kampus St. Angela (resmi)",
      "url": "https://client.mycampus.id/PSB/APP/03_Data/SMA-ANGELA/PSB/Source/PANDUAN_SPMB_ONLINE_2027-2028.pdf"}
add_admission("sma-santa-angela-bandung", {"level": "SMA", "academicYear": "2027/2028",
    "steps": steps(("Masukkan email, nomor telepon, dan nama di portal SPMB.", "Enter your email, phone number and name on the SPMB portal."),
                   ("Klik tautan verifikasi yang dikirim ke email.", "Click the verification link sent by email."),
                   ("Unggah foto (jpg) dan isi data singkat.", "Upload a photo (jpg) and fill in brief data."), ("Lakukan pembayaran.", "Pay."),
                   ("Setelah pembayaran dikonfirmasi, lengkapi data diri dan unggah dokumen.", "Once payment is confirmed, complete your data and upload documents."),
                   ("Tunggu pengumuman penerimaan.", "Wait for the admission result.")),
    "documents": [],
    "notes": L("Panduan tidak mencantumkan jumlah biaya, jadwal, atau tes. Alamat kampus: Jl. Merdeka No. 24, Bandung.",
               "The guide gives no amounts, dates or test. Campus address: Jl. Merdeka No. 24, Bandung."),
    "source": SA, "checked": CHK})

# --- Admission pages without a stated academic year
add_admission("smp-nasional-plus-tunas-global-depok", {"level": "SMP", "academicYear": "2026/2027",
    "steps": steps(("Isi formulir pendaftaran daring sesuai kelas.", "Fill in the online form for the grade."),
                   ("Bayar biaya formulir Rp500.000 dan konfirmasi ke sekolah.", "Pay the Rp500,000 form fee and confirm with the school."),
                   ("Ikuti interview dan observasi (online/offline).", "Attend the interview and observation (online/offline)."),
                   ("Terima hasil dan perincian biaya, lalu selesaikan pembayaran.", "Receive the result and fee breakdown, then pay.")),
    "documents": steps(("Akta kelahiran", "Birth certificate"), ("Ijazah/surat pindah dan rapor", "Certificate/transfer letter and report cards"),
                       ("Kartu keluarga", "Family card"), ("KTP orang tua", "Parents' ID cards")),
    "test": L("Interview dan observasi.", "Interview and observation."),
    "notes": noyear("Daftar biaya lengkap dikirim sekolah lewat email/WA.", "The full fee list is sent by the school by email/WhatsApp."),
    "source": {"title": "Biaya pendidikan & pendaftaran online – Sekolah Nasional Plus Tunas Global (situs resmi)",
               "url": "https://www.tunasglobaldepok.com/biaya-pendidikan-pendaftaran-online"}, "checked": CHK})

add_admission("charis-global-school-cikarang", {"level": "SMP", "academicYear": "2026/2027",
    "steps": steps(("Dapatkan dan lengkapi formulir beserta dokumen.", "Get and complete the form with the documents."),
                   ("Kembalikan formulir; jadwal tes diinformasikan bagian Admission.", "Return the form; Admission informs the test schedule."),
                   ("Ikuti tes masuk dan wawancara orang tua dan murid.", "Take the entrance test and parent-student interview."),
                   ("Hasil diumumkan lewat telepon dan/atau surat/email.", "Results are given by phone and/or letter/email."),
                   ("Terdaftar resmi setelah pembayaran selesai.", "Officially enrolled once payment is complete.")),
    "documents": steps(("Fotokopi akta lahir (1 lembar)", "Copy of birth certificate (1)"), ("Fotokopi kartu keluarga (1 lembar)", "Copy of family card (1)"),
                       ("Pasfoto 3x4 (2 lembar)", "Two 3x4 photos"), ("Fotokopi rapor (murid pindahan)", "Copy of report cards (transfer students)")),
    "test": L("Kelas 7: tes Matematika, Bahasa Inggris, IPA dan wawancara.", "Grade 7: Maths, English and Science tests plus interview."),
    "notes": noyear(), "source": {"title": "Tes & PPDB – Charis Global School (situs resmi)", "url": "https://charisglobalschool.com/tes-ppdb-3/"}, "checked": CHK})

add_admission("singapore-national-academy-sidoarjo", {"level": "SD", "academicYear": "2026/2027",
    "steps": steps(("Tanyakan informasi; bisa minta kelas percobaan gratis 2 hari.", "Inquire; a free 2-day trial class can be arranged."),
                   ("Kelas percobaan dan tes masuk (umumnya tidak diwajibkan untuk ELC sampai Year 1).", "Trial class and admission test (generally not required for ELC to Year 1)."),
                   ("Isi formulir aplikasi dan serahkan dokumen.", "Submit the application form and documents."),
                   ("Keputusan penerimaan oleh Kepala Sekolah.", "The Principal makes the admission decision."),
                   ("Bayar lewat Maspion Virtual Account.", "Pay via Maspion Virtual Account.")),
    "documents": steps(("Formulir aplikasi", "Application form"), ("Fotokopi KTP kedua orang tua", "Copies of both parents' ID cards"),
                       ("Fotokopi kartu keluarga", "Copy of family card"), ("Fotokopi akta nikah orang tua", "Copy of parents' marriage certificate"),
                       ("Fotokopi akta lahir anak", "Copy of birth certificate"), ("Fotokopi rapor (dilegalisasi)", "Certified copy of report book"),
                       ("Pasfoto berwarna 3x4 (8 lembar)", "Eight colour 3x4 photos"), ("Surat mutasi dari sekolah sebelumnya", "Transfer letter from previous school")),
    "test": L("Tes Bahasa Inggris, Matematika, dan Sains.", "English, Mathematics and Science."),
    "notes": noyear("Sekolah mencantumkan SPP semua jenjang berkisar Rp38 juta (ELC) sampai Rp130 juta (Year 12) per tahun, belum termasuk pendaftaran, seragam, dll.",
                    "The school gives annual fees from IDR 38M (ELC) to IDR 130M (Year 12), excluding registration, uniforms etc."),
    "source": {"title": "Enrolment – Singapore National Academy (situs resmi)", "url": "https://sna.sch.id/enrolment"}, "checked": CHK})

add_admission("stella-maris-school-bsd", {"level": "SD", "academicYear": "2026/2027",
    "steps": steps(("Ikuti kelas percobaan dan observasi bersama guru dan psikolog.", "Join a trial class observed by teachers and the school psychologist."),
                   ("Terima laporan observasi dan rekomendasi.", "Receive the observation report and recommendation."),
                   ("Jika diterima, bayar enrollment fee untuk mengamankan kursi.", "If accepted, pay the enrolment fee to secure the place."),
                   ("Lengkapi dokumen pendukung.", "Submit the supporting documents.")),
    "documents": [], "test": L("Observasi kelas percobaan.", "Trial-class observation."),
    "notes": noyear("Halaman admission berlaku untuk semua kampus Stella Maris.", "The admission page is shared by all Stella Maris campuses."),
    "source": {"title": "Admissions – Stella Maris International School (situs resmi)", "url": "https://stella-maris.sch.id/admission.html"}, "checked": CHK})

add_admission("global-prestasi-school-bandung", {"level": "SD", "academicYear": "2026/2027",
    "steps": steps(("Beli formulir pendaftaran.", "Buy the registration form."), ("Lengkapi dokumen pendaftaran.", "Complete the registration documents."),
                   ("Jadwalkan observasi dengan konselor sekolah.", "Schedule an observation with the school counsellor.")),
    "documents": steps(("Usia minimal 6 tahun pada bulan Juli", "At least 6 years old by July"), ("Sertifikat TK (minimal 1 tahun)", "Kindergarten certificate (at least 1 year)")),
    "test": L("Observasi kesiapan sekolah.", "Readiness observation."),
    "notes": noyear("Biaya tidak dipublikasikan.", "Fees are not published."),
    "source": {"title": "Elementary School – Global Prestasi School (situs resmi)", "url": "https://globalprestasi.sch.id/elementary-school/"}, "checked": CHK})
