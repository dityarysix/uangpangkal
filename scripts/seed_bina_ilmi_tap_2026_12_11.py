"""SDIT Bina Ilmi Palembang fee figures (2026-12-11).

Source: theAsianparent Indonesia, "10 Rekomendasi SD Swasta di Palembang Terbaik dan Terbaru", published 2026-05-22
https://id.theasianparent.com/sd-swasta-di-palembang-terbaik (section "SDIT Bina Ilmi"; read 2026-12-11).
The section does not state an academic year; from the publish date (May 2026) it is read as 2026/2027 (assumed,
confirmed by the owner). Figures copied as printed: form Rp400.000; activity Rp2.300.000; sarpras Rp4.900.000; uniform
Rp1.000.000; "biaya pendaftaran" Rp11.535.000-13.035.000 (TK Bina Ilmi alumni) / Rp13.435.000-14.935.000 (outside),
depending on the registration wave; building fee Rp3.150.000-4.650.000 (alumni) / Rp3.900.000-5.400.000 (outside);
SPP Rp785.000/month. The article does not say whether the "biaya pendaftaran" package already includes the itemised
fees, so they are listed separately and not summed.
Not used: a Google AI Overview screenshot (AI summary, no verifiable post) and the school's own site binailmi.sch.id
(hidden spam links); the official Instagram reels checked on 2026-12-11 show no fees.
"""
from seedlib import *

SRC = {"title": "10 Rekomendasi SD Swasta di Palembang Terbaik dan Terbaru (theAsianparent Indonesia)",
       "url": "https://id.theasianparent.com/sd-swasta-di-palembang-terbaik", "published": "2026-05-22"}

upsert("sdit-bina-ilmi-palembang", name="SDIT Bina Ilmi Palembang", city="Kota Palembang",
       level="SD", year="2026/2027", yearAssumed=True, source=SRC, checked="2026-12-11",
       registrationFee=400000,
       entryFee={"min": 11535000, "max": 14935000},
       tuition={"amount": 785000, "period": "month"},
       otherFees=[fee("Uang kegiatan", "Activity fee", 2300000),
                  fee("Uang sarpras", "Facilities (sarpras) fee", 4900000),
                  fee("Seragam", "Uniforms", 1000000)],
       notes=L("Biaya formulir Rp400.000. \"Biaya pendaftaran\" Rp11.535.000–Rp13.035.000 untuk alumni TK Bina Ilmi dan Rp13.435.000–Rp14.935.000 untuk calon dari luar, tergantung gelombang; artikel tidak merinci apakah paket ini sudah termasuk uang kegiatan dan sarpras, jadi tidak dijumlahkan. Uang pembangunan Rp3.150.000–Rp4.650.000 (alumni TK Bina Ilmi) atau Rp3.900.000–Rp5.400.000 (luar). Tahun ajaran diasumsikan dari tanggal terbit artikel (22 Mei 2026); konfirmasi angka ke sekolah.",
               "Form fee Rp400,000. The \"registration fee\" package is Rp11,535,000–Rp13,035,000 for TK Bina Ilmi alumni and Rp13,435,000–Rp14,935,000 for outside applicants, depending on the registration wave; the article does not say whether it already includes the activity and facilities fees, so they are not summed. Building fee Rp3,150,000–Rp4,650,000 (TK Bina Ilmi alumni) or Rp3,900,000–Rp5,400,000 (outside). The year is assumed from the article's publish date (22 May 2026); confirm the figures with the school."))
