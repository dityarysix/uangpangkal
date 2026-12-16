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
