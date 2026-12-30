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

# --- Second batch (thin schools found after the checklist)
# Sources: https://cahayaquran.sch.id (and /ppdb/register), https://adventmenteng.sch.id/spmb-2027-2028/ (poster image,
# published 2026-10-01), https://www.providentia.sch.id/index.php/pendaftaran/ (no academic year stated) and
# https://spmb.surauminang.sch.id (SMPIT requirements; address as printed there).
CQ = {"title": "PPDB 2027/2028 SD Cahaya Qur'an (situs resmi)", "url": "https://cahayaquran.sch.id"}
add_admission("sdit-cahaya-quran-depok", {"level": "SD", "academicYear": "2027/2028",
    "period": L("Dibuka mulai 1 Agustus 2026; gelombang berjalan 10 Agustus–10 November 2026.",
                "Open from 1 August 2026; the listed wave ran 10 August–10 November 2026."),
    "steps": steps(("Isi data calon siswa di situs sekolah.", "Enter the child's data on the school website."),
                   ("Unggah bukti pembayaran pendaftaran.", "Upload the proof of payment."),
                   ("Cek status pendaftaran dengan kode PSB.", "Check the application status with the PSB code.")),
    "documents": [], "notes": L("Besaran biaya tidak dipublikasikan di situs.", "Fee amounts are not published on the site."),
    "source": CQ, "checked": CHK})

AD = {"title": "SPMB 2027/2028 – Perguruan Advent Menteng (situs resmi)", "url": "https://adventmenteng.sch.id/spmb-2027-2028/", "published": "2026-10-01"}
add_admission("perguruan-advent-menteng", {"level": "SMP", "academicYear": "2027/2028",
    "period": L("Pendaftaran mulai Agustus 2026.", "Registration from August 2026."),
    "steps": steps(("Daftar lewat tautan formulir daring yang ada di halaman SPMB.", "Register through the online form linked on the SPMB page.")),
    "documents": [], "notes": L("Berlaku untuk murid baru dan pindahan TK–SMP. Biaya tidak dicantumkan.", "Applies to new and transfer students, TK–SMP. Fees are not listed."),
    "source": AD, "checked": CHK})

PV = {"title": "Pendaftaran – Sekolah Providentia (situs resmi)", "url": "https://www.providentia.sch.id/index.php/pendaftaran/"}
add_admission("sekolah-providentia-jakarta", {"level": "SD", "academicYear": "2026/2027",
    "steps": steps(("Beli formulir pendaftaran.", "Buy the registration form."), ("Kembalikan formulir beserta persyaratan.", "Return it with the requirements."),
                   ("Pengamatan dan wawancara.", "Observation and interview."), ("Lakukan pembayaran.", "Pay."),
                   ("Beli seragam dan buku.", "Buy uniforms and books.")),
    "documents": steps(("Fotokopi akta lahir", "Copy of birth certificate"), ("Fotokopi kartu keluarga", "Copy of family card"),
                       ("Fotokopi KTP orang tua", "Copy of parents' ID cards"), ("Fotokopi surat permandian (khusus Katolik)", "Copy of baptism certificate (Catholic applicants)"),
                       ("Surat pindah dan surat mutasi (khusus pindahan)", "Transfer letters (transfer students)")),
    "test": L("Pengamatan dan wawancara.", "Observation and interview."), "notes": noyear(), "source": PV, "checked": CHK})

add_admission("smpit-surau-minang-padang", {"level": "SMP", "academicYear": "2027/2028",
    "period": L("Pembukaan 11 November 2026. Gelombang 1: Nov 2026–Jan 2027; gelombang 2: Feb–Apr 2027; gelombang 3: Mei–Juli 2027.",
                "Opens 11 November 2026. Wave 1: Nov 2026–Jan 2027; wave 2: Feb–Apr 2027; wave 3: May–July 2027."),
    "steps": [],
    "documents": steps(("Ijazah SD/MI (bisa menyusul)", "SD/MI certificate (may follow)"), ("Fotokopi akta lahir", "Copy of birth certificate"),
                       ("Fotokopi kartu keluarga", "Copy of family card"), ("Pasfoto 3x4 (4 lembar)", "Four 3x4 photos")),
    "source": PAD, "checked": CHK})
