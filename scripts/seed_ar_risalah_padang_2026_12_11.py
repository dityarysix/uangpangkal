"""Perguruan Islam Ar Risalah, Padang (2026-12-11), official brochures only.

Source: the school's PMB portal "PMB 2027/2028 Perguruan Islam Ar Risalah", brochure page https://pmb.arrisalah.sch.id/brosur
(read 2026-12-11 in the owner's browser; the three brochures are PDFs hosted on the school's Google Drive and were read page by
page): SMP (6 p., fee table on p.4), MA (6 p., fee table on p.6) and RA (4 p., fee table + requirements on p.2). The year 2027/2028
is printed on the portal and on the RA/SMP/MA covers. The SD-Qu brochure did not load as a file and is not used.
Mapping (data rule 5): RA -> TK, MA -> SMA (the note says MA). "Sumbangan pembangunan" -> entryFee; "Cash waqaf (berjangka/abadi)"
is a one-off contribution listed as an other fee. The brochure totals were checked against the line items:
SMP putra 17.920.000 / putri 18.120.000; MA putra 17.970.000 / putri 18.170.000; RA putra 2.850.000 / putri 2.950.000.
Boys' (putra) uniform values are the main entry; girls' differences are in the notes.
The SMP/MA brochures show no street address; the RA brochure gives Jl. Ahmad Khatib, Balai Gadang, Koto Tangah, Kota Padang.
"""
from seedlib import *

SLUG = "perguruan-islam-ar-risalah-padang"
CHK = "2026-12-11"
YEAR = "2027/2028"
PORTAL = "https://pmb.arrisalah.sch.id/brosur"


def src(unit):
    return {"title": f"Brosur PMB 2027/2028 Perguruan Islam Ar Risalah – {unit} (portal resmi PMB)", "url": PORTAL}


COMMON_OTHER_SMP_MA = [fee("Pemeliharaan sarana dan prasarana", "Facilities maintenance", 2100000),
                       fee("Kasur, bantal, dan 2 helai sprei", "Mattress, pillow and 2 bed sheets", 1000000),
                       fee("Kegiatan siswa", "Student activities", 1700000),
                       fee("Takaful siswa (1 tahun)", "Student takaful insurance (1 year)", 370000),
                       fee("Pembukaan rekening tabungan siswa", "Student savings account opening", 100000),
                       fee("Kunjungan edukatif", "Educational visit", 200000),
                       fee("Cash waqaf (berjangka/abadi)", "Cash waqf (term/perpetual)", 2000000)]

# --- SMP (boarding school: asrama, tahfidz)
upsert(SLUG, name="Perguruan Islam Ar Risalah Padang", city="Kota Padang", level="SMP", year=YEAR, source=src("SMP"), checked=CHK,
       religion="Islam", website="https://pmb.arrisalah.sch.id/",
       registrationFee=300000, entryFee={"min": 11000000}, tuition={"amount": 2100000, "period": "month"},
       otherFees=[fee("Seragam 5 stel (putra)", "5 uniform sets (boys)", 1450000)] + COMMON_OTHER_SMP_MA,
       notes=L("Pesantren (asrama). Jumlah biaya pendidikan di brosur: putra Rp17.920.000, putri Rp18.120.000 (seragam putri Rp1.650.000); dengan cash waqaf Rp2.000.000, total Rp19.920.000 (putra) dan Rp20.120.000 (putri). SPP Rp2.100.000 per bulan. Jalur prestasi kategori A (OSN/KSN/KSM nasional, hafalan 20 juz, MHQ nasional): lulus tanpa tes, bebas biaya pendaftaran dan pembangunan (kuota terbatas). Kategori B (tingkat provinsi, hafalan 10 juz): diskon biaya pembangunan Rp5.500.000 (kuota terbatas).",
               "Boarding school (asrama). Brochure education cost total: boys Rp17,920,000, girls Rp18,120,000 (girls' uniforms Rp1,650,000); with the Rp2,000,000 cash waqf, the total is Rp19,920,000 (boys) and Rp20,120,000 (girls). Tuition Rp2,100,000 per month. Achievement track A (national OSN/KSN/KSM, 20 juz memorisation, national MHQ): admitted without a test, registration and building fees waived (limited quota). Track B (provincial level, 10 juz): Rp5,500,000 discount on the building fee (limited quota)."))

