"""Monthly update 16 Dec 2026 (routine run). Sources, all read on 2026-12-16:

1. SDIT Tunas Harapan Ilahi (Cipondoh) - "SPMB 2027 - SDIT Tunas Harapan Ilahi", school's own site,
   https://sdit.thi.or.id/spmb/ . No publish date; fee table cites SK Yayasan No. 01.056/SK-THI/IX/2026
   dated 14 Sep 2026. Year printed on the page: "Biaya SPMB 2027/2028" (not assumed).
2. SD Islam Al-Azhar BSD - official SPMB portal https://spmb.alazhar-bsd.sch.id (persyaratan_sd,
   prosedur_pendaftaran, jadwal_ppdb: "Jadwal SPMB 2027-2028"). No publish date. Only the registration
   fee (Rp400.000) is printed; entry fee/SPP are named but not priced, so none are entered.
3. Lycee Francais de Bali - "Financial regulations 2025 - 2026", school's own PDF
   https://lfbali.com/Financial-regulations-2025-26.pdf (no publish date). Year printed: 2025-2026.
   Only the one-off "first registration fee" tiers (para 7.1) are used; the annual tuition tables
   are merged cells whose grade mapping could not be read reliably, so they are NOT entered.
"""
from seedlib import *

CHK = "2026-12-16"

# 1 ---------------------------------------------------------------
S1 = {"title": "SPMB 2027 – SDIT Tunas Harapan Ilahi (situs resmi)", "url": "https://sdit.thi.or.id/spmb/"}
upsert("sdit-tunas-harapan-ilahi-tangerang", name="SDIT Tunas Harapan Ilahi Tangerang", city="Kota Tangerang",
       level="SD", year="2027/2028", source=S1, checked=CHK,
       registrationFee=500000, entryFee={"min": 18330000},
       tuition={"amount": 1525000, "period": "month"},
       otherFees=[fee("Komite sekolah per bulan", "School committee per month", 25000),
                  fee("Kegiatan siswa per bulan", "Student activities per month", 190000),
                  fee("Buku paket per tahun", "Textbooks per year", 1500000),
                  fee("Perlengkapan siswa (seragam, rapor, foto)", "Student kit (uniform, report, photo)", 2330000),
                  fee("Tabungan Amal Shalih (dikembalikan saat lulus)", "Amal Shalih savings (refunded at graduation)", 1000000)],
       notes=L("Uang pangkal = Dana Pengembangan Pendidikan (DPP). Situs menyebut total biaya pendidikan awal Rp24.900.000 (termasuk SPP, komite, kegiatan Juli 2027 dan tabungan); Beasiswa Alumni TKIT Rp2.000.000 (menjadi Rp22.900.000). Buku paket menyesuaikan di Juli 2027. Ditetapkan SK Yayasan 14 Sep 2026.",
               "Entry fee = Dana Pengembangan Pendidikan (DPP). The site states a first total of Rp24,900,000 (incl. July 2027 tuition, committee, activities and savings); TKIT alumni scholarship Rp2,000,000 (total Rp22,900,000). Textbook cost adjusted in July 2027. Set by foundation decree of 14 Sep 2026."))
add_admission("sdit-tunas-harapan-ilahi-tangerang", {
    "level": "SD", "academicYear": "2027/2028",
    "steps": [L("Pasang aplikasi MyTHI (Android/iPhone)", "Install the MyTHI app (Android/iPhone)"),
              L("Buat akun dengan nomor WhatsApp dan email aktif", "Create an account with an active WhatsApp number and email"),
              L("Isi formulir pendaftaran dan pilih unit SDIT THI", "Fill in the registration form and choose the SDIT THI unit"),
              L("Bayar formulir", "Pay the registration form"),
              L("Lengkapi biodata calon murid dan orang tua beserta berkas", "Complete the student and parent data and upload documents"),
              L("Terima link Pra Wawancara dan Surat Kesepakatan Kerja Sama dari panitia", "Receive the pre-interview link and cooperation agreement letter from the committee"),
              L("Terima tiket dan jadwal wawancara, lalu hadir sesuai jadwal", "Receive the interview ticket and schedule, then attend"),
              L("Pengumuman penerimaan di aplikasi MyTHI", "Admission announcement in the MyTHI app")],
    "documents": [L("Kartu Keluarga", "Family card (Kartu Keluarga)"), L("Akta kelahiran calon murid", "Child's birth certificate"),
                  L("Pas foto terbaru", "Recent photo"), L("Rapor TK (bila ada)", "Kindergarten report (if any)")],
    "test": L("Pra wawancara dan wawancara", "Pre-interview and interview"),
    "notes": L("Semua pendaftaran lewat aplikasi MyTHI. Halaman tidak mencantumkan tanggal jadwal.", "All registration is through the MyTHI app. The page gives no dated schedule."),
    "source": S1, "checked": CHK})