ensure_school("smpit-surau-minang-padang", name="SMPIT Surau Minang Padang", city="Kota Padang", levels=["SMP"],
              address="Komplek Yayasan Pendidikan Surau Minang, Kampung Lalang (belakang Kantor Pos Kuranji), Kel. Pasar Ambacang, Kec. Kuranji, Kota Padang",
              website="https://spmb.surauminang.sch.id")

# --- Third batch: new schools and two updates, all 2027/2028, from the schools' own sites
# - SDIA Al-Azhar 32 Padang: https://pmb.sdia32padang.sch.id/
# - SDIT Salsabila Bekasi: https://spmb.salsabila.sch.id/assets/uploads/sd/setting/1788532904827.pdf
# - Semen Padang Schools: https://semenpadangschools.id/pendaftaran-spmb-semen-padang-schools-tahun-2027-2028-telah-dibuka/
#   (published 2026-10-07) and the TK, SD and SMK brochure images on https://spmb.semenpadangschools.id/testimonials/
# - SD Islam Sultan Agung 3 Semarang: https://sd03.sula.sch.id/informasi-spmb/
# - Al Bashirah Makassar: https://al-bashirah.sch.id/spmb
# - SMP Muhammadiyah 9 Surabaya: https://smpmuhammadiyah9.sch.id/wp-content/uploads/2026/08/BROSUR-SMPM9-2027-2028.pdf
# - SDIT Istiqomah Lembang: https://sditistiqomahlembang.sch.id/page/informasi-spmb-tahun-ajaran-20272028
# - Sekolah Bunyan Indonesia: https://pmb.bunyan.co.id/assets/panduan-spmb.pdf (district from the Kemendikdasmen school list)
# - SMP IT Cordova Samarinda: https://smpitcordova.org/spmb/
Y = "2027/2028"


def add(slug, name, city, level, source, **kw):
    upsert(slug, name=name, city=city, level=level, year=Y, source=source, checked=CHK, **kw)


M = "month"
P32 = {"title": "PMB SDIA 32 Padang TP 2027/2028 (situs resmi)", "url": "https://pmb.sdia32padang.sch.id/"}
add("sd-islam-al-azhar-32-padang", "SD Islam Al-Azhar 32 Padang", "Kota Padang", "SD", P32, website="https://pmb.sdia32padang.sch.id/",
    registrationFee=350000, entryFee={"min": 16500000, "max": 17500000}, tuition={"amount": 1250000, "period": M},
    otherFees=[fee("Jam'iyyah/komite (per tahun)", "Association/committee (per year)", 250000), fee("Uang mahar TPQ", "TPQ entry fee", 300000)],
    notes=L("Uang mahar Rp16,5 juta (dari TK Al-Azhar) atau Rp17,5 juta (TK lain). SPP reguler Rp1,25 juta; bilingual/tahfizh/digital Rp1,375 juta. Buku dan seragam menyusul. Pendaftaran sudah ditutup saat dicek.",
            "Entry (\"mahar\") fee Rp16.5M (from an Al-Azhar kindergarten) or Rp17.5M (others). Regular tuition Rp1.25M; bilingual/tahfizh/digital Rp1.375M. Books and uniforms to be announced. Registration was closed when checked."))

SAL = {"title": "Rincian Biaya SDIT Salsabila 2027/2028 (situs resmi, PDF)", "url": "https://spmb.salsabila.sch.id/assets/uploads/sd/setting/1788532904827.pdf"}
add("salsabila-islamic-school-bekasi", "Salsabila Islamic School Bekasi", "Kota Bekasi", "SD", SAL,
    registrationFee=800000, entryFee={"min": 18000000}, tuition={"amount": 1300000, "period": M},
    otherFees=[fee("Administrasi pendidikan (1 tahun)", "Education administration (1 year)", 7200000), fee("Komite (1 tahun)", "Committee (1 year)", 250000),
               fee("Infaq pendidikan", "Education infaq", 500000)],
    notes=L("Total awal Rp27,25 juta termasuk SPP Juli 2027. Diskon bersyarat (mis. Rp4 juta untuk pendaftar eksternal yang melunasi s.d. 31 Desember 2026). Snack/katering wajib Rp30.000 per hari belajar.",
            "Initial total Rp27.25M including July 2027 tuition. Conditional discounts (e.g. Rp4M for external applicants paying in full by 31 December 2026). Compulsory snack/catering Rp30,000 per school day."))

