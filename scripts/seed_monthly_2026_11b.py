"""Monthly update 2026-11-30 (school-own SPMB pages, checked 2026-11-30).

Sources (all the schools' own pages unless stated):
- SD Islam Abu Dzar, "Persyaratan SPMB SD Islam" https://spmb.abudzar.sch.id/index.php/persyaratan-sd-islam
  (publish date not shown; SPMB schedule 27 Aug-25 Oct 2026; page flagged "Expired"). Year 2027/2028 stated (SPP Juli 2027).
- Pondok Modern Darul Ishlah Palima, "Informasi SPMB 2027/2028 / Biaya SPMB" https://pmdi.sch.id/psb/
  (SK Yayasan No. 01.056/SK-THI/IX/2026, set 14 Sep 2026). Year 2027/2028 stated.
- SMPK Kolese Santo Yusup 2 Malang, "Pedoman SPMB TP 2027-2028" PDF
  http://www.kosayu.org/spmb/assets1/Buku%20Pedoman%20SMPK%202%20SPMB%202027-2028.pdf (no date shown). Year stated.
- SMA Katolik Budi Murni 2 Medan, "PPDB Online" https://www.smabudimurni2.sch.id/ppdb-online (no date; TP 2026/2027 stated).
- Surau Minang foundation SPMB portal https://spmb.surauminang.sch.id (opens 11 Nov 2026; TA 2027/2028 stated).
- Sekolah Islam Al-Falaah TK procedure PDF https://sekolahal-falaah.sch.id/wp-content/uploads/2026/07/TK-PROSEDUR-SPMB-2027-2028.pdf
  (uploaded July 2026; TA 2027-2028 stated).
"""
from seedlib import *

CHK = "2026-11-30"


def src(title, url):
    return {"title": title, "url": url}


# --- SD Islam Abu Dzar (Ciputat, Tangerang Selatan)
upsert("sd-islam-abu-dzar-ciputat", name="SD Islam Abu Dzar Ciputat", city="Tangerang Selatan", level="SD",
       year="2027/2028", district="Ciputat",
       address="Jl. Sumatera Gg. H. Bakri, Kampung Rawa Lele, Jombang, Ciputat, Tangerang Selatan",
       religion="Islam", curriculum=["Nasional"], website="https://spmb.abudzar.sch.id",
       entryFee={"min": 22000000, "max": 22500000},
       tuition={"amount": 1100000, "period": "month"},
       notes=L("Uang masuk SD Rp22.500.000 (Rp22.000.000 untuk alumni TK Islam Abu Dzar) sudah termasuk buku, seragam, kegiatan 1 tahun dan SPP Juli 2027. Biaya formulir tidak tercantum. Halaman SPMB bertanda 'Expired' (pendaftaran 27 Agu–25 Okt 2026).",
               "SD entry fee Rp22,500,000 (Rp22,000,000 for Abu Dzar kindergarten alumni) includes books, uniforms, one year of activities and July 2027 tuition. No registration fee listed. The SPMB page is marked 'Expired' (registration 27 Aug-25 Oct 2026)."),
       source=src("Persyaratan SPMB SD Islam Abu Dzar (situs resmi)", "https://spmb.abudzar.sch.id/index.php/persyaratan-sd-islam"),
       checked=CHK)

# --- Pondok Modern Darul Ishlah Palima (Kab. Serang): SMP + MA
PMDI = dict(name="Pondok Modern Darul Ishlah Palima", city="Kabupaten Serang", district="Pabuaran",
            address="Jl. Perbankan, Kp. Jalupang Wetan RT 05/02, Ds. Sindangheula, Kec. Pabuaran, Kab. Serang, Banten 42163",
            religion="Islam", curriculum=["Nasional"], website="https://pmdi.sch.id", phone="021 5570 0436")