# 2 ---------------------------------------------------------------
S2 = {"title": "SPMB Al-Azhar BSD – Persyaratan SD, Prosedur, Jadwal 2027-2028 (portal resmi)", "url": "https://spmb.alazhar-bsd.sch.id/beranda/persyaratan_sd"}
upsert("sd-islam-al-azhar-bsd", name="SD Islam Al Azhar BSD", city="Tangerang Selatan", level="SD", year="2027/2028",
       source=S2, checked=CHK, registrationFee=400000,
       notes=L("Hanya uang pendaftaran yang tercantum di portal. Uang masuk, uang kegiatan siswa dan SPP Juli 2027 disebut pada daftar ulang tetapi tanpa nominal.",
               "Only the registration fee is printed on the portal. Entry fee, student activity fee and July 2027 tuition are mentioned at re-registration but without amounts."),
       website="https://www.alazhar-bsd.sch.id/")
add_admission("sd-islam-al-azhar-bsd", {
    "level": "SD", "academicYear": "2027/2028",
    "period": L("Pendaftaran 26 Sep – 23 Okt 2026; tes 24 Okt; pengumuman 26 Okt; daftar ulang 26–31 Okt 2026",
                "Registration 26 Sep – 23 Oct 2026; test 24 Oct; announcement 26 Oct; re-registration 26–31 Oct 2026"),
    "steps": [L("Lihat informasi di spmb.alazhar-bsd.sch.id dan buat akun SPMB", "Read the information at spmb.alazhar-bsd.sch.id and create an SPMB account"),
              L("Bayar uang pendaftaran lewat teller bank Muamalat atau transfer; akun aktif otomatis", "Pay the registration fee at a Bank Muamalat teller or by transfer; the account activates automatically"),
              L("Isi formulir dan unggah dokumen", "Fill in the form and upload documents"),
              L("Panitia memverifikasi berkas", "The committee verifies the documents"),
              L("Ikuti tes seleksi sesuai jadwal", "Take the selection test as scheduled"),
              L("Lihat hasil tes di menu Hasil Tes", "See the result in the Test Results menu"),
              L("Daftar ulang: surat pernyataan pembayaran dan unggah bukti transfer (uang masuk, uang kegiatan, SPP Juli 2027, paling lambat 7 hari kerja setelah pengumuman)",
                "Re-registration: payment statement and proof of transfer (entry fee, activity fee, July 2027 tuition, within 7 working days of the announcement)")],
    "documents": [L("Akta Kelahiran", "Birth certificate"), L("Kartu Keluarga", "Family card (Kartu Keluarga)"), L("Pas foto", "Photo")],
    "test": L("Tes seleksi/penelusuran 24 Oktober 2026", "Selection test 24 October 2026"),
    "notes": L("Syarat: lulusan atau masih di TK B; usia minimal 5,10 tahun pada Juli 2027; mengikuti kegiatan penyesuaian lingkungan. Uang pendaftaran Rp400.000. Jadwal ini berlaku bersama untuk SD, SMP dan SMA.",
               "Requirements: kindergarten B graduate or current student; minimum age 5.10 years in July 2027; attend the orientation activity. Registration fee Rp400,000. The same schedule row covers SD, SMP and SMA."),
    "source": S2, "checked": CHK})

# 3 ---------------------------------------------------------------
S3 = {"title": "Financial regulations 2025 - 2026 (Lycée Français de Bali, dokumen resmi)", "url": "https://lfbali.com/Financial-regulations-2025-26.pdf"}
slug = "lycee-francais-de-bali"
ensure_school(slug, name="Lycée Français de Bali", city="Badung", levels=["TK", "SD", "SMP", "SMA"],
              district="Kerobokan", address="Jalan Umalas Kauh No. 76, Kerobokan, Bali 80361",
              website="https://lfbali.com/", curriculum=["Internasional"], religion="Umum")
