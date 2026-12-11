"""Palembang private SD fee figures from one article (2026-12-11).

Source: theAsianparent Indonesia, "10 Rekomendasi SD Swasta di Palembang Terbaik dan Terbaru, Beserta Biaya Masuk dan SPP",
published 2026-05-22, https://id.theasianparent.com/sd-swasta-di-palembang-terbaik (read 2026-12-11). Media list (data rule 9).
Years: the article prints a year only for SD Khalifah Annizam ("2022-2023"); for the others the year is read from the
publish date as 2026/2027 and marked yearAssumed. Because the same article re-uses an older year for Khalifah Annizam, some
figures may be recycled from earlier years, and every entry carries a caution note. Amounts are copied as printed.
Skipped from the same article: Sekolah Alam Palembang (SAPA) (page already has newer figures from the school's own site),
SDIT Menara Fitrah (article puts it in Palembang, the school and our record are in Indralaya, Ogan Ilir; figures differ),
SDIT Bina Ilmi (done in seed_bina_ilmi_tap_2026_12_11.py).
"""
from seedlib import *

CHK = "2026-12-11"
SRC = {"title": "10 Rekomendasi SD Swasta di Palembang Terbaik dan Terbaru (theAsianparent Indonesia)",
       "url": "https://id.theasianparent.com/sd-swasta-di-palembang-terbaik", "published": "2026-05-22"}
CITY = "Kota Palembang"
CAUTION_ID = " Tahun ajaran 2026/2027 diasumsikan dari tanggal terbit artikel (22 Mei 2026); artikel yang sama memakai tahun lama untuk sekolah lain, jadi angka bisa saja daur ulang. Konfirmasi ke sekolah."
CAUTION_EN = " The year 2026/2027 is assumed from the article's publish date (22 May 2026); the same article uses an older year for another school, so figures may be recycled. Confirm with the school."


def s(slug, name, nid, nen, assumed=True, year="2026/2027", **kw):
    upsert(slug, name=name, city=CITY, level="SD", year=year, source=SRC, checked=CHK,
           **({"yearAssumed": True} if assumed else {}),
           notes=L(nid + (CAUTION_ID if assumed else " Tahun ajaran sesuai yang tertulis di artikel; konfirmasi ke sekolah."),
                   nen + (CAUTION_EN if assumed else " The year is as printed in the article; confirm with the school.")), **kw)


s("sd-islam-az-zahrah-palembang", "SD Islam Az-Zahrah Palembang",
  "Biaya pendaftaran Rp14.920.000 untuk alumni TKIT Az-Zahrah dan Rp17.920.000 untuk non-alumni.",
  "Registration cost Rp14,920,000 for TKIT Az-Zahrah alumni and Rp17,920,000 for non-alumni.",
  entryFee={"min": 14920000, "max": 17920000}, tuition={"amount": 650000, "period": "month"})

s("sd-islam-al-azhar-cairo-palembang", "SD Islam Al-Azhar Cairo Palembang",
  "Artikel menulis \"total biaya masuk SD\" Rp23.300.000 tanpa rincian.",
  "The article gives a \"total entry cost for SD\" of Rp23,300,000 without a breakdown.",
  entryFee={"min": 23300000}, tuition={"amount": 850000, "period": "month"})

s("sd-kusuma-bangsa-palembang", "SD Kusuma Bangsa Palembang",
  "Uang pembangunan Rp13.500.000; biaya pendaftaran tidak disebut.",
  "Building fee Rp13,500,000; no registration fee is stated.",
  entryFee={"min": 13500000}, tuition={"amount": 1400000, "period": "month"},
  otherFees=[fee("Seragam", "Uniforms", 2100000)])

s("sd-xaverius-1-palembang", "SD Xaverius 1 Palembang",
  "Biaya masuk \"mulai dari\" Rp4.000.000 (sekolah memakai subsidi silang, jadi biaya bisa berbeda per keluarga).",
  "Entry cost \"starting from\" Rp4,000,000 (the school uses cross-subsidy, so it can differ per family).",
  entryFee={"min": 4000000}, tuition={"amount": 400000, "period": "month"},
  otherFees=[fee("Seragam", "Uniforms", 700000)])

s("sdit-al-furqon-palembang", "SDIT Al Furqon Palembang",
  "Biaya pendaftaran Rp350.000 untuk alumni TKIT Al Furqon dan Rp500.000 untuk luar TK (nilai yang ditampilkan: luar TK). Uang pangkal Rp10.725.000 (alumni) atau Rp13.000.000 (luar); total uang masuk Rp16.820.000 (alumni) atau Rp19.095.000 (luar), sudah termasuk seragam, kegiatan, dan buku menurut artikel.",
  "Registration fee Rp350,000 for TKIT Al Furqon alumni and Rp500,000 for outside applicants (the value shown is the outside rate). Entry fee Rp10,725,000 (alumni) or Rp13,000,000 (outside); total entry cost Rp16,820,000 (alumni) or Rp19,095,000 (outside), which the article presents as including uniform, activities and books.",
  religion="Islam", address="Jl. R. Sukamto No. 1332, Pipa Reja, Kemuning, Palembang",
  registrationFee=500000, entryFee={"min": 10725000, "max": 13000000}, tuition={"amount": 1100000, "period": "month"},
  otherFees=[fee("Seragam", "Uniforms", 1850000), fee("Uang kegiatan (per tahun)", "Activity fee (per year)", 1495000),
             fee("Uang buku", "Books", 1650000)])

s("sekolah-alam-indonesia-palembang", "Sekolah Alam Indonesia Palembang",
  "Formulir Rp400.000; sit-in dan observasi Rp500.000; DPP Rp13.500.000; total uang masuk menurut artikel Rp18.800.000. \"Bea guru\" Rp700.000 per bulan dibaca sebagai SPP bulanan.",
  "Form Rp400,000; sit-in and observation Rp500,000; DPP Rp13,500,000; total entry cost per the article Rp18,800,000. The monthly \"bea guru\" (teacher fee) of Rp700,000 is read as monthly tuition.",
  address="Jl. Sukabangun 2, Lorong Masjid, Palembang",
  registrationFee=400000, entryFee={"min": 13500000}, tuition={"amount": 700000, "period": "month"},
  otherFees=[fee("Sit-in dan observasi", "Sit-in and observation", 500000),
             fee("Jihad harta (per tahun)", "Annual contribution (jihad harta, per year)", 3700000)])

s("sd-islam-khalifah-annizam-palembang", "SD Islam Khalifah Annizam Palembang",
  "Pendaftaran Rp500.000; uang pembangunan 6 tahun Rp8.000.000; total awal masuk menurut artikel Rp16.360.000. Biaya lain: observasi Rp175.000, asuransi anak Rp85.000, infaq Khalifah Annizam Peduli Rp150.000, daftar ulang per tahun Rp1.500.000.",
  "Registration Rp500,000; 6-year building fee Rp8,000,000; total initial cost per the article Rp16,360,000. Other: observation Rp175,000, child insurance Rp85,000, Khalifah Annizam Peduli donation Rp150,000, yearly re-registration Rp1,500,000.",
  assumed=False, year="2022/2023",
  registrationFee=500000, entryFee={"min": 8000000}, tuition={"amount": 800000, "period": "month"},
  otherFees=[fee("Uang kegiatan", "Activity fee", 3350000), fee("Seragam", "Uniforms", 1800000), fee("Uang buku paket", "Textbooks", 1500000),
             fee("Daftar ulang per tahun", "Annual re-registration", 1500000)])
