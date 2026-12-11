"""Sekolah Terpadu Putra 1, Jakarta Timur (2026-12-11), official school news posts only.

Sources (read 2026-12-11):
- "SPMB 2027-2028", https://terpaduputra1.sch.id/index.php/news/110-spmb-2027-2028 (registration opened 19 Oct 2026):
  requirements, selection schedule, entry cost table (Uang Masuk + SPP Juli 2027 = total), instalment scheme, discounts.
- "SPMB 2026-2027", https://terpaduputra1.sch.id/index.php/news/105-spmb-2026-2027 (published 26 Oct 2025): same format for the
  previous year, kept as history.
Address/phone: contact page of the school site. Prices: Uang Masuk (entry), SPP per month, selection fee as registration.
Mapping: "Uang Masuk" -> entryFee (the post says it already includes uniform and exercise books, plus textbooks for SD-SMA, so no
separate uniform line); "SPP Bulan Juli" is the first month of the monthly tuition. The post says SPP stays fixed until graduation and
there is no re-registration fee.
"""
from seedlib import *

SLUG = "sekolah-terpadu-putra-1-jakarta"
NAME = "Sekolah Terpadu Putra 1 Jakarta"
CITY = "Jakarta Timur"
CHK = "2026-12-11"
S28 = {"title": "SPMB 2027-2028 – Sekolah Terpadu Putra 1 (berita resmi sekolah)", "url": "https://terpaduputra1.sch.id/index.php/news/110-spmb-2027-2028", "published": "2026-10-19"}
S27 = {"title": "SPMB 2026-2027 – Sekolah Terpadu Putra 1 (berita resmi sekolah)", "url": "https://terpaduputra1.sch.id/index.php/news/105-spmb-2026-2027", "published": "2025-10-26"}

BASE = dict(name=NAME, city=CITY, district="Duren Sawit",
            address="Jl. Inspeksi Saluran Kalimalang No. 98, Curug, Pondok Kelapa, Duren Sawit, Jakarta Timur",
            phone="(021) 859-13057", website="https://terpaduputra1.sch.id/")

INCL_KBTK = ("Uang Masuk sudah termasuk seragam dan buku tulis.", "The entry fee already includes uniforms and exercise books.")
INCL_SD = ("Uang Masuk sudah termasuk seragam, buku tulis, dan buku paket (halaman yang sama juga menyebut murid SD, SMP, SMA dikenai biaya buku paket).",
           "The entry fee already includes uniforms, exercise books and textbooks (the same page also says SD, SMP and SMA pupils are charged for textbooks).")

# (level, uang masuk 27/28, spp 27/28, uang masuk 26/27, spp 26/27)
LEVELS = [("KB", 6000000, 1500000, 13000000, 2000000), ("TK", 12000000, 2000000, 12000000, 2000000),
          ("SD", 26150000, 2500000, 26000000, 2400000), ("SMP", 26500000, 2400000, 26500000, 2300000),
          ("SMA", 29500000, 2500000, 29500000, 2500000)]

for lvl, em28, spp28, em27, spp27 in LEVELS:
    incl = INCL_KBTK if lvl in ("KB", "TK") else INCL_SD
    disc_id = "Diskon Rp500.000 tidak berlaku untuk KB; " if lvl == "KB" else ""
    disc28 = ("Diskon pelunasan paling lambat 30 April 2027: " + ("tidak ada untuk KB." if lvl == "KB" else ("Rp1.000.000." if lvl == "TK" else "Rp2.000.000."))
              + " Uang Masuk dapat diangsur 3 kali (40%, 30%, 30% + SPP Juli 2027). SPP tetap sampai lulus; tidak ada biaya daftar ulang.")
    disc28_en = ("Discount for settling by 30 April 2027: " + ("none for KB." if lvl == "KB" else ("Rp1,000,000." if lvl == "TK" else "Rp2,000,000."))
                 + " The entry fee can be paid in 3 instalments (40%, 30%, 30% + July 2027 tuition). Tuition stays fixed until graduation; no re-registration fee.")
    upsert(SLUG, level=lvl, year="2027/2028", source=S28, checked=CHK, **BASE,
           registrationFee=200000, entryFee={"min": em28}, tuition={"amount": spp28, "period": "month"},
           notes=L(incl[0] + " Biaya seleksi Rp200.000. " + disc28, incl[1] + " Selection fee Rp200,000. " + disc28_en))
    upsert(SLUG, level=lvl, year="2026/2027", source=S27, checked=CHK, **BASE,
           registrationFee=100000, entryFee={"min": em27}, tuition={"amount": spp27, "period": "month"},
           notes=L("Tahun ajaran sebelumnya (data lama). " + incl[0] + " Biaya seleksi Rp100.000.",
                   "Previous academic year (older data). " + incl[1] + " Selection fee Rp100,000."))

