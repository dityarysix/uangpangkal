/**
 * Scholarship info (panel on the home page + full page /beasiswa/).
 * Every item is summarised from the provider's OWN page, read on BEASISWA_CHECKED:
 *   PIP        https://pip.kemendikdasmen.go.id/ (readable text is at /home_v1; /v2 is a JavaScript app)
 *   KIP Kuliah https://kip-kuliah.kemdiktisaintek.go.id/
 *   Garuda     https://beasiswagaruda.kemdiktisaintek.go.id/ (+ official "Buku Panduan Pendaftaran Beasiswa Garuda 2027" PDF)
 *   Djarum     https://djarumbeasiswaplus.org/about-us (the site blocks automated access; the owner supplied a screenshot of the page)
 *   TELADAN    https://www.tanotofoundation.org/initiative/teladan/
 *   Unggulan   https://beasiswaunggulan.kemendikdasmen.go.id/
 *   Pertamina Sobat Bumi https://www.pertaminafoundation.org/
 *   BCA PPBP/PPTI + Bakti BCA: official BCA press releases on bca.co.id (karir.bca.co.id/beasiswa-bca is the registration page)
 *   Telkom     https://smb.telkomuniversity.ac.id/jalur-seleksi/jalur-beasiswa-prestasi/
 *   Gajayana   https://beasiswa.unigamalang.ac.id/berita/1
 *   CT ARSA    https://spmb.smauctarsaskh.sch.id/ (dates are in the brochure, /brosur2627.pdf)
 *   KTB        https://kemalatarunabhayangkara.sch.id/ (+ https://admission.ktb.sch.id/)
 * Garuda: its home page is a JavaScript app; re-read the official guide PDF https://beasiswagaruda.kemdiktisaintek.go.id/buku-panduan-pendaftaran-beasiswa-garuda-2027.pdf
 *   (pdftotext; a newer cycle uses a new file name, look for 'buku-panduan-pendaftaran-beasiswa-garuda' on the site).
 * When some items cannot be re-read, say so in BEASISWA_UI.note (it already does) instead of implying every item was re-checked on the date.
 * Not included: Beasiswa Bank Indonesia and SatuBeasiswa (sites block automated access); do not bypass blocks.
 * Rules: official source only, no figure that is not on the official page, summary <=150 chars, status <=80 chars,
 * texts first drafted by Haiku and verified against the page. Update BEASISWA_CHECKED when pages are re-read.
 * `state` = registration situation on BEASISWA_CHECKED: open | unknown (no schedule on page) | closed.
 */
import type { Lang } from './i18n';
type T = Record<Lang, string>;

export const BEASISWA_CHECKED = '2026-12-31';

export type Scholarship = {
  name: string; url: string; group: 'siswa' | 'mahasiswa'; state: 'open' | 'unknown' | 'closed';
  level: T; summary: T; status: T;
};

