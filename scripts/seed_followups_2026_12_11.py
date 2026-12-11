"""Follow-ups from CLAUDE.md section 13 (2026-12-11), official sources only.

- PJ Global School Malang: school website pages https://www.pjglobalschool.sch.id/contact and /our-school
  (read 2026-12-11): three campuses (Bukit Dieng TK-SMA, Suhat TK-SMP, Araya TK-SD), phone, address of the main
  campus, Cambridge + Kurikulum Indonesia menu pages. The /fees and /procedure-requirements pages linked in the
  site menu return 404, so no new fee figures are added (the older article entry stays as it is).
- SDIT Bina Ilmi Palembang: online registration form of the foundation (SIT Bina Ilmi), https://spmb.binailmi.sch.id/
  ("Mendaftar Untuk Tahun Ajaran 2027/2028", read 2026-12-11). The form lists the SD units Bukit, Lemabang and
  Jakabaring. No fees are published. The main site binailmi.sch.id is NOT used as a source or website link: its
  homepage carried hidden gambling-spam links when fetched.
Skipped (no usable official source): SD Teladan Yogyakarta (sekolahteladan.sch.id returns 401/Google sign-in),
SDIT Cempaka Ria and SDIT Al-Abrar (no official site found), Sekolah Dian Harapan Makassar (admission data already present).
"""
from seedlib import *

CHK = "2026-12-11"

# --- PJ Global School Malang: school facts from the official site
ensure_school("pj-global-school-malang", name="PJ Global School Malang", city="Kota Malang",
              levels=["TK", "SD", "SMP", "SMA"],
              district="Sukun",
              address="Jl. Bukit Dieng No.T-12, Pisang Candi, Kec. Sukun, Kota Malang 65146 (kampus Bukit Dieng; kampus lain: Suhat dan Araya)",
              phone="(0341) 405655",
              website="https://www.pjglobalschool.sch.id/",
              curriculum=["Cambridge", "Nasional"])

# --- SDIT Bina Ilmi Palembang: admission flow from the official SPMB form
BI_SRC = {"title": "SPMB SIT Bina Ilmi – formulir pendaftaran online TA 2027/2028 (situs resmi)",
          "url": "https://spmb.binailmi.sch.id/"}
add_admission("sdit-bina-ilmi-palembang", {"level": "SD", "academicYear": "2027/2028",
    "steps": [L("Isi formulir pendaftaran online di spmb.binailmi.sch.id: data calon siswa, kategori (siswa baru atau pindahan), unit yang dituju (SD Bukit, SD Lemabang atau SD Jakabaring), kelas yang dituju, pilihan asrama atau non-asrama, asal sekolah, serta data dan nomor HP ayah dan ibu.",
                "Fill in the online registration form at spmb.binailmi.sch.id: applicant details, category (new or transfer pupil), target unit (SD Bukit, SD Lemabang or SD Jakabaring), target grade, boarding or non-boarding, previous school, and the parents' details and phone numbers.")],
    "documents": [],
    "notes": L("Halaman resmi hanya memuat formulir; biaya, jadwal, dan dokumen tidak dipublikasikan di sana. Alamat unit Bukit: Jl. Bukit Baru III No.78, Bukit Lama, Ilir Barat I, Palembang.",
               "The official page only has the form; fees, schedule and documents are not published there. Bukit unit address: Jl. Bukit Baru III No.78, Bukit Lama, Ilir Barat I, Palembang."),
    "source": BI_SRC, "checked": CHK})
