"""Official admission info for schools that get search traffic (read 2026-12-10, all from the schools' own sites).

- SD Al Bayyinah Muhammadiyah (Jakarta Selatan): PPDB page https://albayyinahmuhammadiyah.sch.id/ppdb/ (site header
  "PPDB Tahun Pelajaran 2027 - 2028"): registration fee Rp350.000, requirements, two waves as printed. Year 2027/2028 as stated.
- Sekolah Citra Kasih Jakarta: https://www.citrakasih.sch.id/pendaftaran/ (PSB portal flow; portal lists PSB 2027/2028 and 2026/2027).
  Fees are not published; the admission flow is not tied to a stated year on the page, so 2027/2028 is used as the open
  portal year and flagged in the notes.
- School of Universe Parung: https://sou.sch.id/ppdb.php (TA 2026/2027, three waves; fee details only via the PPDB team).
- Universal School Kemayoran: https://universalschool.id/admissions (selection method and assessment; no academic year stated,
  so the current year 2026/2027 is used and flagged).
No official fee schedules were found for these schools; nothing was taken from aggregators.
"""
from seedlib import *

CHK = "2026-12-10"

# --- SD Al Bayyinah Muhammadiyah
BAY = {"title": "PPDB Tahun Pelajaran 2027-2028 – SD Al Bayyinah Muhammadiyah (situs resmi)", "url": "https://albayyinahmuhammadiyah.sch.id/ppdb/"}
upsert("sd-al-bayyinah-muhammadiyah-jakarta", name="SD Al Bayyinah Muhammadiyah", city="Jakarta Selatan", level="SD",
       year="2027/2028", source=BAY, checked=CHK, registrationFee=350000,
       notes=L("Hanya biaya pendaftaran yang tercantum di halaman PPDB resmi; uang pangkal dan SPP tidak dicantumkan (lihat entri tahun sebelumnya).",
               "Only the registration fee is shown on the official PPDB page; entry fee and tuition are not listed (see the earlier entry)."))
add_admission("sd-al-bayyinah-muhammadiyah-jakarta", {"level": "SD", "academicYear": "2027/2028",
    "period": L("Gelombang I: 2 Maret–31 Agustus 2026; Gelombang 2: 1 September 2026–31 Januari 2027 (sesuai tertulis di situs).",
                "Wave I: 2 March–31 August 2026; Wave 2: 1 September 2026–31 January 2027 (as printed on the site)."),
    "steps": [L("Isi pendaftaran melalui Google Form yang ditautkan di halaman PPDB.", "Register through the Google Form linked on the PPDB page."),
              L("Bayar biaya pendaftaran Rp350.000 melalui transfer bank (rekening tertera di halaman PPDB).", "Pay the Rp350,000 registration fee by bank transfer (account shown on the PPDB page)."),
              L("Serahkan berkas persyaratan ke sekolah.", "Submit the required documents to the school.")],
    "documents": [L("Usia minimal 6 tahun pada Juli 2027", "Minimum age 6 in July 2027"), L("Formulir pendaftaran", "Registration form"),
                  L("Pasfoto 3x4 (2 lembar)", "Passport photo 3x4 (2 copies)"), L("Fotokopi akta lahir (2 lembar)", "Copy of birth certificate (2 copies)"),
                  L("Fotokopi kartu keluarga (2 lembar)", "Copy of family card (2 copies)"), L("Fotokopi Kartu Identitas Anak/KIA (2 lembar)", "Copy of child ID card/KIA (2 copies)"),
                  L("Fotokopi sertifikat imunisasi (2 lembar)", "Copy of immunisation certificate (2 copies)"), L("Fotokopi ijazah TK (2 lembar)", "Copy of kindergarten diploma (2 copies)")],
    "notes": L("Telepon sekolah tertera di situs: 021-7271869.", "School phone shown on the site: 021-7271869."),
    "source": BAY, "checked": CHK})