SP = {"title": "Pendaftaran SPMB Semen Padang Schools 2027/2028 (situs resmi)", "url": "https://semenpadangschools.id/pendaftaran-spmb-semen-padang-schools-tahun-2027-2028-telah-dibuka/", "published": "2026-10-07"}
SPB = {"title": "Brosur SPMB 2027/2028 Semen Padang Schools (situs SPMB resmi)", "url": "https://spmb.semenpadangschools.id/testimonials/"}
SPA = dict(address="Komplek Social Center PT Semen Padang, Indarung, Padang", website="https://spmb.semenpadangschools.id/")
NAME_SP, SPS = "Semen Padang Schools", "semen-padang-schools"
add(SPS, NAME_SP, "Kota Padang", "TK", SPB, **SPA, registrationFee=150000, entryFee={"min": 1500000}, tuition={"amount": 420000, "period": M},
    notes=L("Uang partisipasi Tahap I Rp1,5 juta. Belum termasuk perlengkapan.", "Participation fee, stage I: Rp1.5M. Supplies not included."))
add(SPS, NAME_SP, "Kota Padang", "SD", SPB, registrationFee=150000, entryFee={"min": 4000000}, tuition={"amount": 450000, "period": M},
    notes=L("Uang partisipasi Tahap 1 (12 Agustus–31 Desember 2026) Rp4 juta; tahap berikutnya tidak tercantum di brosur SD.",
            "Participation fee for stage 1 (12 August–31 December 2026): Rp4M; later stages are not on the SD brochure."))
add(SPS, NAME_SP, "Kota Padang", "SMP", SPB, registrationFee=150000, entryFee={"min": 3300000, "max": 5700000}, tuition={"amount": 430000, "period": M},
    notes=L("Uang partisipasi menurut tahap; rincian lihat seed_fix_2026_12_30.py.", "Participation fee by stage; see seed_fix_2026_12_30.py."))
add(SPS, NAME_SP, "Kota Padang", "SMA", SP, registrationFee=150000, tuition={"amount": 500000, "period": M},
    notes=L("Uang partisipasi tidak dicantumkan.", "The participation (entry) fee is not listed."))
add(SPS, NAME_SP, "Kota Padang", "SMK", SPB, registrationFee=150000, entryFee={"min": 2400000, "max": 4500000}, tuition={"amount": 450000, "period": M},
    notes=L("Uang investasi pendidikan menurut tahap: Rp2,4 juta (s.d. 31 Des 2026), Rp3,1 juta (Jan–Apr 2027), Rp4,1 juta (Mei–Jun 2027), Rp4,5 juta (mulai Juli 2027). Belum termasuk perlengkapan.",
            "Education investment fee by stage: Rp2.4M (to 31 Dec 2026), Rp3.1M (Jan–Apr 2027), Rp4.1M (May–Jun 2027), Rp4.5M (from July 2027). Supplies not included."))

SA3 = {"title": "Informasi SPMB SD Islam Sultan Agung 3 2027/2028 (situs resmi)", "url": "https://sd03.sula.sch.id/informasi-spmb/"}
add("sd-islam-sultan-agung-3-semarang", "SD Islam Sultan Agung 3 Semarang", "Kota Semarang", "SD", SA3, district="Tembalang",
    address="Jl. Perum Bumi Wanamukti Blok N 2.15, Sambiroto, Tembalang, Kota Semarang", website="https://sd03.sula.sch.id/", religion="Islam",
    registrationFee=100000, entryFee={"min": 12000000, "max": 16000000}, tuition={"amount": 900000, "period": M},
    otherFees=[fee("Paket seragam", "Uniform package", 1800000)],
    notes=L("DPI menurut gelombang: Rp12 juta (April–Agustus 2026), Rp14 juta (September–Desember 2026), Rp16 juta (Januari–Juli 2027).",
            "Development fee (DPI) by wave: Rp12M (April–August 2026), Rp14M (September–December 2026), Rp16M (January–July 2027)."))