PMDI_SRC = src("Informasi SPMB 2027/2028 – Biaya SPMB (situs resmi PMDI)", "https://pmdi.sch.id/psb/")
upsert("pondok-modern-darul-ishlah-palima", level="SMP", year="2027/2028", **PMDI,
       registrationFee=400000, entryFee={"min": 13115000, "max": 13115000},
       tuition={"amount": 1825000, "period": "month"},
       otherFees=[fee("Buku paket (per tahun)", "Textbooks (per year)", 1100000),
                  fee("Perlengkapan siswa (seragam, rapor, foto)", "Student kit (uniform, report, photos)", 1500000),
                  fee("Iuran OSIS (per bulan)", "Student council dues (per month)", 10000)],
       notes=L("Entry fee = Dana Pengembangan Pendidikan (DPP) sekali bayar. SPP Juli 2027 sudah termasuk laundry seragam. Total biaya pendidikan awal Rp17.550.000; beasiswa alumni THI −Rp3.000.000. SK Yayasan ditetapkan 14 Sep 2026.",
               "Entry fee = one-off education development fund (DPP). July 2027 tuition includes uniform laundry. Total initial cost Rp17,550,000; THI alumni scholarship −Rp3,000,000. Foundation decree dated 14 Sep 2026."),
       source=PMDI_SRC, checked=CHK)
upsert("pondok-modern-darul-ishlah-palima", level="SMA", year="2027/2028", **PMDI,
       registrationFee=400000, entryFee={"min": 3085000, "max": 13085000},
       tuition={"amount": 1800000, "period": "month"},
       otherFees=[fee("Buku paket (per tahun)", "Textbooks (per year)", 1200000),
                  fee("Perlengkapan siswa (seragam, rapor, foto)", "Student kit (uniform, report, photos)", 1655000),
                  fee("Iuran OSIS (per bulan)", "Student council dues (per month)", 10000)],
       notes=L("MA Darul Ishlah. DPP Rp3.085.000 untuk siswa internal (lulusan SMP PMDI) dan Rp13.085.000 untuk eksternal; biaya registrasi Rp400.000 untuk eksternal. Total masuk internal Rp7.750.000, eksternal Rp17.750.000.",
               "MA Darul Ishlah. DPP Rp3,085,000 for internal students (PMDI SMP graduates) and Rp13,085,000 for external students; registration Rp400,000 for external students. Total initial cost Rp7,750,000 internal, Rp17,750,000 external."),
       source=PMDI_SRC, checked=CHK)

# --- SMPK Kolese Santo Yusup 2 Malang
upsert("smpk-kolese-santo-yusup-2-malang", name="SMPK Kolese Santo Yusup 2 Malang (Kosayu 2)", city="Kota Malang",
       district="Blimbing", address="Jl. Simpang Borobudur No. 1, Malang 65142", level="SMP", year="2027/2028",
       religion="Katolik", curriculum=["Nasional"], phone="0341-491776", website="https://spmb.kosayu.org",
       registrationFee=300000, entryFee={"min": 8000000, "max": 10000000},
       otherFees=[fee("Uang kegiatan 1 tahun, buku paket, modul/LKS", "Activities (1 year), textbooks and modules", 2575000),
                  fee("Seragam sekolah (1 paket)", "School uniform (1 set)", 1650000),
                  fee("Uang pangkal asrama putra (sekali, khusus asrama)", "Boys' dormitory entry fee (one-off, boarders only)", 8000000),
                  fee("Uang bulanan asrama putra (per bulan, khusus asrama)", "Boys' dormitory monthly fee (boarders only)", 3500000)],
       notes=L("Uang pangkal Rp8.000.000 untuk lulusan SD satu Yayasan Kosayu, Rp10.000.000 untuk SD luar Kosayu; dibayar sekali. SPP per bulan 'sesuai penetapan sekolah' (nominal tidak dicantumkan di pedoman). Butir 2–7 dikembalikan 100% bila tidak lulus.",
               "Entry fee Rp8,000,000 for graduates of Kosayu foundation primary schools, Rp10,000,000 for outside schools; paid once. Monthly tuition is 'as set by the school' (amount not stated in the guide). Items 2-7 are refunded 100% if not accepted."),
       source=src("Pedoman SPMB SMPK Kolese Santo Yusup 2 TP 2027-2028 (PDF resmi)", "http://www.kosayu.org/spmb/assets1/Buku%20Pedoman%20SMPK%202%20SPMB%202027-2028.pdf"),
       checked=CHK)