/** Order = display order (open first, then unknown, then closed). */
export const BEASISWA: Scholarship[] = [
  {
    name: 'Beasiswa PPBP dan PPTI BCA 2027 (BCA)', url: 'https://karir.bca.co.id/beasiswa-bca', group: 'siswa', state: 'open',
    level: { id: 'Siswa kelas XII atau lulusan SMA/SMK (PPBP: usia maks. 19 tahun saat mendaftar)', en: 'Grade XII students or SMA/SMK graduates (PPBP: max. age 19 when applying)' },
    summary: { id: 'Pendidikan 2,5 tahun di BCA Learning Institute, Sentul: PPBP (bisnis/perbankan) atau PPTI (informatika). Bebas biaya, uang saku, asrama.', en: '2.5-year study at BCA Learning Institute, Sentul: PPBP (business/banking) or PPTI (informatics). Free tuition, allowance, dormitory.' },
    status: { id: 'PPBP Batch 2 (TA 2027) dibuka; daftar sebelum 25 Januari 2027', en: 'PPBP Batch 2 (2027) is open; register before 25 January 2027' },
  },
  {
    name: 'Jalur Beasiswa Prestasi (Telkom University)', url: 'https://smb.telkomuniversity.ac.id/jalur-seleksi/jalur-beasiswa-prestasi/', group: 'siswa', state: 'open',
    level: { id: 'Lulusan SMA/SMK/MA 2025-2027 yang berprestasi; nilai rapor semester 1-4 minimal 75', en: 'SMA/SMK/MA graduates of 2025-2027 with achievements; semester 1-4 grades at least 75' },
    summary: { id: 'Beasiswa Unggulan (bebas biaya pendidikan sampai lulus) atau Beasiswa Pintar (potongan tahun pertama); syarat dan ketentuan berlaku.', en: 'Beasiswa Unggulan (free tuition until graduation) or Beasiswa Pintar (first-year discount); terms and conditions apply.' },
    status: { id: 'Pendaftaran 23 November 2026 - 15 Januari 2027', en: 'Applications 23 November 2026 - 15 January 2027' },
  },
  {
    name: 'Beasiswa Yayasan dan KIP Kuliah (Universitas Gajayana Malang)', url: 'https://beasiswa.unigamalang.ac.id/', group: 'siswa', state: 'open',
    level: { id: 'Calon mahasiswa baru Universitas Gajayana Malang', en: 'Incoming students of Universitas Gajayana Malang' },
    summary: { id: 'Pendaftaran beasiswa Yayasan dan KIP Kuliah untuk calon mahasiswa baru TA 2027/2028 melalui portal beasiswa kampus.', en: 'Foundation and KIP Kuliah scholarship applications for incoming 2027/2028 students through the university portal.' },
    status: { id: 'Dibuka 1 Januari - 31 Juli 2027', en: 'Opens 1 January, closes 31 July 2027' },
  },
  {
    name: 'Beasiswa Garuda 2027 (Kemdiktisaintek, didanai LPDP)', url: 'https://beasiswagaruda.kemdiktisaintek.go.id/', group: 'siswa', state: 'open',
    level: { id: 'Siswa kelas 12 SMA/SMK/MA atau sederajat', en: 'Grade 12 SMA/SMK/MA students or equivalent' },
    summary: { id: 'Beasiswa S1 di perguruan tinggi terbaik dunia (didanai LPDP): SPP, biaya pendaftaran, tunjangan buku, dan dana pendukung termasuk biaya hidup.', en: 'Bachelor’s scholarship at top universities worldwide (LPDP-funded): tuition, registration, book allowance, and support funds incl. living costs.' },
    status: { id: 'Pendaftaran dibuka 12 November 2026 - 4 Januari 2027', en: 'Applications open 12 November 2026 - 4 January 2027' },
  },
  {
    name: 'SMA Unggulan CT ARSA Foundation Sukoharjo', url: 'https://spmb.smauctarsaskh.sch.id/', group: 'siswa', state: 'open',
    level: { id: 'Lulusan SMP/MTs 2027, Muslim, keluarga tidak mampu, dari Jateng, DIY, atau sebagian Jatim', en: '2027 SMP/MTs graduates, Muslim, low-income, from Central Java, Yogyakarta or parts of East Java' },
    summary: { id: 'SMA berasrama TA 2027/2028 dengan biaya pendidikan dan asrama gratis. Wajib punya prestasi akademik atau non-akademik.', en: 'Boarding senior high school (2027/2028) with free education and dormitory. Academic or non-academic achievement required.' },
    status: { id: 'Pendaftaran 14 September 2026 - 3 Januari 2027', en: 'Applications 14 September 2026 - 3 January 2027' },
  },
  {
    name: 'PIP (Kemendikdasmen)', url: 'https://pip.kemendikdasmen.go.id/', group: 'siswa', state: 'unknown',
    level: { id: 'SMA/SMK (juga SD dan SMP)', en: 'SMA/SMK (also SD and SMP)' },
    summary: { id: 'Bantuan uang tunai dari pemerintah bagi peserta didik dari keluarga miskin atau rentan miskin untuk membiayai pendidikan.', en: 'Cash aid from the government for students from poor or near-poor families, to help pay for their education.' },
    status: { id: 'Nominal dan jadwal pendaftaran tidak tertulis di halaman utama.', en: 'Amounts and registration dates are not stated on the home page.' },
  },
  {
    name: 'Djarum Beasiswa Plus (Djarum Foundation)', url: 'https://djarumbeasiswaplus.org/', group: 'mahasiswa', state: 'unknown',
    level: { id: 'Beasiswa prestasi untuk mahasiswa', en: 'Merit scholarship for university students' },
    summary: { id: 'Beasiswa prestasi sejak 1984 untuk mahasiswa berpotensi tinggi, disertai dana pendidikan, pelatihan soft skills, dan jejaring.', en: 'Merit scholarship since 1984 for high-potential university students, with education funding, soft skills training, and networking.' },
    status: { id: 'Jadwal pendaftaran tidak tertulis di halaman ini; cek situs resmi.', en: 'Registration schedule is not stated on this page; check the official website.' },
  },
  {
    name: 'TELADAN (Tanoto Foundation)', url: 'https://www.tanotofoundation.org/initiative/teladan/', group: 'mahasiswa', state: 'closed',
    level: { id: 'Perguruan tinggi (S1)', en: 'University (S1)' },
    summary: { id: 'Program kepemimpinan untuk mahasiswa S1 (usia 18-22 tahun) di universitas mitra, dengan bantuan biaya kuliah penuh dan uang saku.', en: 'Leadership program for S1 students aged 18-22 at partner universities, covering full tuition and a living allowance.' },
    status: { id: 'Pendaftaran 2027 berakhir 7 September 2026; jadwal berikutnya belum tertulis.', en: '2027 registration ended September 7, 2026; next schedule not stated.' },
  },
  {
    name: 'Beasiswa Bakti BCA 2027 (BCA)', url: 'https://www.bca.co.id/en/tentang-bca/media-riset/pressroom/siaran-pers/2026/08/10/04/11/beasiswa-bakti-bca-2027-resmi-dibuka-komitmen-cetak-talenta-muda', group: 'mahasiswa', state: 'closed',
    level: { id: 'Mahasiswa S1 semester 3 di PTN Indonesia', en: 'Semester 3 undergraduate students at state universities in Indonesia' },
    summary: { id: 'Dana pendidikan berupa uang saku dan bantuan biaya kuliah, program orientasi, dan jaringan alumni. Ada tiga kategori seleksi.', en: 'Education funds (living allowance and tuition aid), orientation program and alumni network. Three categories: financial, academic, non-academic.' },
    status: { id: 'Pendaftaran 3 Agustus - 30 September 2026 (sudah berakhir)', en: 'Applications 3 August - 30 September 2026 (closed)' },
  },
  {
    name: 'SMA Kemala Taruna Bhayangkara (beasiswa penuh Polri)', url: 'https://kemalatarunabhayangkara.sch.id/', group: 'siswa', state: 'closed',
    level: { id: 'Usia belum 17 tahun pada 1 Juli 2027; nilai Matematika, IPA, Inggris minimal 80', en: 'Under 17 on 1 July 2027; at least 80 in Maths, Science and English' },
    summary: { id: 'SMA berasrama berkurikulum nasional dan IB; biaya pendidikan ditanggung penuh Polri selama tiga tahun (TA 2027/2028).', en: 'Boarding school with national and IB curricula; Polri covers all educational expenses for three years (2027/2028 intake).' },
    status: { id: 'Penerimaan TA 2027/2028 sudah ditutup', en: 'Admission for the 2027/2028 intake has closed' },
  },
  {
    name: 'KIP Kuliah (Kemdiktisaintek)', url: 'https://kip-kuliah.kemdiktisaintek.go.id/', group: 'siswa', state: 'closed',
    level: { id: 'Calon mahasiswa (lulusan SMA/SMK)', en: 'Prospective university students (SMA/SMK leavers)' },
    summary: { id: 'Memberi akses ke pendidikan tinggi bagi siswa di seluruh Indonesia melalui jalur SNBP, UTBK-SNBT, dan seleksi mandiri PTN/PTS.', en: 'Gives students across Indonesia access to higher education through SNBP, UTBK-SNBT, and independent PTN and PTS selection.' },
    status: { id: 'Pendaftaran akun 2026 ditutup 21 Desember 2026; jadwal 2027 belum tertulis.', en: '2026 account registration closed 21 December 2026; 2027 dates not stated.' },
  },
  {
    name: 'Beasiswa Unggulan (Kemendikdasmen)', url: 'https://beasiswaunggulan.kemendikdasmen.go.id/', group: 'mahasiswa', state: 'closed',
    level: { id: 'Jenjang S1, S2, dan S3', en: 'S1, S2 and S3 levels' },
    summary: { id: 'Pemberian biaya pendidikan oleh pemerintah bagi putra-putri terbaik bangsa di perguruan tinggi dalam atau luar negeri.', en: 'Government-funded education costs for outstanding Indonesians at universities in Indonesia or abroad.' },
    status: { id: 'Jadwal 2026: pendaftaran 20-24 Agustus 2026 (sudah berakhir); jadwal 2027 belum tertulis.', en: '2026 schedule: applications 20-24 August 2026 (closed); 2027 dates not stated.' },
  },
  {
    name: 'Beasiswa Pertamina Sobat Bumi (Pertamina Foundation)', url: 'https://www.pertaminafoundation.org/', group: 'siswa', state: 'closed',
    level: { id: 'Putra-putri terbaik Indonesia berprestasi akademik dan non-akademik', en: 'Outstanding Indonesians with academic and non-academic achievements' },
    summary: { id: 'Beasiswa Pertamina Foundation untuk putra-putri terbaik Indonesia yang berprestasi di bidang akademik dan non-akademik.', en: 'Pertamina Foundation scholarship for outstanding Indonesians with academic and non-academic achievements.' },
    status: { id: 'Pendaftaran 1 - 31 Mei 2026 (sudah ditutup); penerima 2026 sudah diumumkan.', en: 'Applications 1 - 31 May 2026 (closed); 2026 recipients announced.' },
  },
];