AB = {"title": "SPMB Al Bashirah 2027/2028 (situs resmi)", "url": "https://al-bashirah.sch.id/spmb"}
NAME_AB, ABS = "Madrasah & SMAS IT Al-Bashirah Makassar", "al-bashirah-makassar"
ABA = dict(address="Jl. Inspeksi PAM Manggala, Kota Makassar", website="https://al-bashirah.sch.id/", religion="Islam")
add(ABS, NAME_AB, "Kota Makassar", "SD", AB, **ABA, registrationFee=175000, entryFee={"min": 5970000}, tuition={"amount": 370000, "period": M},
    otherFees=[fee("Buku paket", "Textbooks", 788000), fee("Map rapor", "Report folder", 125000)],
    notes=L("MIS. Infaq bulanan Rp370.000; seragam gratis; diskon hingga Rp2 juta untuk gelombang I (1 Des 2026–28 Feb 2027).",
            "MIS (Islamic primary). Monthly infaq Rp370,000; free uniforms; up to Rp2M off in wave I (1 Dec 2026–28 Feb 2027)."))
add(ABS, NAME_AB, "Kota Makassar", "SMP", AB, entryFee={"min": 5000000}, tuition={"amount": 350000, "period": M},
    otherFees=[fee("Seragam 4 set (putra)", "Uniforms, 4 sets (boys)", 780000), fee("Seragam 4 set (putri)", "Uniforms, 4 sets (girls)", 1200000),
               fee("Buku umum & agama", "General and religious books", 1550000), fee("Penunjang pelajaran", "Learning support", 155000),
               fee("Komite (1 tahun)", "Committee (1 year)", 120000), fee("Rapor MTs", "Report book", 125000)],
    notes=L("MTs. Diskon hingga Rp2 juta untuk gelombang I.", "MTs (Islamic junior secondary). Up to Rp2M off in wave I."))
add(ABS, NAME_AB, "Kota Makassar", "SMA", AB, registrationFee=150000, entryFee={"min": 4000000}, tuition={"amount": 300000, "period": M},
    otherFees=[fee("Buku", "Books", 1000000), fee("Seragam putra", "Uniforms (boys)", 800000), fee("Seragam putri", "Uniforms (girls)", 1270000),
               fee("Map rapor", "Report folder", 100000), fee("Dana Pos (1 tahun)", "Pos fund (1 year)", 120000), fee("Kartu siswa", "Student card", 30000)],
    notes=L("SMAS IT. Uang pangkal = sarana prasarana; potongan hingga Rp2 juta untuk gelombang I.",
            "SMAS IT. Entry fee = facilities fee; up to Rp2M off in wave I."))
ensure_school(ABS, name=NAME_AB, city="Kota Makassar", levels=["TK", "SD", "SMP", "SMA"])

M9 = {"title": "Brosur SPMB SMP Muhammadiyah 9 Surabaya 2027/2028 (situs resmi, PDF)", "url": "https://smpmuhammadiyah9.sch.id/wp-content/uploads/2026/08/BROSUR-SMPM9-2027-2028.pdf"}
add("smp-muhammadiyah-9-surabaya", "SMP Muhammadiyah 9 Surabaya", "Surabaya", "SMP", M9, address="Jl. Jojoran I No. 50, Surabaya",
    website="https://smpmuhammadiyah9.sch.id/", religion="Islam", registrationFee=400000, entryFee={"min": 8000000},
    tuition={"amount": 495000, "period": M},
    otherFees=[fee("Kegiatan (setahun)", "Activities (one year)", 3600000), fee("Seragam putra", "Uniforms (boys)", 2550000), fee("Seragam putri", "Uniforms (girls)", 2700000)],
    notes=L("Uang pangkal = uang gedung Rp5 juta + pengembangan sarpras Rp3 juta. Diskon untuk keduanya: 75% jalur inden (Agustus–Oktober 2026), 50% jalur prestasi, mitra warga Muhammadiyah dan zonasi.",
            "Entry fee = building fee Rp5M + facilities development Rp3M. Discounts on both: 75% early reservation (August–October 2026), 50% achievement, Muhammadiyah-partner and zoning tracks."))
