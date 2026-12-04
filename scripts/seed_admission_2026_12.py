"""Admission procedures (2026-12-04), each from the same official page/post already used for the fee entries.

- Assunnah Cirebon, "PPDB Assunnah Cirebon 2027/2028 - Alur Pendaftaran PPDB Online" https://ppdb.assunnahcirebon.com/
  (seven-step flow printed on the page; read 2026-11-30, re-used here).
- Yayasan Pendidikan Harapan Medan Kampus 1, Instagram post of the official account @yaspendharmedan, 24 Dec 2025
  https://www.instagram.com/p/DSo_rZhE0bv/ (requirements and registration place/hours printed on the poster).
- SD Integral Luqman Al-Hakim Jember, PPDB page https://lah.sch.id/ppdb (documents list, payment procedure, and the
  notes under the TA 2024/2025 fee sheet; older data).
"""
from seedlib import *

CHK = "2026-12-04"

# --- Assunnah Cirebon: same seven-step flow for every level
ASN_SRC = {"title": "PPDB Assunnah Cirebon 2027/2028 – Alur Pendaftaran (situs resmi)", "url": "https://ppdb.assunnahcirebon.com/"}
ASN_STEPS = [
    L("Pilih jenjang sesuai usia dan kriteria calon siswa.", "Choose the level that matches the applicant's age and criteria."),
    L("Cek persyaratan usia, kualifikasi, dan dokumen administratif.", "Check the age, qualification and document requirements."),
    L("Bayar biaya pendaftaran dengan transfer sesuai kode bayar ke rekening resmi Yayasan.", "Pay the registration fee by transfer using the payment code to the foundation's official account."),
    L("Isi formulir online dan unggah dokumen persyaratan di portal PPDB.", "Fill in the online form and upload the required documents on the PPDB portal."),
    L("Ikuti seleksi: observasi (TK/SD) atau tes akademis, tes Al-Qur'an, dan wawancara (MTs/MA).", "Take the selection: observation (kindergarten/primary) or an academic test, Qur'an test and interview (MTs/MA)."),
    L("Pengumuman hasil kelulusan disampaikan melalui WhatsApp.", "Results are announced via WhatsApp."),
    L("Daftar ulang: verifikasi berkas fisik dan penyelesaian pembiayaan awal masuk sekolah.", "Re-registration: physical document verification and payment of the initial entry costs."),
]
for lvl, test in [("TK", L("Observasi.", "Observation.")), ("SD", L("Observasi.", "Observation.")),
                  ("SMP", L("Tes akademis, tes Al-Qur'an, dan wawancara (MTs).", "Academic test, Qur'an test and interview (MTs).")),
                  ("SMA", L("Tes akademis, tes Al-Qur'an, dan wawancara (MA).", "Academic test, Qur'an test and interview (MA)."))]:
    add_admission("assunnah-cirebon", {"level": lvl, "academicYear": "2027/2028", "steps": ASN_STEPS, "documents": [], "test": test,
                  "source": ASN_SRC, "checked": CHK})

# --- Yayasan Pendidikan Harapan Medan, Kampus 1 (six units)
HRP_SRC = {"title": "Pendaftaran Peserta Didik Baru Kampus 1 TA 2026-2027 (Instagram resmi @yaspendharmedan, 24 Des 2025)",
           "url": "https://www.instagram.com/p/DSo_rZhE0bv/", "published": "2025-12-24"}
for slug, lvl in [("tk-harapan-1-medan", "TK"), ("sd-harapan-1-medan", "SD"), ("sd-harapan-2-medan", "SD"),
                  ("smp-harapan-1-medan", "SMP"), ("smp-harapan-2-medan", "SMP"), ("sma-harapan-1-medan", "SMA")]:
    add_admission(slug, {"level": lvl, "academicYear": "2026/2027",
        "steps": [L("Daftar online di psb.harapan.ac.id, atau datang langsung ke Jl. Imam Bonjol No.35 Medan (Senin–Jumat 08.00–15.00, Sabtu 08.00–13.00).", "Register online at psb.harapan.ac.id, or in person at Jl. Imam Bonjol No.35 Medan (Mon–Fri 08:00–15:00, Sat 08:00–13:00).")],
        "documents": [L("Formulir pendaftaran terisi", "Completed registration form"), L("Fotokopi akta kelahiran", "Copy of birth certificate"),
                      L("Fotokopi kartu keluarga", "Copy of family card"), L("Fotokopi KTP orang tua siswa", "Copy of parents' ID cards")],
        "notes": L("Diskon uang pangkal 50% untuk pendaftaran 17 Nov 2025–28 Feb 2026 (syarat dan ketentuan berlaku). Informasi pendaftaran Kampus 1; narahubung tercantum di poster (0812 9797 4141). Kampus II (Johor, Deli Tua) memiliki narahubung terpisah.", "50% entry-fee discount for registration 17 Nov 2025–28 Feb 2026 (terms apply). Campus 1 registration information; the contact person is printed on the poster (0812 9797 4141). Campus II (Johor, Deli Tua) has a separate contact."),
        "source": HRP_SRC, "checked": CHK})

# --- SD Integral Luqman Al-Hakim Jember (TA 2024/2025, older data)
LAH_SRC = {"title": "SD Luqman Al-Hakim Jember – PPDB (situs resmi, TA 2024/2025)", "url": "https://lah.sch.id/ppdb"}
add_admission("sd-integral-luqman-al-hakim-jember", {"level": "SD", "academicYear": "2024/2025",
    "period": L("Gelombang inden 1 Agu–31 Des 2023; gelombang reguler 1 Jan–30 Apr 2024.", "Early (inden) wave 1 Aug–31 Dec 2023; regular wave 1 Jan–30 Apr 2024."),
    "steps": [L("Bayar infaq pendaftaran (Rp150.000 gelombang inden, Rp300.000 gelombang reguler) dengan datang ke kantor Yayasan Adh Dhuha (Jl. Kaliurang No.5, Sumbersari) atau transfer ke rekening BSI Yayasan.", "Pay the registration contribution (Rp150,000 early wave, Rp300,000 regular wave) in person at the Yayasan Adh Dhuha office (Jl. Kaliurang No.5, Sumbersari) or by transfer to the foundation's BSI account."),
              L("Konfirmasi lewat WhatsApp ke sentral keuangan dengan bukti pembayaran dan nama siswa.", "Confirm via WhatsApp with the finance centre, sending the proof of payment and the pupil's name."),
              L("Isi formulir pendaftaran.", "Fill in the registration form.")],
    "documents": [L("Foto kartu keluarga (KK)", "Photo of family card"), L("Foto KTP ayah dan ibu", "Photo of both parents' ID cards"),
                  L("Foto akta kelahiran calon siswa", "Photo of the applicant's birth certificate"), L("Foto calon siswa", "Photo of the applicant"),
                  L("Fotokopi ijazah (dikumpulkan saat masuk sekolah)", "Copy of the previous diploma (submitted on entry)"), L("Ukuran seragam siswa baru", "New pupil's uniform sizes")],
    "notes": L("Data lama (TA 2024/2025). Catatan pada lembar biaya: jika calon siswa mengundurkan diri, semua biaya pendidikan dikembalikan kecuali pendaftaran, seragam, dan uang gedung (uang gedung dikembalikan 50% dengan syarat semua pembayaran sudah lunas).",
               "Older data (2024/2025). Note on the fee sheet: if an applicant withdraws, all education fees are refunded except registration, uniforms and the building fee (the building fee is refunded at 50% if all payments are settled)."),
    "source": LAH_SRC, "checked": CHK})
