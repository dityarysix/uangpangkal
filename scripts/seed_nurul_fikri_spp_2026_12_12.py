"""Nurul Fikri Islamic School Depok: tuition (SPP), annual fees, discounts and refund terms (2026-12-12).

Source: official page https://ppdb.nurulfikri.sch.id/biaya (Academic Year 2027/2028, re-read 2026-12-12): section
"Ketentuan Daftar Ulang Tahunan dan Kenaikan SPP" (table per unit and year), the general and special discounts, and the
refund table. The earlier entries said the tuition was not published; that was wrong, the table is lower on the same page.
Tuition stored = year-1 SPP (the 2027/2028 intake's first year). Fees, registration tiers and other fees are kept as they were.
"""
import json
from seedlib import *

SLUG = "nurul-fikri-islamic-school-depok"
URL = "https://ppdb.nurulfikri.sch.id/biaya"
CHK = "2026-12-12"

OLD_ID = "besaran SPP tidak dicantumkan di situs."
OLD_EN = "the tuition amount is not published on the site."

SPP = {"TK": 1750000, "SD": 2400000, "SMP": 2500000, "SMA": 2500000}
YEARS = {
    "TK": ("SPP tahun 1: Rp1.750.000 per bulan (PG/TK A naik menjadi Rp1.850.000 di tahun 2; PG tahun 3 Rp1.950.000). Dana tahunan Rp2.000.000 mulai tahun 2 (PG dan TK A).",
           "Year 1 tuition: Rp1,750,000 per month (playgroup/TK A rises to Rp1,850,000 in year 2; playgroup year 3 Rp1,950,000). Annual fee Rp2,000,000 from year 2 (playgroup and TK A)."),
    "SD": ("SPP per bulan: tahun 1 Rp2.400.000, lalu Rp2.500.000, Rp2.600.000, Rp2.700.000, Rp2.800.000, Rp2.850.000 (tahun 2-6). Dana tahunan tahun 2-6: Rp4.500.000, Rp5.000.000, Rp5.200.000, Rp5.400.000, Rp5.600.000.",
           "Monthly tuition: year 1 Rp2,400,000, then Rp2,500,000, Rp2,600,000, Rp2,700,000, Rp2,800,000, Rp2,850,000 (years 2-6). Annual fee years 2-6: Rp4,500,000, Rp5,000,000, Rp5,200,000, Rp5,400,000, Rp5,600,000."),
    "SMP": ("SPP per bulan: Rp2.500.000 (tahun 1), Rp2.600.000 (tahun 2), Rp2.650.000 (tahun 3). Dana tahunan Rp5.000.000 (tahun 2) dan Rp5.500.000 (tahun 3).",
            "Monthly tuition: Rp2,500,000 (year 1), Rp2,600,000 (year 2), Rp2,650,000 (year 3). Annual fee Rp5,000,000 (year 2) and Rp5,500,000 (year 3)."),
    "SMA": ("SPP per bulan: Rp2.500.000 (tahun 1), Rp2.600.000 (tahun 2), Rp2.650.000 (tahun 3). Dana tahunan Rp5.750.000 (tahun 2) dan Rp6.250.000 (tahun 3).",
            "Monthly tuition: Rp2,500,000 (year 1), Rp2,600,000 (year 2), Rp2,650,000 (year 3). Annual fee Rp5,750,000 (year 2) and Rp6,250,000 (year 3)."),
}
DISC = {
    "TK": ("Potongan dana pengembangan bila daftar ulang lunas: s.d. 31 Des 2026 Rp2.000.000 (tenggat 31 Okt Rp4.000.000 dan 30 Nov Rp3.000.000 sudah lewat saat diperiksa).",
           "Development-fund discount if re-registration is paid in full: by 31 Dec 2026 Rp2,000,000 (the 31 Oct Rp4,000,000 and 30 Nov Rp3,000,000 deadlines had passed when checked)."),
    "OTHER": ("Potongan dana pengembangan bila daftar ulang lunas: s.d. 31 Des 2026 Rp1.500.000 (tenggat 31 Okt Rp4.000.000 dan 30 Nov Rp2.000.000 sudah lewat saat diperiksa).",
              "Development-fund discount if re-registration is paid in full: by 31 Dec 2026 Rp1,500,000 (the 31 Oct Rp4,000,000 and 30 Nov Rp2,000,000 deadlines had passed when checked)."),
}
COMMON_ID = "Potongan khusus (tidak dapat digabung): saudara kandung 5%/10%, asal Nurul Fikri/NFBS Bogor 10%, prestasi nasional 50%, hafalan Al-Qur'an 15% atau 50%. Pengembalian daftar ulang bila mundur: 80% (s.d. 30 Nov 2026), 50% (s.d. 31 Mar 2027), 0% sesudahnya."
COMMON_EN = "Special discounts (not combinable): sibling 5%/10%, from Nurul Fikri/NFBS Bogor 10%, national achievement 50%, Qur'an memorisation 15% or 50%. Re-registration refund on withdrawal: 80% (by 30 Nov 2026), 50% (by 31 Mar 2027), 0% after."

doc = json.loads((OUT / f"{SLUG}.json").read_text(encoding="utf-8"))
done = []
for f in list(doc["fees"]):
    if f["source"]["url"] != URL or f["academicYear"] != "2027/2028":
        continue
    lvl = f["level"]
    nid, nen = f["notes"]["id"], f["notes"]["en"]
    nid = nid.replace(OLD_ID, "").strip()
    nen = nen.replace(OLD_EN, "").strip()
    nid = nid.replace("antar jemput; ", "antar jemput. ").replace("antar jemput;", "antar jemput.")
    nen = nen.replace("transport; ", "transport. ").replace("transport;", "transport.")
    d = DISC["TK"] if lvl == "TK" else DISC["OTHER"]
    notes = L(f"{nid} {YEARS[lvl][0]} {d[0]} {COMMON_ID}", f"{nen} {YEARS[lvl][1]} {d[1]} {COMMON_EN}")
    keep = {k: f[k] for k in ("registrationFee", "entryFee", "otherFees") if k in f}
    upsert(SLUG, name=doc["name"], city=doc["city"], level=lvl, year="2027/2028", source=f["source"], checked=CHK,
           tuition={"amount": SPP[lvl], "period": "month"}, notes=notes, **keep)
    done.append(lvl)
print("updated", done)