export const BEASISWA_UI = {
  heading: { id: 'Info Beasiswa', en: 'Scholarship info' } as T,
  official: { id: 'Situs resmi →', en: 'Official site →' } as T,
  seeAll: { id: 'Lihat semua beasiswa →', en: 'See all scholarships →' } as T,
  open: { id: 'Dibuka', en: 'Open' } as T,
  closed: { id: 'Ditutup', en: 'Closed' } as T,
  note: { id: 'Dirangkum dari situs resmi penyedia, diperiksa 31 Desember 2026 (sebagian situs tidak dapat dibaca ulang; teks sebelumnya dipertahankan). Syarat dan jadwal dapat berubah; selalu cek situs resminya.', en: 'Summarised from each provider’s official site, checked 31 December 2026 (some sites could not be re-read; earlier text kept). Terms and dates may change; always check the official site.' } as T,
  pageTitle: { id: 'Info Beasiswa SMA dan Kuliah: Ringkasan dari Situs Resmi', en: 'Scholarships for SMA and University: Summaries from Official Sites' } as T,
  pageDesc: { id: 'Ringkasan beasiswa untuk siswa SMA/SMK dan mahasiswa (PIP, KIP Kuliah, Garuda, Djarum, TELADAN, BCA), dengan tautan ke situs resmi penyedia dan status pendaftaran.', en: 'Scholarship summaries for SMA/SMK students and university students (PIP, KIP Kuliah, Garuda, Djarum, TELADAN, BCA), with links to each provider’s official site and registration status.' } as T,
  groupSiswa: { id: 'Untuk siswa SMA/SMK dan calon mahasiswa', en: 'For SMA/SMK students and prospective university students' } as T,
  groupMahasiswa: { id: 'Untuk mahasiswa', en: 'For university students' } as T,
  intro: { id: 'Setiap ringkasan ditulis dari halaman resmi penyedia beasiswa. Kami tidak menyalin angka dari media atau agregator; jika nominal atau jadwal tidak tertulis di halaman resmi, kami menyatakannya demikian.', en: 'Each summary is written from the scholarship provider’s own page. We do not copy figures from media or aggregators; if an amount or date is not on the official page, we say so.' } as T,
  home: { id: 'Beranda', en: 'Home' } as T,
};