add_admission("smp-muhammadiyah-9-surabaya", {"level": "SMP", "academicYear": Y,
    "period": L("Inden Agustus–Oktober 2026; jalur prestasi/mitra/zonasi Januari–April 2027; reguler Mei–Juli 2027.",
                "Early reservation August–October 2026; achievement/partner/zoning January–April 2027; regular May–July 2027."),
    "steps": steps(("Daftar di sekolah atau online lewat situs.", "Register at the school or online."), ("Ikuti tes wawancara, akademik dan non-akademik.", "Take the interview, academic and non-academic tests."),
                   ("Lihat pengumuman lalu daftar ulang.", "Check the results, then re-register.")),
    "documents": steps(("Akta kelahiran", "Birth certificate"), ("Kartu keluarga", "Family card"), ("NISN", "National student number (NISN)"), ("SKL (jalur reguler)", "Graduation letter (regular track)")),
    "test": L("Wawancara, tes akademik dan non-akademik.", "Interview, academic and non-academic tests."), "source": M9, "checked": CHK})

IQ = {"title": "Informasi SPMB SDIT Istiqomah Lembang 2027/2028 (situs resmi)", "url": "https://sditistiqomahlembang.sch.id/page/informasi-spmb-tahun-ajaran-20272028"}
add("sdit-istiqomah-lembang", "SDIT Istiqomah Lembang", "Kabupaten Bandung Barat", "SD", IQ, district="Lembang",
    address="Jl. Kayu Ambon No. 36, Lembang, Kabupaten Bandung Barat", website="https://sditistiqomahlembang.sch.id/", religion="Islam",
    registrationFee=450000, entryFee={"min": 12350000, "max": 12455000}, tuition={"amount": 450000, "period": M},
    notes=L("Biaya masuk Rp12,35 juta (putra) / Rp12,455 juta (putri), sudah termasuk SPP Juli 2027.",
            "Entry package Rp12.35M (boys) / Rp12.455M (girls), including July 2027 tuition."))
add_admission("sdit-istiqomah-lembang", {"level": "SD", "academicYear": Y,
    "period": L("Pendaftaran 1 Januari–28 Februari 2027; observasi 6 Maret; hasil 13 Maret; daftar ulang 15–31 Maret 2027.",
                "Registration 1 January–28 February 2027; observation 6 March; results 13 March; re-registration 15–31 March 2027."),
    "steps": steps(("Isi formulir dan bayar biaya pendaftaran dan observasi Rp450.000.", "Fill in the form and pay the Rp450,000 registration and observation fee."),
                   ("Ikuti observasi kematangan.", "Attend the readiness observation."),
                   ("Daftar ulang: minimal 50% dalam 10 hari setelah diterima.", "Re-register: at least 50% within 10 days of acceptance.")),
    "documents": steps(("Usia minimal 6 tahun pada Juli 2027", "At least 6 years old in July 2027")),
    "test": L("Observasi kematangan.", "Readiness observation."), "source": IQ, "checked": CHK})

BY = {"title": "Panduan SPMB Sekolah Bunyan Indonesia 2027/2028 (situs resmi, PDF)", "url": "https://pmb.bunyan.co.id/assets/panduan-spmb.pdf"}
NAME_BY, BYS = "Sekolah Bunyan Indonesia Telajung Bekasi", "sekolah-bunyan-indonesia-telajung-bekasi"
add(BYS, NAME_BY, "Kabupaten Bekasi", "TK", BY, district="Cikarang Barat", address="Telajung, Cikarang Barat, Kabupaten Bekasi",
    website="https://pmb.bunyan.co.id/", religion="Islam", registrationFee=300000, entryFee={"min": 2500000}, tuition={"amount": 275000, "period": M},
    otherFees=[fee("Seragam", "Uniforms", 650000), fee("Program 1 tahun (TK A; TK B Rp2,3 juta)", "One-year programme (TK A; TK B Rp2.3M)", 2050000),
               fee("Kesehatan", "Health", 125000), fee("Media/buku pelajaran", "Media and books", 700000), fee("Pemeliharaan inventaris", "Inventory maintenance", 50000)],
    notes=L("Total TK A Rp6,65 juta, TK B Rp6,9 juta. Sumber menulis SPP 'Rp275.00' (dibaca Rp275.000).",
            "Total TK A Rp6.65M, TK B Rp6.9M. The source prints tuition as 'Rp275.00' (read as Rp275,000)."))