for lvl, lo, hi in (("SD", 15700000, 15700000), ("SMP", 12500000, 12500000), ("SMA", 8400000, 8400000)):
    upsert(slug, name="Lycée Français de Bali", city="Badung", level=lvl, year="2025/2026", source=S3, checked=CHK,
           entryFee={"min": lo, "max": hi},
           notes=L("Biaya pendaftaran pertama (first registration fee, sekali bayar) menurut tingkat kelas: MS–CM2 Rp15,7 juta; 6e–3e Rp12,5 juta; 2e–Terminale Rp8,4 juta; tidak berlaku untuk TPS/PS. Uang sekolah tahunan ada di dokumen tetapi tidak dimasukkan karena pemetaan kelasnya tidak terbaca jelas. Dokumen berlaku TA 2025-2026.",
                   "One-off first registration fee by grade: MS–CM2 Rp15.7m; 6e–3e Rp12.5m; 2e–Terminale Rp8.4m; not applicable to TPS/PS. Annual tuition tables exist in the document but are not entered because the grade mapping could not be read reliably. Document covers 2025-2026."))

# ---------------------------------------------------------------
# Part 2 (same run). Further official pages read 2026-12-16:
# 4. SMP Regina Pacis Surakarta - https://smp-reginapacis-slo.sch.id/ppdb-2/ ("Tahun Pelajaran 2027/2028"; no publish date).
#    The page also lists boarding (Asrama Putri Ursulin) figures separately; only noted, not mixed in.
# 5. SMA Muhammadiyah 1 Berkemajuan Pekanbaru - https://smamsapku.sch.id/ppdb-i-biaya (no year printed; waves run
#    Nov 2026-Aug 2027, so 2027/2028 is assumed). The page does not label the wave amounts; read as entry fee.
# 6. SD Dharma Karya UT, Pamulang - https://sddkut.sch.id/spmb/ ("SPMB 2027/2028"; no publish date).
# 7. Alexandria Islamic School Bekasi - https://alexandriaschool.sch.id/ppdb ("PPDB 2027/2028"; no publish date; promo ended 31 Jul 2026).
# 8. SMA Kartini Batam - announcement dated 18/11/2026, https://smakartinibatam.sch.id/read/1037/pengumuman-pembukaan-spmb-sma-kartini-batam-tahun-pelajaran-20272028
#    (year printed 2027/2028; address not printed - Batam from school name and 0778 phone code).
# 9. Sekolah Putra Batam (SD, SMP) - https://www.putrabatam.sch.id/info_sd and /info_smp ("tahun ajaran 2027/2028", wave 5; no publish date).
# ---------------------------------------------------------------
ID, EN = 0, 1

# 4
S = {"title": "SPMB 2027/2028 – SMP Regina Pacis Surakarta (situs resmi)", "url": "https://smp-reginapacis-slo.sch.id/ppdb-2/"}
upsert("smp-regina-pacis-surakarta", name="SMP Regina Pacis Surakarta", city="Surakarta (Solo)", level="SMP", year="2027/2028",
       source=S, checked=CHK, district="Laweyan", address="Jl. Adi Sucipto No. 45, Kerten, Laweyan, Surakarta 57143",
       religion="Katolik", website="https://smp-reginapacis-slo.sch.id/",
       registrationFee=110000, entryFee={"min": 7500000}, tuition={"amount": 650000, "period": "month"},
       otherFees=[fee("Uang kegiatan 1 tahun", "Activity fee for 1 year", 2300000), fee("Seragam (jadi)", "Uniforms (ready-made)", 1350000)],
       notes=L("Uang pangkal = 'Dana Pendidikan' Gelombang 1 (hanya gelombang 1 yang tercantum). SPP dibayar mulai Juli/Agustus 2027. Ada beasiswa prestasi (mis. juara 1 nilai tertinggi: potongan 50% dana pendidikan). Asrama putri Ursulin dengan biaya terpisah (uang pangkal asrama Rp4.000.000, Rp1.500.000/bulan) tidak dihitung di sini.",
               "Entry fee = 'Dana Pendidikan' wave 1 (only wave 1 is listed). Tuition is payable from July/August 2027. Achievement scholarships exist (e.g. top score: 50% off the education fund). The Ursulin girls' dormitory has separate fees (dorm entry Rp4,000,000, Rp1,500,000/month) not included here."))