# --- MA (-> SMA)
upsert(SLUG, name="Perguruan Islam Ar Risalah Padang", city="Kota Padang", level="SMA", year=YEAR, source=src("MA"), checked=CHK,
       registrationFee=300000, entryFee={"min": 11000000}, tuition={"amount": 2100000, "period": "month"},
       otherFees=[fee("Seragam 5 stel (putra)", "5 uniform sets (boys)", 1500000)] + COMMON_OTHER_SMP_MA,
       notes=L("Jenjang MA (Madrasah Aliyah, dicatat sebagai SMA). Jumlah biaya pendidikan di brosur: putra Rp17.970.000, putri Rp18.170.000 (seragam putri Rp1.700.000); dengan cash waqaf Rp2.000.000, total Rp19.970.000 (putra) dan Rp20.170.000 (putri). SPP Rp2.100.000 per bulan. Jalur prestasi: kategori A bebas biaya pendaftaran dan pembangunan (kuota terbatas); kategori B diskon pembangunan Rp5.500.000 (kuota terbatas).",
               "Madrasah Aliyah (MA) level, recorded as SMA. Brochure education cost total: boys Rp17,970,000, girls Rp18,170,000 (girls' uniforms Rp1,700,000); with the Rp2,000,000 cash waqf, the total is Rp19,970,000 (boys) and Rp20,170,000 (girls). Tuition Rp2,100,000 per month. Achievement tracks: A waives registration and building fees (limited quota); B gives a Rp5,500,000 building-fee discount (limited quota)."))

# --- RA (-> TK)
upsert(SLUG, name="Perguruan Islam Ar Risalah Padang", city="Kota Padang", level="TK", year=YEAR, source=src("RA"), checked=CHK,
       registrationFee=90000, entryFee={"min": 1250000}, tuition={"amount": 275000, "period": "month"},
       otherFees=[fee("Sarana", "Facilities", 750000), fee("Seragam 4 stel (putra)", "4 uniform sets (boys)", 650000),
                  fee("Kegiatan kesiswaan 1 tahun", "Student activities, 1 year", 200000),
                  fee("Konsumsi bulanan (wajib)", "Monthly meals (compulsory)", 185000)],
       notes=L("Jenjang RA (Raudhatul Athfal, dicatat sebagai TK), Jl. Ahmad Khatib, RT 1/RW 9, Balai Gadang, Koto Tangah, Kota Padang. Biaya daftar ulang: putra Rp2.850.000, putri Rp2.950.000 (seragam putri Rp750.000). Setiap bulan: SPP Rp275.000 ditambah konsumsi wajib Rp185.000 = Rp460.000. Biaya konsumsi dihitung per bulan.",
               "RA (Raudhatul Athfal, recorded as kindergarten), Jl. Ahmad Khatib, RT 1/RW 9, Balai Gadang, Koto Tangah, Kota Padang. Re-registration cost: boys Rp2,850,000, girls Rp2,950,000 (girls' uniforms Rp750,000). Monthly: tuition Rp275,000 plus compulsory meals Rp185,000 = Rp460,000. The meal fee is per month."))

# --- admission
for lvl, unit, rid, ren in [
    ("SMP", "SMP", "Upload rapor kelas 4 dan 5 (semester 1 dan 2).", "Upload the grade 4 and 5 report cards (semesters 1 and 2)."),
    ("SMA", "MA", "Upload rapor kelas VII dan VIII (semester 1 dan 2).", "Upload the grade VII and VIII report cards (semesters 1 and 2).")]:
    add_admission(SLUG, {"level": lvl, "academicYear": YEAR,
        "steps": [L("Isi formulir pendaftaran online di pmb.arrisalah.sch.id (jalur reguler).", "Fill in the online registration form at pmb.arrisalah.sch.id (regular track)."),
                  L("Upload pas foto siswa (putri berjilbab).", "Upload the pupil's passport photo (girls wearing a headscarf)."),
                  L("Bayar uang pendaftaran Rp300.000.", "Pay the registration fee of Rp300,000."),
                  L(rid, ren)],
        "documents": [L("Pas foto siswa (putri berjilbab)", "Pupil's photo (girls with headscarf)"), L("Rapor", "Report cards")],
        "notes": L("Jalur prestasi tersedia (kategori A dan B) dengan sertifikat OSN/MHQ/tahfizh; lihat catatan biaya.", "An achievement track (categories A and B) with OSN/MHQ/tahfiz certificates is available; see the fee notes."),
        "source": src(unit), "checked": CHK})

add_admission(SLUG, {"level": "TK", "academicYear": YEAR, "period": L("Pendaftaran dibuka mulai November.", "Registration opens in November."),
    "steps": [L("Isi formulir pendaftaran dan angket orang tua (QR/portal PMB).", "Fill in the registration form and parent questionnaire (QR code/PMB portal)."),
              L("Siapkan dan unggah dokumen, lalu bayar uang pendaftaran Rp90.000.", "Prepare and upload the documents, then pay the registration fee of Rp90,000.")],
    "documents": [L("Scan akta kelahiran dan KK", "Scans of birth certificate and family card"), L("Foto berwarna 3x4 (putri berjilbab)", "Colour 3x4 photo (girls with headscarf)")],
    "notes": L("Usia minimal 4 tahun. Program: tahfiz setengah juz, Iqro', pembiasaan ibadah dan akhlak.", "Minimum age 4. Programmes: half-juz tahfiz, Iqro', worship and character habits."),
    "source": src("RA"), "checked": CHK})
