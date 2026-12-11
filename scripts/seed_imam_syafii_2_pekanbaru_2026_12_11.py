"""SMP IT Imam Syafii 2 Pekanbaru (2026-12-11).

Source: the school's own fee brochure "Rincian Biaya Pendidikan SMP IT Imam Syafii 2 Pekanbaru TP 2026-2027" (poster with
the school's Instagram @smpitimamsyafii2 and site smpitimsya2pku.sch.id), supplied by the site owner on 2026-12-11.
School facts (address, phone) from the school site https://smpitimsya2pku.sch.id/ (read 2026-12-11). The academic year
is printed on the brochure (TP 2026-2027), so it is not an assumption. Brochure has three tracks; the entry stores
Fullday Ikhwan (boys) as the main figures and the other two tracks in the notes (one entry per level+year+source).
Totals printed on the brochure: Fullday Ikhwan Rp15.100.000, Fullday Akhwat Rp15.200.000, Boarding Rp19.050.000
(each = one-off + annual + first month of SPP; checked: the line items add up).
"""
from seedlib import *

SRC = {"title": "Rincian Biaya Pendidikan SMP IT Imam Syafii 2 Pekanbaru TP 2026-2027 (brosur resmi sekolah)",
       "url": "https://smpitimsya2pku.sch.id/"}

upsert("smp-it-imam-syafii-2-pekanbaru", name="SMP IT Imam Syafii 2 Pekanbaru", city="Kota Pekanbaru",
       level="SMP", year="2026/2027", source=SRC, checked="2026-12-11", religion="Islam",
       district="Marpoyan Damai",
       address="Jl. Soekarno-Hatta No.2, Maharatu, Kec. Marpoyan Damai, Kota Pekanbaru, Riau 28283",
       phone="0821-2123-8838", website="https://smpitimsya2pku.sch.id/",
       entryFee={"min": 8000000, "max": 9000000},
       tuition={"amount": 1100000, "period": "month"},
       otherFees=[fee("Seragam", "Uniforms", 1800000),
                  fee("Buku paket kelas 7 (umum dan diniyah)", "Class 7 textbooks (general and diniyah)", 2100000),
                  fee("Biaya tahunan (pengembangan), dibayar setiap kenaikan kelas", "Annual (development) fee, paid at each grade promotion", 1500000),
                  fee("Biaya ekstrakurikuler", "Extracurricular fee", 600000)],
       notes=L("Nilai utama: program Fullday Ikhwan (putra): uang pangkal Rp8.000.000, SPP Rp1.100.000/bulan; total yang tertera di brosur Rp15.100.000. Fullday Akhwat (putri): sama, tetapi seragam Rp1.900.000 (total Rp15.200.000). Boarding: uang pangkal Rp9.000.000, seragam Rp1.800.000, buku Rp2.100.000, biaya tahunan Rp3.000.000, SPP Rp2.150.000/bulan, ekstrakurikuler dan kegiatan boarding Rp1.000.000 (total Rp19.050.000). Biaya yang sudah dibayar tidak dapat dikembalikan; diskon Rp1.000.000 hanya untuk 50 pendaftar ulang pertama (lunas), menurut catatan brosur.",
               "Main values: Fullday Ikhwan (boys) programme: entry fee Rp8,000,000, tuition Rp1,100,000/month; the brochure total is Rp15,100,000. Fullday Akhwat (girls): the same except uniforms Rp1,900,000 (total Rp15,200,000). Boarding: entry fee Rp9,000,000, uniforms Rp1,800,000, books Rp2,100,000, annual fee Rp3,000,000, tuition Rp2,150,000/month, extracurricular and boarding activities Rp1,000,000 (total Rp19,050,000). Fees already paid are non-refundable; a Rp1,000,000 discount applies only to the first 50 pupils who re-register and pay in full, per the brochure notes."))
