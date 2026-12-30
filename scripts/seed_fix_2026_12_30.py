"""Corrections from the 30 Dec 2026 check of the 29 Dec monthly update.

Sources (all read 2026-12-30):
- Semen Padang Schools SMP brochure 2027/2028, https://spmb.semenpadangschools.id/testimonials/
  (participation fee by stage, printed in the brochure image; the 29 Dec entry had left it out).
- Sekolah Providentia home page, https://www.providentia.sch.id/ (address).
- SDIT Cahaya Quran site footer, https://cahayaquran.sch.id/ (address).
- Global Prestasi School home page, https://globalprestasi.sch.id/ (Bandung campus address).
"""
import json

from seedlib import OUT, L, upsert

CHK = "2026-12-30"


def patch(slug, drop_district=False, **fields):
    path = OUT / f"{slug}.json"
    doc = json.loads(path.read_text(encoding="utf-8"))
    doc.update(fields)
    if drop_district:
        doc.pop("district", None)
    order = ["name", "city", "district", "address", "npsn", "levels", "curriculum", "religion",
             "website", "phone", "fees", "admission"]
    doc = {k: doc[k] for k in order if k in doc}
    path.write_text(json.dumps(doc, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")


# Semen Padang SMP: replace the news-post entry (no entry fee) with the brochure entry.
NEWS = "https://semenpadangschools.id/pendaftaran-spmb-semen-padang-schools-tahun-2027-2028-telah-dibuka/"
SPB = {"title": "Brosur SPMB 2027/2028 Semen Padang Schools (situs SPMB resmi)",
       "url": "https://spmb.semenpadangschools.id/testimonials/"}
path = OUT / "semen-padang-schools.json"
doc = json.loads(path.read_text(encoding="utf-8"))
doc["fees"] = [f for f in doc["fees"] if not (f["level"] == "SMP" and f["source"]["url"] == NEWS)]
path.write_text(json.dumps(doc, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
upsert("semen-padang-schools", name="Semen Padang Schools", city="Kota Padang", level="SMP", year="2027/2028",
       source=SPB, checked=CHK, registrationFee=150000, entryFee={"min": 3300000, "max": 5700000},
       tuition={"amount": 430000, "period": "month"},
       notes=L("Uang partisipasi menurut tahap: Rp3,3 juta (1 Agu–31 Des 2026), Rp3,8 juta (1 Jan–30 Apr 2027), Rp5 juta (1 Mei–30 Jun 2027), Rp5,7 juta (mulai 1 Juli 2027).",
               "Participation fee by stage: Rp3.3M (1 Aug–31 Dec 2026), Rp3.8M (1 Jan–30 Apr 2027), Rp5M (1 May–30 Jun 2027), Rp5.7M (from 1 July 2027)."))

patch("sekolah-providentia-jakarta", address="Jl. Kedoya Raya 35, Kebon Jeruk, Jakarta Barat")
patch("sdit-cahaya-quran-depok", district="Sukmajaya",
      address="Jl. H. Dimun Raya (Gg. Merah Delima), Kp. Sidamukti 01/01, Sukmajaya, Depok")
patch("global-prestasi-school-bandung", drop_district=True,
      address="Allegro Altura Complex, Jl. Citra Green, Dago, Kota Bandung 40142")