add(BYS, NAME_BY, "Kabupaten Bekasi", "SD", BY, registrationFee=500000, entryFee={"min": 6000000}, tuition={"amount": 500000, "period": M},
    otherFees=[fee("Seragam", "Uniforms", 1000000), fee("Program 1 tahun", "One-year programme", 1700000), fee("Kesehatan", "Health", 130000),
               fee("Media/buku pelajaran", "Media and books", 850000), fee("Pemeliharaan inventaris", "Inventory maintenance", 100000)],
    notes=L("SDIT Bunyan Indonesia Telajung. Total dana awal tahun Rp10,78 juta termasuk SPP Juli. Ada potongan uang pangkal menurut jalur.",
            "SDIT Bunyan Indonesia Telajung. First-year initial total Rp10.78M including July tuition. Entry-fee discounts apply for some tracks."))
for lv, program, total_id, total_en in (("SMP", 3100000, "Rp17,825 juta (ikhwan) / Rp18,025 juta (akhwat)", "Rp17.825M (boys) / Rp18.025M (girls)"),
                                        ("SMA", 3300000, "Rp18,025 juta (ikhwan) / Rp18,225 juta (akhwat)", "Rp18.025M (boys) / Rp18.225M (girls)")):
    add(BYS, NAME_BY, "Kabupaten Bekasi", lv, BY, registrationFee=500000, entryFee={"min": 7000000}, tuition={"amount": 1500000, "period": M},
        otherFees=[fee("Keasramaan (dibayar di awal)", "Boarding (paid on entry)", 3000000), fee("Program 1 tahun", "One-year programme", program),
                   fee("Seragam putra", "Uniforms (boys)", 1650000), fee("Seragam putri", "Uniforms (girls)", 1850000),
                   fee("Kesehatan", "Health", 225000), fee("Media/buku pelajaran", "Media and books", 850000)],
        notes=L(f"Unit berasrama (IT). Total awal {total_id} termasuk SPP Juli. Sumber menulis uang pangkal akhwat 'Rp7.000.0000' (dibaca Rp7 juta).",
                f"Boarding unit. Initial total {total_en} including July tuition. The source prints the girls' entry fee as 'Rp7.000.0000' (read as Rp7M)."))

CD = {"title": "SPMB 2027/2028 SMP IT Cordova Samarinda (situs SPMB resmi)", "url": "https://smpitcordova.org/spmb/"}
add("smp-it-cordova-samarinda", "SMP IT Cordova Samarinda", "Kota Samarinda", "SMP", CD, district="Samarinda Ulu",
    address="Komplek Perum Kehutanan, Jl. Drs. H. Anang Hasyim RT 20, Air Hitam, Samarinda Ulu, Samarinda", website="https://cordovasmr.sch.id/",
    religion="Islam", registrationFee=200000,
    notes=L("Hanya biaya pendaftaran yang diumumkan; uang pangkal dan SPP tidak dicantumkan.", "Only the registration fee is published; entry fee and tuition are not listed."))
add_admission("smp-it-cordova-samarinda", {"level": "SMP", "academicYear": Y,
    "period": L("Pendaftaran 2 November–9 Desember 2026; tes gelombang 1: 27–28 November; gelombang 2: 11 Desember 2026.",
                "Registration 2 November–9 December 2026; wave 1 test 27–28 November; wave 2 test 11 December 2026."),
    "steps": steps(("Pilih jalur (reguler, alumni SDIT Cordova, prestasi, atau takhasus).", "Choose a track (regular, SDIT Cordova alumni, achievement or takhasus)."),
                   ("Isi formulir di situs SPMB dan bayar Rp200.000.", "Fill in the SPMB form and pay Rp200,000."), ("Ikuti tes seleksi.", "Take the selection test.")),
    "documents": steps(("Akta kelahiran (JPG/PDF)", "Birth certificate (JPG/PDF)"), ("Kartu keluarga (JPG/PDF)", "Family card (JPG/PDF)"),
                       ("Foto calon siswa", "Child's photo"), ("Sertifikat prestasi (jika ada)", "Achievement certificates (if any)")),
    "source": CD, "checked": CHK})