# admission (2027/2028)
STEPS = [L("Isi formulir pendaftaran daring di daftar.terpaduputra1.sch.id (gratis) dan unggah pas foto; buka 24 jam sejak 19 Oktober 2026.", "Fill in the online form at daftar.terpaduputra1.sch.id (free) and upload a photo; open 24 hours a day from 19 October 2026."),
         L("Bayar biaya seleksi Rp200.000 (transfer; sekolah tidak menerima tunai).", "Pay the Rp200,000 selection fee (bank transfer; the school accepts no cash)."),
         L("Setelah dikonfirmasi petugas, ikuti seleksi sesuai jenjang.", "After the officer confirms, take the selection for your level."),
         L("Lihat hasil seleksi di akun pendaftar, lalu bayar Uang Masuk dan SPP Juli 2027 (boleh diangsur 3 kali).", "See the result in the applicant account, then pay the entry fee and July 2027 tuition (3 instalments allowed).")]
SCHED = L("Tes seleksi setiap Sabtu: 21 Nov 2026, 23 Jan, 20 Feb, 3 Apr dan 8 Mei 2027 (pengumuman hari Selasa berikutnya); setelahnya berdasarkan perjanjian.",
          "Selection on Saturdays: 21 Nov 2026, 23 Jan, 20 Feb, 3 Apr and 8 May 2027 (results the following Tuesday); afterwards by appointment.")
AGE = {"KB": ("KB: usia 3 tahun.", "KB: age 3."), "TK": ("TK A usia 4 tahun, TK B usia 5 tahun.", "TK A age 4, TK B age 5."),
       "SD": ("SD: usia 6 tahun.", "SD: age 6."), "SMP": ("SMP: maksimal 14 tahun, tamat SD/MI.", "SMP: at most 14 years old, primary school graduate."),
       "SMA": ("SMA: maksimal 21 tahun, tamat SMP atau sederajat.", "SMA: at most 21 years old, junior-high graduate.")}
TEST = {"KB": L("Observasi dan tes verbal.", "Observation and a verbal test."), "TK": L("Observasi dan tes verbal.", "Observation and a verbal test."),
        "SD": L("Observasi dan tes verbal.", "Observation and a verbal test."), "SMP": L("Tes seleksi masuk.", "Entrance selection test."), "SMA": L("Wawancara.", "Interview.")}
DOCS = {"SMP": [L("Pas foto", "Photo"), L("Scan rapor kelas VI semester 1 (bila sudah ada)", "Scan of the grade VI semester 1 report card (if available)")],
        "SMA": [L("Pas foto", "Photo"), L("Scan rapor kelas VII semester 1 sampai kelas IX semester 1 (bila sudah ada)", "Scans of the grade VII semester 1 to grade IX semester 1 report cards (if available)")]}
for lvl in ("KB", "TK", "SD", "SMP", "SMA"):
    add_admission(SLUG, {"level": lvl, "academicYear": "2027/2028", "period": SCHED, "steps": STEPS,
                         "documents": DOCS.get(lvl, [L("Pas foto", "Photo")]), "test": TEST[lvl],
                         "notes": L(AGE[lvl][0], AGE[lvl][1]), "source": S28, "checked": CHK})