# --- Sekolah Citra Kasih Jakarta (Kalideres)
CK = {"title": "Pendaftaran / alur PSB online – Sekolah Citra Kasih (situs resmi)", "url": "https://www.citrakasih.sch.id/pendaftaran/"}
add_admission("sekolah-citra-kasih-jakarta-kalideres", {"level": "SMP", "academicYear": "2027/2028",
    "steps": [L("Buka portal PSB dan pilih calon siswa Internal atau Eksternal.", "Open the PSB portal and choose Internal or External applicant."),
              L("Isi data pendaftaran; aplikasi mengirim email cara pembayaran melalui virtual account BCA.", "Fill in the registration data; the app emails payment instructions via a BCA virtual account."),
              L("Kirim bukti pembayaran ke Relation Officer (RO) unit melalui email/WhatsApp; RO memverifikasi pembayaran.", "Send the proof of payment to the unit's Relation Officer (RO) by email/WhatsApp; the RO verifies payment."),
              L("Tunggu jadwal dan hasil interview/observasi dari RO melalui email atau telepon.", "Wait for the interview/observation schedule and result from the RO by email or phone."),
              L("Jika diterima: email otomatis berisi username dan password untuk melengkapi data, lalu bayar DPP melalui virtual account (cek di aplikasi Enrollment SCK/SCB).", "If accepted: an automatic email gives a username and password to complete the data, then pay the DPP via virtual account (check in the Enrollment SCK/SCB app)."),
              L("Jika tidak lolos observasi/tes: satu kesempatan observasi ulang; bila gagal lagi, ditolak atau dapat mendaftar ulang dari awal.", "If the observation/test is failed: one more chance; if failed again, rejected or may re-apply from the start.")],
    "documents": [],
    "test": L("Interview dan observasi/tes.", "Interview and observation/test."),
    "notes": L("Alur berlaku untuk portal PSB sekolah (dropdown portal menampilkan PSB 2027/2028 dan 2026/2027); halaman tidak menyebut tahun ajaran dan besaran biaya.",
               "Flow of the school's PSB portal (the portal dropdown lists PSB 2027/2028 and 2026/2027); the page states neither an academic year nor amounts."),
    "source": CK, "checked": CHK})

# --- School of Universe Parung (TA 2026/2027)
SOU = {"title": "PPDB TA 2026/2027 – School of Universe (situs resmi)", "url": "https://sou.sch.id/ppdb.php"}
add_admission("school-of-universe-parung", {"level": "SD", "academicYear": "2026/2027",
    "period": L("Tiga gelombang: pertama sampai 31 Oktober 2025; gelombang kedua dan ketiga lihat situs (batas 31 Des 2025 dan 31 Mar 2026).", "Three waves: first until 31 October 2025; see the site for the second and third (deadlines 31 Dec 2025 and 31 Mar 2026)."),
    "steps": [L("Orang tua mengisi formulir daring sesuai jenjang, atau datang langsung ke sekolah.", "Parents fill in the online form for the level, or visit the school."),
              L("Kirim formulir lewat situs; nomor pendaftaran langsung terbit.", "Submit the form on the website; a registration number is issued immediately."),
              L("Bayar biaya pendaftaran ke rekening sekolah dan kirim bukti ke admin.", "Pay the registration fee to the school account and send the proof to the admin."),
              L("Ikuti observasi 'Sit In' selama 2 hari, lalu wawancara dengan kepala sekolah.", "Take the 2-day 'Sit In' observation, then an interview with the principal."),
              L("Tanda tangani surat kesepakatan dan bayar biaya sekolah tahun ajaran 2026/2027.", "Sign the agreement letter and pay the school fees for 2026/2027.")],
    "documents": [],
    "test": L("Observasi 'Sit In' 2 hari (bukan tes akademik) dan wawancara.", "2-day 'Sit In' observation (not an academic test) and interview."),
    "notes": L("Rincian biaya disampaikan tim PPDB atau lewat WhatsApp admin; tidak dipublikasikan di halaman. Halaman juga mencakup Playgroup, TK, dan SM.", "Fee details are given by the PPDB team or via the admin's WhatsApp; not published on the page. The page also covers Playgroup, TK and SM."),
    "source": SOU, "checked": CHK})

# --- Universal School Kemayoran
US = {"title": "Admissions – Universal School (situs resmi)", "url": "https://universalschool.id/admissions"}
add_admission("universal-school-kemayoran", {"level": "SMP", "academicYear": "2026/2027",
    "steps": [L("Daftar melalui halaman Apply Now di situs sekolah.", "Apply through the Apply Now page on the school website."),
              L("Kelas 1–9: asesmen diagnostik tertulis (Inggris dan Matematika) 60 menit, lalu wawancara lisan.", "Grades 1–9: a 60-minute written diagnostic assessment (English and Maths), then a verbal interview."),
              L("Kelas 9–12: asesmen masuk dan wawancara.", "Grades 9–12: entrance assessments and an interview.")],
    "documents": [],
    "test": L("Asesmen diagnostik tertulis 60 menit (bukan lulus/tidak lulus) dan wawancara.", "60-minute written diagnostic assessment (not pass/fail) and interview."),
    "notes": L("Halaman tidak menyebut tahun ajaran (dipakai tahun berjalan) maupun biaya. Prasekolah/KG: interaksi satu lawan satu, seleksi hanya wawancara.", "The page states neither an academic year (current year used) nor fees. Nursery/KG: one-on-one interaction, interview-only selection."),
    "source": US, "checked": CHK})
