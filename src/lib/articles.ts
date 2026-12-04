/**
 * Original explanatory articles (ID + EN). Every concrete figure or example below is taken from fee schedules already
 * published on the site (each school page lists its source and year); nothing here is invented. Inline markup:
 * **bold** and [text](/path). Update `updated` when an article is revised.
 */
import type { Lang } from './i18n';
export type T = Record<Lang, string>;
export type Block =
  | { k: 'h2'; t: T }
  | { k: 'p'; t: T }
  | { k: 'note'; t: T }
  | { k: 'ul' | 'ol'; items: T[] }
  | { k: 'faq'; items: { q: T; a: T }[] }
  | { k: 'data' };
export type Article = { slug: string; title: T; description: T; updated: string; blocks: Block[] };

export const ARTICLES_UPDATED = '2026-12-04';

export function inline(s: string) {
  return s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;')
    .replace(/\*\*(.+?)\*\*/g, '<strong>$1</strong>')
    .replace(/\[([^\]]+)\]\(([^)]+)\)/g, '<a href="$2">$1</a>');
}
const t = (id: string, en: string): T => ({ id, en });

export const ARTICLES: Article[] = [
  {
    slug: 'cara-membaca-rincian-biaya-sekolah-swasta',
    updated: ARTICLES_UPDATED,
    title: t('Cara Membaca Rincian Biaya Sekolah Swasta: Uang Pangkal, DPP, SPP, dan Biaya Lain', 'How to Read a Private School Fee Schedule: Entry Fee, DPP, Tuition and Other Charges'),
    description: t('Arti uang pangkal, DPP, SPP, dan biaya lain di sekolah swasta, mengapa angka antar sekolah sulit dibandingkan, dan apa yang perlu diminta tertulis sebelum membayar.', 'What entry fee, DPP, tuition and other charges mean at Indonesian private schools, why figures are hard to compare, and what to get in writing before paying.'),
    blocks: [
      { k: 'p', t: t('Rincian biaya sekolah swasta sering terlihat mirip antar sekolah, tetapi isinya bisa sangat berbeda. Dua sekolah yang sama-sama menulis "uang pangkal" belum tentu menghitung hal yang sama. Panduan ini menjelaskan istilah yang paling sering muncul, memakai contoh dari rincian resmi sekolah yang ada di uangpangkal.com, dan memberi daftar hal yang sebaiknya diminta tertulis sebelum Anda membayar.', 'Private school fee schedules often look alike, but what is inside can differ a lot. Two schools that both print "entry fee" do not necessarily count the same things. This guide explains the terms you will meet most often, uses examples from official fee schedules already published on uangpangkal.com, and lists what to get in writing before you pay.') },
      { k: 'h2', t: t('Istilah yang sering membingungkan', 'Terms that cause confusion') },
      { k: 'ul', items: [
        t('**Biaya pendaftaran atau formulir.** Dibayar saat mendaftar dan umumnya tidak dikembalikan jika anak tidak jadi masuk. Contoh: [Sekolah Pelita Harapan Lippo Village](/sekolah/sekolah-pelita-harapan-lippo-village/) (2026/2027) menyebut biaya aplikasinya tidak dapat dikembalikan.', '**Registration or form fee.** Paid when you apply and usually not refunded if the child does not enrol. Example: [Sekolah Pelita Harapan Lippo Village](/en/school/sekolah-pelita-harapan-lippo-village/) (2026/2027) states that its application fee is non-refundable.'),
        t('**Uang pangkal, uang gedung, dana pengembangan (DPP), infak pembangunan, uang sarana.** Semuanya biaya untuk fasilitas sekolah. Di banyak sekolah dibayar sekali saat masuk, tetapi tidak semua: SPH Lippo Village (2026/2027) menyebut DPP sebagai biaya tahunan, dengan diskon bila dibayar di muka sampai enam tahun.', '**Entry fee, building fee, development fund (DPP), construction donation, facilities fee.** All of these fund school facilities. Many schools charge them once on entry, but not all: SPH Lippo Village (2026/2027) describes its DPP as an annual fee, with discounts when paid up front for up to six years.'),
        t('**SPP, uang sekolah, sumbangan pembinaan pendidikan.** Biaya operasional rutin. Periodenya berbeda-beda: bulanan di sebagian besar sekolah, tetapi ada yang menetapkan per tahun (SPH Lippo Village) atau per term ([HighScope Indonesia Palembang](/sekolah/highscope-indonesia-palembang/), 2026/2027, untuk jenjang TK).', '**Tuition (SPP), school fee, education contribution.** The routine running cost. The period varies: monthly at most schools, but some charge per year (SPH Lippo Village) or per term ([HighScope Indonesia Palembang](/en/school/highscope-indonesia-palembang/), 2026/2027, for kindergarten).'),
        t('**Biaya lain.** Seragam, buku paket, kegiatan tahunan, asuransi, iuran komite atau BP3. [SD Dian Didaktika Cinere](/sekolah/sd-dian-didaktika-cinere/) (2027/2028) merinci semuanya satu per satu, sehingga mudah dihitung.', '**Other charges.** Uniforms, textbooks, annual activities, insurance, committee or BP3 contributions. [SD Dian Didaktika Cinere](/en/school/sd-dian-didaktika-cinere/) (2027/2028) itemises every one of them, which makes the total easy to work out.'),
        t('**Total biaya masuk awal.** Sebagian sekolah mengumumkan satu angka gabungan. [Assunnah Cirebon](/sekolah/assunnah-cirebon/) (2027/2028) mencantumkan "Total Biaya Masuk Awal" yang sudah memuat uang pangkal, infak bangunan, SPP perdana, iuran komite, seragam, buku, foto, dan peralatan makan.', '**Total initial payment.** Some schools publish one combined figure. [Assunnah Cirebon](/en/school/assunnah-cirebon/) (2027/2028) lists a "Total Biaya Masuk Awal" that already includes the entry fee, building contribution, first month of tuition, committee fee, uniforms, books, photos and eating utensils.'),
      ] },
      { k: 'h2', t: t('Mengapa dua angka "uang pangkal" tidak bisa dibandingkan begitu saja', 'Why two "entry fee" figures cannot simply be compared') },
      { k: 'p', t: t('Di [Perguruan Islam Al-Ulum Terpadu Medan](/sekolah/perguruan-islam-al-ulum-terpadu-medan/) (2027/2028), angka "Biaya SPMB" ternyata bagian dari total yang juga memuat biaya pendaftaran dan satu bulan SPP. Di Assunnah Cirebon, angka masuk awal sudah menyertakan seragam dan buku. Jika Anda membandingkan angka itu dengan "uang pangkal" sekolah lain yang hanya berisi biaya gedung, selisihnya akan terlihat jauh lebih besar atau lebih kecil dari yang sebenarnya. Bandingkan komponen demi komponen, bukan total yang namanya mirip.', 'At [Perguruan Islam Al-Ulum Terpadu Medan](/en/school/perguruan-islam-al-ulum-terpadu-medan/) (2027/2028), the "SPMB fee" turns out to be one part of a total that also includes the registration fee and one month of tuition. At Assunnah Cirebon, the initial payment already includes uniforms and books. If you compare that figure with another school\'s "entry fee" that covers the building fee only, the gap will look much bigger or smaller than it really is. Compare component by component, not totals that merely have similar names.') },
      { k: 'h2', t: t('Lima hal yang sebaiknya diminta tertulis dari sekolah', 'Five things to get in writing from the school') },
      { k: 'ol', items: [
        t('Rincian semua komponen beserta periodenya (sekali bayar, bulanan, tahunan, per term).', 'A breakdown of every component and its period (one-off, monthly, yearly, per term).'),
        t('Apakah uang pangkal atau DPP dibayar sekali atau setiap tahun.', 'Whether the entry fee or DPP is paid once or every year.'),
        t('Kebijakan pengembalian dana bila anak mundur. Contoh: lembar biaya TA 2024/2025 [SD Integral Luqman Al-Hakim Jember](/sekolah/sd-integral-luqman-al-hakim-jember/) (data lama) menyebut semua biaya dikembalikan kecuali pendaftaran, seragam, dan uang gedung (uang gedung dikembalikan 50% dengan syarat semua pembayaran sudah lunas).', 'The refund policy if the child withdraws. Example: the 2024/2025 fee sheet of [SD Integral Luqman Al-Hakim Jember](/en/school/sd-integral-luqman-al-hakim-jember/) (older data) says everything is refunded except registration, uniforms and the building fee (the building fee is refunded at 50% if all payments are settled).'),
        t('Potongan yang tersedia: early bird, gelombang pendaftaran, saudara kandung, atau peserta dari TK internal. Unit-unit [Yayasan Pendidikan Harapan Medan](/sekolah/sd-harapan-1-medan/) (2026/2027), misalnya, mencantumkan diskon uang pangkal 50% untuk pendaftaran 17 November 2025 sampai 28 Februari 2026.', 'Which discounts apply: early bird, registration wave, siblings, or pupils from the in-house kindergarten. The units of [Yayasan Pendidikan Harapan Medan](/en/school/sd-harapan-1-medan/) (2026/2027), for example, list a 50% entry-fee discount for registration from 17 November 2025 to 28 February 2026.'),
        t('Rencana penyesuaian SPP dan biaya di tahun berikutnya, serta hal-hal di luar rincian seperti antar-jemput, makan, dan kegiatan.', 'Plans for adjusting tuition and fees in later years, and anything outside the schedule such as transport, meals and activities.'),
      ] },
      { k: 'h2', t: t('Selalu cek tahun ajaran dan sumbernya', 'Always check the academic year and the source') },
      { k: 'p', t: t('Biaya berubah hampir setiap tahun ajaran. Karena itu setiap angka di uangpangkal.com memuat tahun ajaran, sumber, dan tanggal pengecekan. Cara kami mengumpulkan dan memverifikasinya dijelaskan di [artikel metodologi](/panduan/cara-kami-mengumpulkan-dan-memverifikasi-data/).', 'Fees change almost every academic year. That is why every figure on uangpangkal.com shows its academic year, source and the date it was checked. How we collect and verify them is explained in the [methodology article](/en/guide/cara-kami-mengumpulkan-dan-memverifikasi-data/).') },
      { k: 'faq', items: [
        { q: t('Apakah uang pangkal selalu dibayar sekali?', 'Is the entry fee always paid once?'), a: t('Tidak selalu. Banyak sekolah memungutnya sekali saat masuk, tetapi ada yang menetapkan dana pengembangan sebagai biaya tahunan, seperti SPH Lippo Village (2026/2027). Tanyakan dan minta tertulis.', 'Not always. Many schools charge it once on entry, but some set the development fund as an annual fee, such as SPH Lippo Village (2026/2027). Ask, and get it in writing.') },
        { q: t('Mengapa angka antar sekolah sulit dibandingkan?', 'Why are figures hard to compare between schools?'), a: t('Karena komponen dalam satu angka berbeda: ada yang sudah memuat seragam, buku, atau SPP pertama, ada yang hanya biaya gedung. Bandingkan komponen demi komponen.', 'Because the components inside one figure differ: some already include uniforms, books or the first month of tuition, others cover the building fee only. Compare component by component.') },
        { q: t('Berapa lama angka di situs ini berlaku?', 'How long are the figures on this site valid?'), a: t('Biaya berubah hampir setiap tahun ajaran. Lihat tahun ajaran, sumber, dan tanggal cek di setiap halaman sekolah, dan konfirmasikan ke sekolah.', 'Fees change almost every academic year. See the academic year, source and check date on each school page, and confirm with the school.') },
      ] },
      { k: 'note', t: t('Angka di situs ini adalah rujukan, bukan penawaran resmi. Konfirmasikan selalu ke sekolah sebelum membayar.', 'Figures on this site are a reference, not an official offer. Always confirm with the school before you pay.') },
    ],
  },
  {
    slug: 'panduan-spmb-sekolah-swasta-2027-2028',
    updated: ARTICLES_UPDATED,
    title: t('Panduan SPMB Sekolah Swasta 2027/2028: Dari Mendaftar sampai Daftar Ulang', 'Private School Admissions 2027/2028: From Applying to Re-registration'),
    description: t('Langkah umum penerimaan murid baru di sekolah swasta, dokumen yang biasa diminta, jenis seleksi, dan kesalahan yang sebaiknya dihindari, dengan contoh dari sekolah nyata.', 'The usual steps of admission at private schools, typical documents, kinds of selection, and mistakes to avoid, with examples from real schools.'),
    blocks: [
      { k: 'p', t: t('Pemerintah memakai istilah SPMB (Sistem Penerimaan Murid Baru) untuk penerimaan murid, sementara banyak sekolah swasta masih menyebutnya PPDB atau PSB. Sekolah swasta umumnya menetapkan jadwal, syarat, dan seleksinya sendiri, jadi tidak ada satu kalender yang berlaku untuk semuanya. Panduan ini merangkum pola umum yang terlihat pada rincian pendaftaran sekolah yang kami kumpulkan.', 'The government uses the term SPMB (Sistem Penerimaan Murid Baru) for admissions, while many private schools still say PPDB or PSB. Private schools generally set their own schedule, requirements and selection, so there is no single calendar for all of them. This guide summarises the common pattern seen in the admission information of the schools we have collected.') },
      { k: 'h2', t: t('1. Mulai lebih awal dari yang Anda kira', '1. Start earlier than you think') },
      { k: 'p', t: t('Banyak sekolah membuka pendaftaran berbulan-bulan sebelum tahun ajaran dimulai. Pendaftaran tahun ajaran 2027/2028 di [Perguruan Islam Al-Ulum Terpadu Medan](/sekolah/perguruan-islam-al-ulum-terpadu-medan/), misalnya, dibuka pada 2 November 2026 dan berlangsung sampai Juli 2027. Sekolah juga sering memberi potongan untuk gelombang awal atau early bird, jadi mendaftar lebih dulu bisa menurunkan biaya.', 'Many schools open registration months before the school year starts. Registration for 2027/2028 at [Perguruan Islam Al-Ulum Terpadu Medan](/en/school/perguruan-islam-al-ulum-terpadu-medan/), for example, opened on 2 November 2026 and runs until July 2027. Schools also often discount early waves or early-bird registration, so applying first can lower the cost.') },
      { k: 'h2', t: t('2. Langkah yang biasa ditempuh', '2. The usual steps') },
      { k: 'ol', items: [
        t('Cari informasi resmi: situs atau akun resmi sekolah, bukan hanya unggahan pihak ketiga.', 'Find the official information: the school\'s own website or account, not only third-party posts.'),
        t('Isi formulir dan bayar biaya pendaftaran. Beberapa sekolah, seperti [Assunnah Cirebon](/sekolah/assunnah-cirebon/) (2027/2028), meminta pembayaran lewat transfer ke rekening resmi yayasan dengan kode bayar.', 'Fill in the form and pay the registration fee. Some schools, such as [Assunnah Cirebon](/en/school/assunnah-cirebon/) (2027/2028), ask for a transfer to the foundation\'s official account using a payment code.'),
        t('Unggah atau serahkan dokumen persyaratan.', 'Upload or hand in the required documents.'),
        t('Ikuti seleksi: observasi, tes, atau wawancara.', 'Take part in the selection: observation, test or interview.'),
        t('Tunggu pengumuman, lalu lakukan daftar ulang dan pembayaran biaya masuk.', 'Wait for the announcement, then re-register and pay the entry costs.'),
        t('Lengkapi seragam, buku, dan perlengkapan sebelum hari pertama masuk.', 'Complete uniforms, books and supplies before the first day.'),
      ] },
      { k: 'h2', t: t('3. Dokumen yang biasa diminta', '3. Documents usually requested') },
      { k: 'p', t: t('Persyaratan berbeda antar sekolah, tetapi pola yang sering muncul adalah fotokopi akta kelahiran, kartu keluarga, KTP orang tua, pas foto calon siswa, dan ijazah atau surat keterangan dari sekolah sebelumnya untuk jenjang lanjutan. [Yayasan Pendidikan Harapan Medan](/sekolah/sd-harapan-1-medan/) (2026/2027) dan [SD Integral Luqman Al-Hakim Jember](/sekolah/sd-integral-luqman-al-hakim-jember/) (lembar TA 2024/2025, data lama), misalnya, mencantumkan akta kelahiran, kartu keluarga, dan KTP orang tua. Selalu periksa daftar resmi dari sekolah yang Anda tuju.', 'Requirements differ between schools, but a common pattern is a copy of the birth certificate, family card, parents\' ID cards, a photo of the applicant, and a diploma or certificate from the previous school for higher levels. [Yayasan Pendidikan Harapan Medan](/en/school/sd-harapan-1-medan/) (2026/2027) and [SD Integral Luqman Al-Hakim Jember](/en/school/sd-integral-luqman-al-hakim-jember/) (2024/2025 sheet, older data), for example, list the birth certificate, family card and parents\' ID. Always check the official list of the school you are applying to.') },
      { k: 'h2', t: t('4. Jenis seleksi', '4. Kinds of selection') },
      { k: 'ul', items: [
        t('Pola yang sering ditemui (tidak selalu berlaku): jenjang TK dan SD memakai observasi atau pemetaan kemampuan dasar.', 'A pattern often seen (not universal): kindergarten and primary levels use observation or a basic readiness check.'),
        t('Jenjang SMP dan SMA sering memakai tes akademik dan wawancara. Di sekolah berbasis agama, tes bacaan Al-Qur\'an juga bisa menjadi bagian seleksi (contoh: [Assunnah Cirebon](/sekolah/assunnah-cirebon/) untuk MTs dan MA, 2027/2028).', 'Lower and upper secondary levels often use an academic test and an interview. At faith-based schools a Qur\'an reading test can also be part of the selection (example: [Assunnah Cirebon](/en/school/assunnah-cirebon/) for MTs and MA, 2027/2028).'),
      ] },
      { k: 'h2', t: t('5. Hati-hati pada hal berikut', '5. Watch out for these') },
      { k: 'ul', items: [
        t('Membayar sebelum menerima rincian biaya tertulis, atau membayar ke rekening yang bukan atas nama yayasan atau sekolah.', 'Paying before you receive a written fee schedule, or paying to an account that is not in the name of the foundation or the school.'),
        t('Aturan pengembalian dana bila anak mundur, termasuk batas tanggalnya. Sebagian sekolah mengecualikan biaya tertentu dari pengembalian, misalnya lembar biaya TA 2024/2025 SD Integral Luqman Al-Hakim Jember (data lama): pendaftaran, seragam, dan uang gedung.', 'Refund rules if the child withdraws, including their deadlines. Some schools exclude certain fees from refunds, for example the 2024/2025 fee sheet of SD Integral Luqman Al-Hakim Jember (older data): registration, uniforms and the building fee.'),
        t('Mengandalkan angka dari tahun ajaran lama. Cek tahun ajaran pada setiap rincian biaya.', 'Relying on figures from an older academic year. Check the academic year on every fee schedule.'),
      ] },
      { k: 'h2', t: t('Mencari bantuan biaya', 'Looking for financial help') },
      { k: 'p', t: t('Beberapa program membantu biaya sekolah. Lihat ringkasan beasiswa dari situs resmi penyedianya di halaman [Info Beasiswa](/beasiswa/), dan penjelasan rencana sekolah swasta gratis di [panduan khusus](/panduan/sekolah-swasta-gratis-2027/).', 'Several programmes help with school costs. See scholarship summaries from the providers\' official sites on the [scholarship page](/en/scholarships/), and an explanation of the free private school plan in the [dedicated guide](/en/guide/free-private-schools-2027/).') },
      { k: 'faq', items: [
        { q: t('Kapan sebaiknya mulai mendaftar?', 'When should we start applying?'), a: t('Sebagian sekolah membuka pendaftaran berbulan-bulan sebelum tahun ajaran, misalnya Al-Ulum Terpadu Medan yang membuka pendaftaran 2027/2028 pada 2 November 2026. Cek jadwal resmi sekolah yang Anda tuju.', 'Some schools open registration months before the school year, for example Al-Ulum Terpadu Medan, which opened 2027/2028 registration on 2 November 2026. Check the official schedule of the school you are targeting.') },
        { q: t('Apakah SPMB berlaku untuk sekolah swasta?', 'Does SPMB apply to private schools?'), a: t('Sekolah swasta umumnya menetapkan jadwal, syarat, dan seleksinya sendiri. Banyak yang masih memakai istilah PPDB atau PSB. Ikuti pengumuman resmi sekolahnya.', 'Private schools generally set their own schedule, requirements and selection, and many still use the terms PPDB or PSB. Follow the school\'s official announcements.') },
        { q: t('Apakah biaya pendaftaran bisa dikembalikan?', 'Can the registration fee be refunded?'), a: t('Umumnya tidak, tetapi aturannya berbeda antar sekolah. Tanyakan kebijakan pengembalian tertulis sebelum membayar.', 'Generally not, but rules differ between schools. Ask for the written refund policy before paying.') },
      ] },
      { k: 'note', t: t('Jadwal dan syarat dapat berubah. Informasi di sini bersifat umum; ikuti selalu pengumuman resmi sekolah.', 'Schedules and requirements may change. The information here is general; always follow the school\'s official announcements.') },
    ],
  },
  {
    slug: 'checklist-memilih-sekolah-swasta-sesuai-anggaran',
    updated: ARTICLES_UPDATED,
    title: t('Checklist Memilih Sekolah Swasta Sesuai Anggaran', 'A Checklist for Choosing a Private School Within Your Budget'),
    description: t('Cara menghitung biaya tahun pertama, contoh hitungan dari rincian resmi sekolah, dan daftar pertanyaan saat mengunjungi sekolah.', 'How to work out the first-year cost, worked examples from official fee schedules, and questions to ask when you visit a school.'),
    blocks: [
      { k: 'p', t: t('Biaya masuk yang tertulis besar seringkali baru sebagian dari pengeluaran tahun pertama. Checklist ini membantu Anda menghitung kebutuhan sebenarnya dan membandingkan sekolah dengan adil.', 'The entry cost printed in big numbers is often only part of the first-year spending. This checklist helps you work out the real need and compare schools fairly.') },
      { k: 'h2', t: t('1. Hitung biaya tahun pertama', '1. Work out the first-year cost') },
      { k: 'p', t: t('Rumus sederhananya: **biaya pendaftaran + uang pangkal atau DPP + seragam dan buku + kegiatan + (SPP x jumlah bulan) + iuran lain**. Jika rincian sekolah sudah memuat satu angka "total biaya masuk awal", periksa apa saja yang sudah termasuk di dalamnya supaya tidak terhitung dua kali.', 'The simple formula: **registration fee + entry fee or DPP + uniforms and books + activities + (tuition x number of months) + other contributions**. If the school already publishes a single "total initial payment", check what it includes so nothing is counted twice.') },
      { k: 'h2', t: t('2. Contoh hitungan dari rincian resmi', '2. Worked examples from official schedules') },
      { k: 'p', t: t('**SD Dian Didaktika Cinere, 2027/2028, Form A.** Total pembayaran awal Rp40.220.000 sudah memuat biaya pendaftaran (Rp550.000), satu bulan SPP (Rp2.800.000), dan iuran BP3 (Rp20.000). Sebelas bulan berikutnya masing-masing Rp2.820.000, jadi sekitar Rp31.020.000. Perkiraan biaya tahun pertama: **Rp71.240.000**. [Lihat rinciannya](/sekolah/sd-dian-didaktika-cinere/).', '**SD Dian Didaktika Cinere, 2027/2028, Form A.** The initial payment of Rp40,220,000 already includes the registration fee (Rp550,000), one month of tuition (Rp2,800,000) and the BP3 contribution (Rp20,000). The next eleven months are Rp2,820,000 each, about Rp31,020,000. Estimated first-year cost: **Rp71,240,000**. [See the details](/en/school/sd-dian-didaktika-cinere/).') },
      { k: 'p', t: t('**Assunnah Cirebon, SDIT full day, 2027/2028.** Biaya pendaftaran Rp500.000 ditambah total biaya masuk awal Rp17.050.000, yang sudah memuat SPP perdana (Rp1.050.000). Sebelas bulan berikutnya Rp1.050.000 per bulan, sekitar Rp11.550.000. Perkiraan biaya tahun pertama: **Rp29.100.000**. [Lihat rinciannya](/sekolah/assunnah-cirebon/).', '**Assunnah Cirebon, SDIT full day, 2027/2028.** The registration fee of Rp500,000 plus the total initial payment of Rp17,050,000, which already includes the first month of tuition (Rp1,050,000). The next eleven months are Rp1,050,000 each, about Rp11,550,000. Estimated first-year cost: **Rp29,100,000**. [See the details](/en/school/assunnah-cirebon/).') },
      { k: 'note', t: t('Kedua hitungan ini ilustrasi dari rincian yang dipublikasikan sekolah. Belum termasuk kenaikan biaya, antar-jemput, makan, dan pengeluaran lain di luar rincian.', 'Both calculations are illustrations from the fee schedules the schools published. They exclude fee increases, transport, meals and any spending outside the schedule.') },
      { k: 'h2', t: t('3. Pertanyaan saat mengunjungi sekolah', '3. Questions to ask when you visit') },
      { k: 'ul', items: [
        t('Mohon rincian biaya tertulis untuk tahun ajaran ini, lengkap dengan periode pembayarannya.', 'Please give us the written fee schedule for this academic year, with payment periods.'),
        t('Apa saja yang sudah termasuk dalam SPP (buku, makan, kegiatan, antar-jemput)?', 'What does tuition already include (books, meals, activities, transport)?'),
        t('Apakah uang pangkal atau DPP sekali bayar atau tahunan, dan bisakah dicicil?', 'Is the entry fee or DPP one-off or annual, and can it be paid in instalments?'),
        t('Bagaimana kebijakan pengembalian dana bila kami mundur, dan sampai tanggal berapa?', 'What is the refund policy if we withdraw, and until what date?'),
        t('Potongan apa yang tersedia (early bird, saudara kandung, internal)?', 'Which discounts are available (early bird, siblings, in-house)?'),
        t('Seberapa sering dan seberapa besar biaya biasanya naik?', 'How often and by how much do fees usually rise?'),
      ] },
      { k: 'h2', t: t('4. Pertimbangan di luar biaya', '4. Beyond cost') },
      { k: 'p', t: t('Jarak dan waktu tempuh, kurikulum, bahasa pengantar, jumlah murid per kelas, dan kesesuaian nilai-nilai sekolah dengan keluarga Anda sama pentingnya dengan angka. Sekolah yang lebih murah tetapi terlalu jauh bisa memakan biaya transport dan waktu yang besar.', 'Distance and travel time, curriculum, language of instruction, class size and how well the school\'s values fit your family matter as much as the numbers. A cheaper school that is too far away can cost a lot in transport and time.') },
      { k: 'h2', t: t('5. Cari bantuan bila perlu', '5. Look for help if needed') },
      { k: 'p', t: t('Lihat [Info Beasiswa](/beasiswa/) untuk program yang informasinya kami rangkum dari situs resmi penyedianya.', 'See [Scholarship info](/en/scholarships/) for programmes we summarise from their providers\' official sites.') },
      { k: 'faq', items: [
        { q: t('Apakah SPP sudah termasuk buku dan seragam?', 'Does tuition already include books and uniforms?'), a: t('Tergantung sekolah. Ada yang memuat buku dan seragam dalam total biaya masuk awal, ada yang memisahkannya. Minta rincian tertulis.', 'It depends on the school. Some include books and uniforms in the initial total, others list them separately. Ask for a written breakdown.') },
        { q: t('Berapa anggaran yang sebaiknya disiapkan?', 'How much budget should we prepare?'), a: t('Hitung biaya tahun pertama dengan rumus di atas, lalu tambahkan cadangan untuk kenaikan biaya, transport, dan makan.', 'Work out the first-year cost with the formula above, then add a buffer for fee increases, transport and meals.') },
        { q: t('Apakah ada bantuan biaya?', 'Is there financial help?'), a: t('Ada beberapa program; lihat halaman Info Beasiswa dan panduan sekolah swasta gratis 2027, dan tanyakan potongan di sekolah.', 'There are several programmes; see the scholarship page and the 2027 free private school guide, and ask the school about discounts.') },
      ] },
    ],
  },
  {
    slug: 'biaya-sekolah-swasta-per-wilayah',
    updated: ARTICLES_UPDATED,
    title: t('Biaya Sekolah Swasta per Wilayah: Apa yang Kami Temukan dari Data', 'Private School Fees by Area: What Our Data Shows'),
    description: t('Kisaran uang pangkal dan SPP SD, SMP, dan SMA swasta di setiap wilayah, dihitung langsung dari data yang kami kumpulkan, lengkap dengan catatan cara membacanya.', 'Ranges of entry fees and tuition for private primary, lower and upper secondary schools in each area, computed directly from the data we collect, with notes on how to read them.'),
    blocks: [
      { k: 'p', t: t('Tabel di bawah dihitung otomatis dari data biaya di uangpangkal.com setiap kali situs diperbarui. Kami memakai entri terbaru tiap sekolah untuk jenjang yang bersangkutan dan mengabaikan angka nol (program sekolah gratis). Setiap kisaran hanya ditampilkan bila minimal dua sekolah di wilayah itu memiliki angkanya.', 'The tables below are computed automatically from the fee data on uangpangkal.com every time the site is updated. We use each school\'s newest entry for the level and ignore zero amounts (free-school programmes). A range is shown only when at least two schools in the area have the figure.') },
      { k: 'data' },
      { k: 'h2', t: t('Cara membaca tabel ini', 'How to read these tables') },
      { k: 'ul', items: [
        t('**Tahun ajaran berbeda.** Sebagian angka dari 2027/2028, sebagian dari 2026/2027 atau lebih lama. Tahun ajaran dan sumber tiap angka ada di halaman sekolahnya.', '**Different academic years.** Some figures are for 2027/2028, others for 2026/2027 or older. The year and source of each figure are on the school\'s page.'),
        t('**Kisaran lebar adalah hal wajar.** Sekolah nasional, sekolah berbasis agama, dan sekolah internasional berada dalam satu tabel, sehingga batas atas biasanya jauh lebih tinggi daripada batas bawah.', '**Wide ranges are normal.** National, faith-based and international schools sit in the same table, so the upper end is usually far above the lower end.'),
        t('**SPP disetarakan per bulan.** Sekolah yang menetapkan SPP per tahun atau per semester dihitung ulang menjadi per bulan agar sebanding.', '**Tuition is converted to a monthly equivalent.** Schools that charge per year or per semester are recalculated per month so they are comparable.'),
        t('**Bukan peringkat kualitas.** Angka yang lebih tinggi tidak otomatis berarti sekolah lebih baik, dan sebaliknya.', '**Not a quality ranking.** A higher figure does not automatically mean a better school, or the other way round.'),
        t('**Isi "uang pangkal" berbeda.** Angka yang dipakai adalah uang pangkal sebagaimana dicatat di data; pada sebagian sekolah angka itu sudah memuat seragam, buku, atau SPP pertama.', '**What "entry fee" contains differs.** The figure used is the entry fee as recorded in the data; at some schools it already includes uniforms, books or the first month of tuition.'),
        t('**Cakupan data terbatas.** Tidak semua sekolah menerbitkan biayanya, dan data kami belum mencakup semua sekolah di tiap wilayah.', '**Limited coverage.** Not every school publishes its fees, and our data does not yet cover every school in each area.'),
      ] },
      { k: 'p', t: t('Untuk membandingkan sekolah tertentu, buka halaman wilayahnya dari beranda atau baca [cara membaca rincian biaya](/panduan/cara-membaca-rincian-biaya-sekolah-swasta/) agar angkanya tidak salah tafsir.', 'To compare specific schools, open the area page from the home page or read [how to read a fee schedule](/en/guide/cara-membaca-rincian-biaya-sekolah-swasta/) so the figures are not misread.') },
    ],
  },
  {
    slug: 'jenis-sekolah-swasta-dan-perbedaan-biaya',
    updated: ARTICLES_UPDATED,
    title: t('Jenis Sekolah Swasta di Indonesia dan Mengapa Biayanya Berbeda', 'Kinds of Private Schools in Indonesia and Why Their Fees Differ'),
    description: t('Perbedaan sekolah nasional, Islam terpadu, berbasis agama lain, internasional, dan berasrama, serta faktor yang membuat biaya sekolah berbeda jauh, dengan contoh dari data kami.', 'The differences between national, integrated Islamic, other faith-based, international and boarding schools, and the factors that make fees differ so much, with examples from our data.'),
    blocks: [
      { k: 'p', t: t('Sekolah swasta di Indonesia sangat beragam. Memahami jenisnya membantu Anda membaca mengapa SPP satu sekolah bisa ratusan ribu rupiah per bulan, sementara sekolah lain menetapkan ratusan juta rupiah per tahun. Contoh di bawah diambil dari rincian yang sudah dipublikasikan sekolah; tahun ajarannya berbeda-beda, jadi pakai sebagai ilustrasi, bukan perbandingan langsung.', 'Private schools in Indonesia are very diverse. Understanding the kinds helps explain why one school\'s tuition can be hundreds of thousands of rupiah a month while another charges hundreds of millions a year. The examples below come from fee schedules schools have published; the academic years differ, so use them as illustrations, not direct comparisons.') },
      { k: 'h2', t: t('Sekolah nasional dan nasional plus', 'National and "national plus" schools') },
      { k: 'p', t: t('Mengikuti kurikulum nasional, sebagian ditambah program atau bahasa tambahan. Rentang biayanya sangat lebar menurut lokasi dan fasilitas; lihat [tabel per wilayah](/panduan/biaya-sekolah-swasta-per-wilayah/) untuk gambaran dari data kami.', 'These follow the national curriculum, some adding extra programmes or languages. The fee range is very wide depending on location and facilities; see the [table by area](/en/guide/biaya-sekolah-swasta-per-wilayah/) for a picture from our data.') },
      { k: 'h2', t: t('Sekolah Islam terpadu dan pesantren', 'Integrated Islamic schools and pesantren') },
      { k: 'p', t: t('Menggabungkan kurikulum nasional dengan pelajaran keagamaan, dan sebagian menyediakan asrama. [Perguruan Islam Al-Ulum Terpadu Medan](/sekolah/perguruan-islam-al-ulum-terpadu-medan/) menetapkan SPP SD Rp700.000 per bulan dalam rincian 2027/2028. [Assunnah Cirebon](/sekolah/assunnah-cirebon/) (2027/2028) menyediakan program full day dan boarding: pada jenjang MTs, SPP full day Rp1.100.000 per bulan, sedangkan program boarding Rp1.900.000 per bulan.', 'These combine the national curriculum with religious subjects, and some offer boarding. [Perguruan Islam Al-Ulum Terpadu Medan](/en/school/perguruan-islam-al-ulum-terpadu-medan/) sets primary tuition at Rp700,000 a month in its 2027/2028 schedule. [Assunnah Cirebon](/en/school/assunnah-cirebon/) (2027/2028) offers full-day and boarding programmes: at MTs level, full-day tuition is Rp1,100,000 a month, while the boarding programme is Rp1,900,000 a month.') },
      { k: 'h2', t: t('Sekolah berbasis agama lain', 'Other faith-based schools') },
      { k: 'p', t: t('Sekolah Katolik, Kristen, Buddhis, dan Hindu biasanya dikelola yayasan keagamaan. Contoh di data kami: [SMA Katolik Budi Murni 2 Medan](/sekolah/sma-katolik-budi-murni-2-medan/) dan [Sekolah Maitreyawira Palembang](/sekolah/sekolah-maitreyawira-palembang/) (sekolah Buddhis). Besarnya biaya sangat bergantung pada yayasan dan kota.', 'Catholic, Christian, Buddhist and Hindu schools are usually run by religious foundations. Examples in our data: [SMA Katolik Budi Murni 2 Medan](/en/school/sma-katolik-budi-murni-2-medan/) and [Sekolah Maitreyawira Palembang](/en/school/sekolah-maitreyawira-palembang/) (a Buddhist school). Fee levels depend heavily on the foundation and the city.') },
      { k: 'h2', t: t('Sekolah internasional dan berkurikulum asing', 'International schools and schools with foreign curricula') },
      { k: 'p', t: t('Memakai kurikulum seperti IB atau Cambridge dan kerap berbahasa pengantar Inggris. [Sekolah Pelita Harapan Lippo Village](/sekolah/sekolah-pelita-harapan-lippo-village/) mencantumkan program IB (PYP, MYP, dan Diploma) dengan SPP per tahun pada 2026/2027: Rp229-239 juta untuk SD, Rp304 juta untuk SMP, dan Rp342-411 juta untuk SMA, ditambah DPP tahunan. Menurut pemberitaan PojokSatu (17 November 2026), sekolah berkurikulum tambahan seperti IB dan Cambridge berpotensi tidak termasuk program sekolah swasta gratis (lihat [panduan sekolah swasta gratis](/panduan/sekolah-swasta-gratis-2027/)).', 'These use curricula such as IB or Cambridge and often teach in English. [Sekolah Pelita Harapan Lippo Village](/en/school/sekolah-pelita-harapan-lippo-village/) lists IB programmes (PYP, MYP and Diploma) with yearly tuition for 2026/2027: Rp229-239 million for primary, Rp304 million for lower secondary and Rp342-411 million for upper secondary, plus an annual DPP. According to a PojokSatu report (17 November 2026), schools with extra curricula such as IB and Cambridge may fall outside the free private school programme (see the [free private school guide](/en/guide/free-private-schools-2027/)).') },
      { k: 'h2', t: t('Yang membuat biaya berbeda jauh', 'What makes fees differ so much') },
      { k: 'ul', items: [
        t('Lokasi dan harga tanah atau bangunan.', 'Location and the cost of land or buildings.'),
        t('Fasilitas, rasio guru dan murid, dan jumlah murid per kelas.', 'Facilities, teacher-to-student ratio and class size.'),
        t('Kurikulum dan program tambahan.', 'Curriculum and extra programmes.'),
        t('Layanan yang termasuk: makan, asrama, antar-jemput, buku.', 'Services included: meals, boarding, transport, books.'),
        t('Dukungan yayasan atau donatur, yang dapat menekan biaya di sebagian sekolah.', 'Support from the foundation or donors, which can keep fees lower at some schools.'),
      ] },
      { k: 'p', t: t('Setelah menentukan jenis sekolah yang cocok, lanjutkan dengan [checklist anggaran](/panduan/checklist-memilih-sekolah-swasta-sesuai-anggaran/).', 'Once you know which kind of school suits you, continue with the [budget checklist](/en/guide/checklist-memilih-sekolah-swasta-sesuai-anggaran/).') },
    ],
  },
  {
    slug: 'cara-kami-mengumpulkan-dan-memverifikasi-data',
    updated: ARTICLES_UPDATED,
    title: t('Cara Kami Mengumpulkan dan Memverifikasi Data Biaya Sekolah', 'How We Collect and Verify School Fee Data'),
    description: t('Sumber yang kami pakai, aturan yang kami pegang, cara kami menangani data yang meragukan, dan cara mengirim koreksi.', 'The sources we use, the rules we follow, how we handle doubtful data, and how to send a correction.'),
    blocks: [
      { k: 'p', t: t('uangpangkal.com mengumpulkan biaya masuk, SPP, dan prosedur pendaftaran sekolah swasta agar orang tua bisa membandingkan dengan lebih mudah. Halaman ini menjelaskan bagaimana data itu dikumpulkan dan dijaga mutunya.', 'uangpangkal.com collects the entry fees, tuition and admission procedures of private schools so parents can compare them more easily. This page explains how that data is collected and kept reliable.') },
      { k: 'h2', t: t('Sumber, dari yang paling kami utamakan', 'Sources, in order of preference') },
      { k: 'ol', items: [
        t('Halaman, dokumen, atau brosur resmi sekolah sendiri (situs SPMB/PPDB, PDF, atau akun resmi sekolah).', 'The school\'s own official pages, documents or brochures (admission website, PDF or official account).'),
        t('Daftar dari pemerintah daerah atau pemberitaan lokal, misalnya daftar sekolah mitra program sekolah gratis.', 'Lists from regional governments or local news, for example partner schools of free-school programmes.'),
        t('Daftar dari media dan portal orang tua, dengan tahun ajaran yang jelas. Bila sumber resmi tersedia, sumber resmi yang dipakai.', 'Lists from media and parenting portals, with a clear academic year. When an official source is available, the official one is used.'),
        t('Blog dan unggahan media sosial pihak ketiga hanya dipakai bila tidak ada sumber resmi, atau sebagai riwayat tahun lama, dengan label yang jelas di halaman sekolah dan anjuran untuk mengonfirmasi ke sekolah.', 'Blogs and third-party social media posts are used only when no official source exists, or as history for older years, with a clear label on the school page and a recommendation to confirm with the school.'),
      ] },
      { k: 'p', t: t('Kami tidak menyalin angka dari direktori sekolah komersial, dan kami tidak menembus situs yang memblokir akses otomatis.', 'We do not copy figures from commercial school directories, and we do not bypass sites that block automated access.') },
      { k: 'h2', t: t('Aturan yang kami pegang', 'Rules we follow') },
      { k: 'ul', items: [
        t('**Setiap angka punya sumber dan tahun ajaran.** Jika sumber tidak menyebut tahun, kami menandainya sebagai perkiraan dan menjelaskan alasannya di catatan.', '**Every figure has a source and an academic year.** If a source does not state the year, we mark it as an estimate and explain why in the note.'),
        t('**Tidak ada angka karangan.** Bila sekolah belum menerbitkan biaya, kami menuliskannya demikian.', '**No invented figures.** If a school has not published its fees, we say so.'),
        t('**Lokasi diperiksa dari halaman sumber.** Mesin pencari sering salah menempatkan sekolah di kota lain, jadi kota dan alamat dicocokkan dengan halaman sekolah itu sendiri.', '**Location is checked against the source page.** Search engines often put schools in the wrong city, so the city and address are matched with the school\'s own page.'),
        t('**Total dicocokkan.** Bila sumber merinci komponennya dan memuat total, kami memeriksa bahwa total itu sama dengan jumlah komponennya.', '**Totals are reconciled.** When a source itemises its components and lists a total, we check that the total equals the sum of the components.'),
        t('**Data lama tetap ditampilkan dengan label.** Entri lama tidak dihapus; kami menandainya sebagai data lama.', '**Older data stays, labelled.** Older entries are not deleted; they are marked as older data.'),
        t('**Catatan dua bahasa.** Hal yang perlu diketahui pembaca, seperti tingkatan harga, promo, dan kekeliruan penulisan di sumber, ditulis di catatan dalam bahasa Indonesia dan Inggris.', '**Bilingual notes.** Things readers should know, such as price tiers, promotions and typos in the source, are written in notes in Indonesian and English.'),
      ] },
      { k: 'h2', t: t('Ketika kami ragu', 'When we are unsure') },
      { k: 'p', t: t('Sumber yang tidak jelas asalnya, angka yang tampak salah label, dan situs berisi konten pengisi tidak kami pakai. Kadang kami menerima gambar rincian biaya yang diunggah pihak ketiga; bila dipakai, hal itu dicatat jelas di halaman sekolahnya beserta anjuran untuk mengonfirmasi ke sekolah.', 'Sources of unclear origin, figures that look mislabelled, and sites full of filler content are not used. Sometimes we receive fee images posted by third parties; when one is used, this is stated clearly on the school\'s page together with a recommendation to confirm with the school.') },
      { k: 'h2', t: t('Pembaruan dan koreksi', 'Updates and corrections') },
      { k: 'p', t: t('Data diperbarui secara berkala, dan sekolah dengan data paling lama diprioritaskan. Jika Anda orang tua atau pihak sekolah dan menemukan data yang salah atau usang, kirim koreksi beserta sumbernya lewat [formulir koreksi](/koreksi/).', 'Data is updated regularly, with the oldest data prioritised. If you are a parent or school representative and find wrong or outdated data, send a correction with its source through the [correction form](/en/correction/).') },
      { k: 'h2', t: t('Tentang iklan', 'About advertising') },
      { k: 'p', t: t('Situs ini didukung iklan. Iklan tidak memengaruhi angka biaya yang ditampilkan, dan angka itu ditulis sebagaimana tercantum di sumbernya.', 'This site is supported by advertising. Ads do not influence the fee figures shown, which are written as they appear in their sources.') },
      { k: 'note', t: t('Biaya berubah setiap tahun ajaran. Konfirmasikan selalu ke sekolah sebelum mendaftar atau membayar.', 'Fees change every academic year. Always confirm with the school before applying or paying.') },
    ],
  },
];
