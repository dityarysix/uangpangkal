"""Thin-page enrichment, Depok (2026-12-11), official source only.

SMP Budi Cendekia Islamic School Depok: PMB portal of Yayasan Pendidikan Budi Insan Cendekia,
"PMB Unit SMP ... Tahun Ajaran 2027/2028", https://pmb.ypbic.or.id/unit/SMP (read 2026-12-11). Used:
- the requirements list printed on the page (4 documents),
- the official flyer "Alur Pendaftaran" (8 steps) and the flyer "Informasi Biaya Formulir" (registration form fee by
  school of origin), both images hosted on the portal, and the brochure (accreditation A, Kurikulum Merdeka + Cambridge).
The academic year of the flyers is not printed on the images; they are published on the page headed "Tahun Ajaran
2027/2028", so the fee entry is 2027/2028 with yearAssumed. Bank account numbers on the flyers are deliberately not copied.
The school's own site bcischool.sch.id is left as it was; its pages showed injected casino spam when fetched.
Skipped: SDIT Cahaya Quran Depok (PPDB flyers on cahayaquran.sch.id return 404, form only), Tunas Global Depok,
Al-Haraki (403), Bandung schools (no reachable official sites).
"""
from seedlib import *

CHK = "2026-12-11"
SRC = {"title": "PMB Unit SMP – Budi Cendekia Islamic School, TA 2027/2028 (portal resmi YPBIC)", "url": "https://pmb.ypbic.or.id/unit/SMP"}

upsert("budi-cendekia-islamic-school-depok", name="Budi Cendekia Islamic School Depok", city="Depok",
       level="SMP", year="2027/2028", yearAssumed=True, source=SRC, checked=CHK,
       curriculum=["Nasional", "Cambridge"],
       registrationFee=850000,
       notes=L("Biaya formulir pendaftaran menurut asal sekolah: Rp850.000 untuk calon murid dari SD luar/umum, Rp500.000 dari SD GLABS, gratis dari SD Al Azhar 46. Angka Rp850.000 yang ditampilkan adalah tarif umum. Tahun ajaran dibaca dari halaman portal (TA 2027/2028); gambar flyer tidak mencantumkan tahun. Uang pangkal dan SPP tidak dipublikasikan di portal.",
               "Registration form fee by school of origin: Rp850,000 for applicants from outside/public primary schools, Rp500,000 from SD GLABS, free from SD Al Azhar 46. The Rp850,000 shown is the general rate. The year is read from the portal page (2027/2028); the flyer image does not print a year. Entry fee and tuition are not published on the portal."))

add_admission("budi-cendekia-islamic-school-depok", {"level": "SMP", "academicYear": "2027/2028",
    "steps": [L("Buka portal PMB (pmb.ypbic.or.id) dan pilih unit SMP Budi Cendekia Islamic School.", "Open the PMB portal (pmb.ypbic.or.id) and choose the SMP Budi Cendekia Islamic School unit."),
              L("Isi formulir online: data calon murid, data orang tua, dan alamat.", "Fill in the online form: applicant, parents and address details."),
              L("Bayar biaya formulir lewat transfer ke rekening Yayasan Pendidikan Budi Insan Cendekia (nomor rekening tertera di flyer resmi) dan konfirmasi lewat WhatsApp ke nomor PMB.", "Pay the form fee by transfer to the Yayasan Pendidikan Budi Insan Cendekia account (the account number is on the official flyer) and confirm via WhatsApp to the PMB number."),
              L("Lengkapi formulir di Students Site, unggah dokumen dan bukti transfer, lalu masuk ke grup WhatsApp PMB.", "Complete the form on the Students Site, upload the documents and proof of transfer, and join the PMB WhatsApp group."),
              L("Cek jadwal dan ikuti tes seleksi.", "Check the schedule and take the selection test."),
              L("Cek pengumuman hasil.", "Check the announcement of results."),
              L("Lanjutkan pembayaran lewat virtual account.", "Continue the payment through the virtual account.")],
    "documents": [L("Surat Pernyataan Komitmen Pendidikan", "Education commitment statement"), L("Akta kelahiran", "Birth certificate"),
                  L("Kartu keluarga", "Family card"), L("Rapor kelas 5 semester 2", "Grade 5 semester 2 report card")],
    "test": L("Tes seleksi; jadwal diumumkan lewat portal dan grup WhatsApp PMB.", "Selection test; the schedule is announced through the portal and the PMB WhatsApp group."),
    "notes": L("Brosur resmi: terakreditasi A (nilai 95, SK 555/BAN-SM/SK/2023), Kurikulum Merdeka dengan integrasi Kurikulum Cambridge untuk English, Math, dan Science, serta pola SKS dengan International Class (4 atau 6 semester).",
               "Official brochure: accredited A (score 95, SK 555/BAN-SM/SK/2023), Kurikulum Merdeka integrated with the Cambridge curriculum for English, Math and Science, and a credit-semester (SKS) model with an International Class (4 or 6 semesters)."),
    "source": SRC, "checked": CHK})