add_admission("smp-regina-pacis-surakarta", {"level": "SMP", "academicYear": "2027/2028",
    "period": L("Gelombang 1: pendaftaran 1 Okt–6 Nov 2026; tes 28 Nov; pengumuman 16 Des; pembayaran 4–8 Jan 2027; ukur seragam 11–15 Jan 2027",
                "Wave 1: registration 1 Oct–6 Nov 2026; test 28 Nov; announcement 16 Dec; payment 4–8 Jan 2027; uniform fitting 11–15 Jan 2027"),
    "steps": [L("Daftar dan kumpulkan berkas (1 Okt–6 Nov 2026)", "Register and submit documents (1 Oct–6 Nov 2026)"),
              L("Ikuti tes tertulis dan wawancara (28 Nov 2026)", "Take the written test and interview (28 Nov 2026)"),
              L("Pengumuman (16 Des 2026)", "Announcement (16 Dec 2026)"),
              L("Pembayaran (4–8 Jan 2027) dan pengukuran seragam", "Payment (4–8 Jan 2027) and uniform fitting")],
    "documents": [L("Lembar NISN", "NISN sheet"), L("Fotokopi halaman identitas rapor (dilegalisir)", "Copy of report-card identity page (legalised)"),
                  L("Fotokopi rapor kelas 4 dan 5 (dilegalisir)", "Copy of grade 4 and 5 report cards (legalised)"),
                  L("Fotokopi akta kelahiran, Kartu Keluarga, KTP orang tua", "Copies of birth certificate, family card, parent ID"),
                  L("Fotokopi surat baptis (bagi yang beragama Katolik)", "Copy of baptism certificate (for Catholic applicants)"),
                  L("Sertifikat lomba/prestasi SD (bila ada)", "Primary-school competition/achievement certificates (if any)")],
    "test": L("Tes tertulis dan wawancara", "Written test and interview"), "source": S, "checked": CHK})

# 5
S = {"title": "SPMB SMAMSA Berkemajuan – Biaya (situs resmi)", "url": "https://smamsapku.sch.id/ppdb-i-biaya"}
upsert("sma-muhammadiyah-1-berkemajuan-pekanbaru", name="SMA Muhammadiyah 1 Berkemajuan Pekanbaru", city="Kota Pekanbaru", level="SMA",
       year="2027/2028", yearAssumed=True, source=S, checked=CHK, district="Sukajadi",
       address="Jl. KH. Ahmad Dahlan No. 90, Kp. Melayu, Sukajadi, Pekanbaru", religion="Islam", website="https://smamsapku.sch.id/",
       entryFee={"min": 4000000, "max": 6500000}, tuition={"amount": 750000, "period": "month"},
       otherFees=[fee("Pakaian seragam", "Uniforms", 2500000), fee("Asrama putri (sesuai halaman)", "Girls' dormitory (as listed)", 900000)],
       notes=L("Tahun tidak tertulis; gelombang berjalan Nov 2026–Agu 2027 sehingga dibaca 2027/2028 (asumsi). Halaman tidak memberi label pada angka gelombang; dibaca sebagai uang masuk: Gel. I (Nov–Des 2026) Rp4.000.000, II (Jan–Mar 2027) Rp5.000.000, III (Apr–Jun 2027) Rp6.000.000, IV umum (Jul–Agu 2027) Rp6.500.000. Biaya asrama putri tidak dijelaskan periodenya.",
               "Year not printed; waves run Nov 2026–Aug 2027, so read as 2027/2028 (assumed). The page does not label the wave amounts; read as entry fee: wave I (Nov–Dec 2026) Rp4,000,000, II (Jan–Mar 2027) Rp5,000,000, III (Apr–Jun 2027) Rp6,000,000, IV general (Jul–Aug 2027) Rp6,500,000. The dormitory fee period is not stated."))