# --- SMA Katolik Budi Murni 2 Medan
upsert("sma-katolik-budi-murni-2-medan", name="SMA Katolik Budi Murni 2 Medan", city="Kota Medan",
       address="Jl. Kapiten Purba I, Simalingkar, Medan 20141", level="SMA", year="2026/2027",
       religion="Katolik", curriculum=["Nasional"], phone="061-8367126",
       website="https://www.smabudimurni2.sch.id",
       registrationFee=300000, entryFee={"min": 1750000, "max": 2300000},
       tuition={"amount": 650000, "period": "month"},
       otherFees=[fee("Uang OSIS setahun", "Student council (per year)", 240000),
                  fee("Seragam olahraga, topi, dasi, atribut, baju kotak-kotak, batik", "Sports kit, cap, tie, badges, checked shirt, batik", 587000)],
       notes=L("Uang pangkal Rp1.750.000 (Katolik) / Rp2.300.000 (non-Katolik). Uang sekolah Juli 2026 Rp650.000. Total bayar awal Rp3.527.000 (Katolik) / Rp4.077.000 (non-Katolik). Seragam & atribut = jumlah enam item pada daftar sekolah (185.000+30.000+22.000+20.000+170.000+160.000). Tahun ajaran 2026/2027; info 2027/2028 belum terbit.",
               "Entry fee Rp1,750,000 (Catholic) / Rp2,300,000 (non-Catholic). July 2026 tuition Rp650,000. Total initial payment Rp3,527,000 (Catholic) / Rp4,077,000 (non-Catholic). Uniform & badges = sum of the six items on the school's list (185,000+30,000+22,000+20,000+170,000+160,000). Academic year 2026/2027; 2027/2028 info not yet published."),
       source=src("PPDB Online SMA Budi Murni 2 Medan TP 2026/2027 (situs resmi)", "https://www.smabudimurni2.sch.id/ppdb-online"),
       checked=CHK)

# --- SDIT Padang Islamic School (Surau Minang foundation)
upsert("sdit-padang-islamic-school-padang", name="SDIT Padang Islamic School Padang", city="Kota Padang",
       district="Kuranji",
       address="Komplek Yayasan Pendidikan Surau Minang, Kampung Lalang (belakang Kantor Pos Kuranji), Kel. Pasar Ambacang, Kec. Kuranji, Kota Padang",
       level="SD", year="2027/2028", religion="Islam", curriculum=["Nasional"], website="https://spmb.surauminang.sch.id",
       registrationFee=150000,
       notes=L("Hanya biaya pendaftaran yang dipublikasikan (Rp150.000); uang pangkal dan SPP belum dicantumkan. Lokasi mengikuti alamat kompleks yayasan pada portal SPMB. Pendaftaran dibuka 11 Nov 2026; gelombang 1 Nov 2026–Jan 2027.",
               "Only the registration fee is published (Rp150,000); entry fee and tuition are not listed. Location follows the foundation complex address on the SPMB portal. Registration opened 11 Nov 2026; wave 1 Nov 2026-Jan 2027."),
       source=src("SPMB Yayasan Pendidikan Surau Minang 2027/2028 (portal resmi)", "https://spmb.surauminang.sch.id"),
       checked=CHK)

# --- Al-Falaah Ciputat: TK level (existing school)
upsert("sekolah-islam-al-falaah-ciputat", name="Sekolah Islam Al-Falaah Ciputat", city="Tangerang Selatan", level="TK",
       year="2027/2028", registrationFee=315000, entryFee={"min": 7437500, "max": 8750000},
       tuition={"amount": 900000, "period": "month"},
       otherFees=[fee("Seragam 5 stel, kegiatan 1 tahun, BKOMG", "5 uniforms, 1 year of activities, parents' association", 3785000)],
       notes=L("Uang pangkal normal Rp8.750.000; diskon 15% (kakak/adik di Al-Falaah) Rp7.437.500; diskon 10% (kakak/adik alumni) Rp7.875.000. Total normal Rp13.435.000 (termasuk SPP Juli 2027). Tahap I 60% pada 2–11 Des 2026, tahap II 40% pada 25 Jan–3 Feb 2027; mundur dipotong 80%. SPP naik Rp50.000 per tahun. Kelompok A usia 4,2 tahun pada Juli 2027.",
               "Normal entry fee Rp8,750,000; 15% discount (sibling at Al-Falaah) Rp7,437,500; 10% discount (sibling/alumni) Rp7,875,000. Normal total Rp13,435,000 (incl. July 2027 tuition). Stage I 60% on 2-11 Dec 2026, stage II 40% on 25 Jan-3 Feb 2027; withdrawal forfeits 80%. Tuition rises Rp50,000 per year. Group A age 4.2 years in July 2027."),
       source=src("Prosedur SPMB TK Al-Falaah TA 2027/2028 (PDF situs resmi)", "https://sekolahal-falaah.sch.id/wp-content/uploads/2026/07/TK-PROSEDUR-SPMB-2027-2028.pdf"),
       checked=CHK)