# 6
S = {"title": "SPMB 2027/2028 – SD Dharma Karya UT (situs resmi)", "url": "https://sddkut.sch.id/spmb/"}
upsert("sd-dharma-karya-ut-pamulang", name="SD Dharma Karya UT", city="Tangerang Selatan", level="SD", year="2027/2028",
       source=S, checked=CHK, district="Pamulang", address="Jl. Talas II No. 30, Pondok Cabe Ilir, Pamulang", website="https://sddkut.sch.id/",
       registrationFee=300000, entryFee={"min": 13400000}, tuition={"amount": 900000, "period": "month"},
       otherFees=[fee("Seragam", "Uniforms", 1675000), fee("Buku paket kelas 1", "Grade 1 textbooks", 1500000),
                  fee("Uang kegiatan kelas 1", "Grade 1 activity fee", 2475000), fee("Uang komite kelas 1", "Grade 1 committee fee", 150000),
                  fee("Perlengkapan KBM", "Learning supplies", 300000), fee("Tes IQ", "IQ test", 250000)],
       notes=L("'Perkiraan biaya daftar ulang' Rp20.650.000 (jumlah di situs, termasuk SPP Juli 2027). Biaya registrasi SPMB Rp300.000. Konfirmasi perubahan lewat WhatsApp admin.",
               "'Estimated re-registration cost' Rp20,650,000 (total on the site, incl. July 2027 tuition). SPMB registration fee Rp300,000. Confirm changes via the admin's WhatsApp."))
add_admission("sd-dharma-karya-ut-pamulang", {"level": "SD", "academicYear": "2027/2028",
    "period": L("Pendaftaran 17 Sep–17 Des 2026; observasi 19 Des; pengumuman 4 Jan 2027; daftar ulang 4 Jan–6 Mar; mulai tahun ajaran 12 Jul 2027",
                "Registration 17 Sep–17 Dec 2026; observation 19 Dec; announcement 4 Jan 2027; re-registration 4 Jan–6 Mar; school year starts 12 Jul 2027"),
    "steps": [L("Bayar biaya registrasi Rp300.000 ke rekening resmi dan simpan bukti transfer", "Pay the Rp300,000 registration fee to the official account and keep the proof"),
              L("Isi formulir online dan unggah bukti bayar", "Fill in the online form and upload the proof of payment"),
              L("Observasi kesiapan belajar (19 Des 2026)", "Learning-readiness observation (19 Dec 2026)"),
              L("Pengumuman hasil (4 Jan 2027) dan daftar ulang (4 Jan–6 Mar)", "Result announcement (4 Jan 2027) and re-registration (4 Jan–6 Mar)"),
              L("Pengukuran seragam 8–29 Mei; sosialisasi program 3 Jul; pembagian buku 3–10 Jul 2027", "Uniform fitting 8–29 May; programme briefing 3 Jul; book distribution 3–10 Jul 2027")],
    "documents": [L("Data calon siswa dan pas foto", "Applicant data and photo"), L("Bukti pembayaran registrasi", "Proof of registration payment")],
    "test": L("Observasi kesiapan belajar", "Learning-readiness observation"), "source": S, "checked": CHK})

# 7
S = {"title": "PPDB 2027/2028 – Alexandria Islamic School (situs resmi)", "url": "https://alexandriaschool.sch.id/ppdb"}
note7 = L("Uang gedung normal Rp40.000.000; promo gelombang I Rp20.000.000 'berlaku sampai 31 Juli 2026 atau sesuai kuota' (sudah lewat; tidak jelas apakah masih berlaku). Biaya pendaftaran termasuk psikotes Rp550.000 di halaman PPDB (FAQ beranda menyebut Rp500.000). SD Fullday SPP Rp3.000.000/bulan, SMP/SMA Boarding Rp7.000.000/bulan. Situs menyebut rincian terbaru lewat WhatsApp.",
          "Normal building fee Rp40,000,000; wave I promo Rp20,000,000 'valid until 31 July 2026 or while quota lasts' (already past; unclear if still applied). Registration incl. psychological test Rp550,000 on the PPDB page (home FAQ says Rp500,000). SD Fullday tuition Rp3,000,000/month, SMP/SMA Boarding Rp7,000,000/month. The site says to ask for the latest breakdown via WhatsApp.")
for lvl, spp in (("SD", 3000000), ("SMP", 7000000), ("SMA", 7000000)):
    upsert("alexandria-islamic-school-bekasi", name="Alexandria Islamic School Bekasi", city="Kota Bekasi", level=lvl, year="2027/2028",
           source=S, checked=CHK, district="Bekasi Timur", address="Jl. Pengasinan Raya No. 50, Rawa Lumbu, Bekasi Timur",
           website="https://alexandriaschool.sch.id/", religion="Islam", curriculum=["Nasional", "Cambridge"],
           registrationFee=550000, entryFee={"min": 20000000, "max": 40000000}, tuition={"amount": spp, "period": "month"}, notes=note7)

# 8
S = {"title": "Pengumuman Pembukaan SPMB SMA Kartini Batam TP 2027/2028 (situs resmi)", "url": "https://smakartinibatam.sch.id/read/1037/pengumuman-pembukaan-spmb-sma-kartini-batam-tahun-pelajaran-20272028",
     "published": "2026-11-18"}
upsert("sma-kartini-batam", name="SMA Kartini Batam", city="Kota Batam", level="SMA", year="2027/2028", source=S, checked=CHK,
       website="https://smakartinibatam.sch.id/", phone="0778-453731",
       registrationFee=200000, entryFee={"min": 6500000, "max": 7500000},
       otherFees=[fee("Seragam", "Uniforms", 1375000), fee("Iuran pendidikan (buku, SPP, komite, OSIS)", "Education dues (books, tuition, committee, student council)", 970000),
                  fee("Buku", "Books", 1155000)],
       notes=L("Uang pangkal = Sumbangan Uang Pendidikan (SUPP): gelombang 1 (Nov 2026–Feb 2027) Rp6.500.000, gelombang 2 (Mar–Mei 2027) Rp7.000.000, gelombang 3 (Jun–Jul 2027) Rp7.500.000. Total perkiraan per gelombang Rp10.200.000 / 10.700.000 / 11.200.000. Iuran pendidikan Rp970.000 mencakup buku, SPP, komite dan OSIS (periode tidak dinyatakan). Belum termasuk buku Cambridge/Mandarin. Alamat tidak dicantumkan di halaman; Batam dari nama dan kode telepon 0778.",
               "Entry fee = Sumbangan Uang Pendidikan (SUPP): wave 1 (Nov 2026–Feb 2027) Rp6,500,000, wave 2 (Mar–May 2027) Rp7,000,000, wave 3 (Jun–Jul 2027) Rp7,500,000. Estimated totals per wave Rp10,200,000 / 10,700,000 / 11,200,000. Education dues Rp970,000 cover books, tuition, committee and student council (period not stated). Excludes Cambridge/Mandarin books. The page prints no address; Batam is taken from the school name and the 0778 phone code."))

# 9
for lvl, path, reg, ang, buku, bop in (("SD", "info_sd", 1950000, 1800000, 1800000, 650000), ("SMP", "info_smp", 2050000, 2100000, 2100000, 660000)):
    S = {"title": f"Penerimaan Siswa {lvl} Putra Batam 2027/2028 (situs resmi)", "url": f"https://www.putrabatam.sch.id/{path}"}
    upsert("sekolah-putra-batam", name="Sekolah Putra Batam", city="Kota Batam", level=lvl, year="2027/2028", source=S, checked=CHK,
           address="Jl. R. Soeprapto, Muka Kuning Indah, Batu Aji", website="https://www.putrabatam.sch.id/",
           registrationFee=250000, tuition={"amount": bop, "period": "month"},
           otherFees=[fee("Biaya registrasi (cicilan 1)", "Registration fee (instalment 1)", reg),
                      fee("Administrasi dan pemeliharaan per tahun (cicilan 2)", "Administration and maintenance per year (instalment 2)", 1500000),
                      fee("Uang buku per tahun (cicilan 3)", "Books per year (instalment 3)", buku),
                      fee("Uang seragam (cicilan 4)", "Uniforms (instalment 4)", 1300000)],
           notes=L("Angka untuk gelombang ke-5 (pendaftaran 1–31 Des 2026, daftar ulang hingga 31 Jan 2027). Tuition = Biaya Operasional Pendidikan (BOP) per bulan. Pembayaran wajib lewat BPR/VA BCA/VA BNI, tidak menerima tunai. Gelombang sebelumnya memiliki jadwal cicilan lebih awal.",
                   "Figures are for wave 5 (registration 1–31 Dec 2026, re-registration until 31 Jan 2027). Tuition = monthly Biaya Operasional Pendidikan (BOP). Payment only via BPR/BCA VA/BNI VA, no cash. Earlier waves have earlier instalment dates."))
