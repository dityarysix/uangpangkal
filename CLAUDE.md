# CLAUDE.md — uangpangkal.com

Read this whole file before doing anything. It is the hand-over from the agent that built the site and
its data with the owner. Follow it exactly; when in doubt, choose the more careful option and ask the owner.

## 1. What this project is

**uangpangkal.com** is a bilingual (Indonesian/English), ad-funded website that compiles **private school
fees** (uang pangkal / entry fee, SPP / tuition, registration and other fees) and **admission procedures**
(SPMB/PPDB steps, documents, tests, dates) for Indonesian private schools (KB/TK up to SMA/SMK).

- Owner: "Adit" (GitHub `dityarysix`). Writes to you in English (sometimes Indonesian). Non-technical:
  give step-by-step guidance with exact menu names when they must act in a web UI (AdSense, Search Console,
  Hostinger, GitHub). Keep answers concise. **The owner wants to save usage** — avoid unnecessary tool calls,
  long outputs and re-reading big files.
- Repo: `dityarysix/uangpangkal` (branch `main`). Every push to `main` deploys to GitHub Pages.
- Domain `uangpangkal.com` is registered at **Hostinger** (DNS: four GitHub Pages A records + `www` CNAME to
  `dityarysix.github.io`; Hostinger's default nameservers stay as they are). HTTPS is enforced in GitHub Pages.
- Status (30 Nov 2026): **633 schools, 22 areas shown** (25 defined), AdSense **approved** (Nov 2026), Google Analytics live,
  Search Console verified with `https://uangpangkal.com/sitemap-index.xml` submitted.

## 2. Stack and repo map

Astro 7 static site, Node 22 (`.node-version`), no client framework.

```
src/content.config.ts      Zod schema for school JSON (build FAILS on any schema error)
src/content/schools/*.json One file per school; file name = slug = URL (/sekolah/<slug>/)
src/lib/areas.ts           AREAS (slug, name id/en, cities). City strings here are the ONLY valid `city` values
src/lib/i18n.ts            UI strings (t), CURRENT_YEAR, paths, rupiah/rupiahShort formatters
src/lib/config.ts          CORRECTION_ENDPOINT (Formspree), CONTACT_EMAIL, ADSENSE_CLIENT, GA_MEASUREMENT_ID
src/lib/schools.ts         allSchools() (throws on duplicate school NAMES), latestFees, minEntryFee, lowestTuition
src/layouts/Base.astro     <head> (SEO, hreflang, AdSense script, GA4 gtag), header nav, footer
src/views/*.astro          Home, AreaView, SchoolView, CorrectionView, PrivacyView, AboutView
src/pages/...              Thin route files: / , /wilayah/[area]/, /sekolah/[slug]/, /tentang/, /koreksi/,
                           /kebijakan-privasi/, and English /en/, /en/area/, /en/school/, /en/about/,
                           /en/correction/, /en/privacy/, plus 404
src/components/            SchoolCard.astro, AdSlot.astro (renders an AdSense unit only when given `slot`)
public/                    CNAME, ads.txt, robots.txt, favicon.svg, _headers
astro.config.mjs           site URL, @astrojs/sitemap, `redirects` for renamed/removed area URLs
scripts/seedlib.py         Helpers used by every seed script (see §4)
scripts/seed_*.py          One script per research batch; re-runnable; the record of where data came from
scripts/research/          html2text.py, feeblocks.py, tables.py, stats.py (see §6)
.github/workflows/deploy.yml  build + deploy to GitHub Pages on push to main
wrangler.jsonc             Kept only in case the owner ever moves to Cloudflare; unused
```

Commands: `npm ci` (first time), `npx astro build` (must pass before every commit). `npm run dev` for local preview.

## 3. Areas (src/lib/areas.ts)

20 areas: jakarta, tangerang-raya, depok-bogor-raya, bekasi-raya, serang-raya, bandung-raya, tasikmalaya-raya,
semarang-raya, surabaya-raya, malang-raya, yogyakarta-raya, solo-raya, medan-raya, pekanbaru-raya,
padang-raya, batam-raya, palembang-raya, bali, samarinda-raya, makassar-raya. Each lists its exact city
strings (e.g. 'Jakarta Selatan', 'Kota Bekasi', 'Kabupaten Bekasi', 'Surakarta (Solo)', 'Balikpapan',
'Kota Denpasar', 'Badung', 'Ogan Ilir', 'Bukittinggi'). Always open the file to copy a city string exactly.

- Owner decisions: area cards never say "dan sekitarnya"; Bandar Lampung Raya was **replaced by Bali**
  (redirect `/wilayah/bandar-lampung-raya` → `/wilayah/bali/` is in astro.config.mjs). Samarinda Raya
  includes Balikpapan, Bontang and Kutai Kartanegara.
- The home page shows only areas that have ≥1 school. Adding/renaming an area: edit areas.ts, add redirects
  for any changed slug, rebuild. Never remove a city that schools still use (build fails).

- Added 30 Nov 2026: Cirebon Raya, Jember Raya (have schools), and Manado Raya, Pontianak Raya, Jambi Raya (defined in areas.ts but
  EMPTY: area pages and home cards appear only once a school exists; private-school fees there are rarely published online — the owner
  may supply brochures/screenshots). Samarinda Raya is displayed as "Samarinda/Balikpapan Raya" (slug unchanged). The home hero says
  "22 kota besar": raise it (ask the owner first) when an empty area gets its first school.

## 4. Data model and how to add data

### Schema essentials (see src/content.config.ts)
School: `name` (unique across the site), `city` (from areas.ts), optional `district`, `address`, `npsn`,
`levels` (KB, TK, SD, SMP, SMA, SMK), `curriculum` (we use 'Nasional', 'Cambridge', 'IB', 'Internasional'),
`religion` (Umum, Islam, Kristen, Katolik, Buddha, Hindu), `website`, `phone`, `fees[]`, `admission[]`.

Fee entry: `level`, `academicYear` "YYYY/YYYY", optional `yearAssumed`, `registrationFee`,
`entryFee {min, max?}`, `tuition {amount, period: month|quarter|semester|year}`, `otherFees[{label{id,en}, amount}]`,
`notes{id,en}`, `source{title, url, published?}`, `checked` "YYYY-MM-DD". Amounts are integer rupiah.

Admission entry: `level?`, `academicYear`, `period{id,en}?`, `steps[{id,en}]`, `documents[{id,en}]`,
`test{id,en}?`, `notes{id,en}?`, `source`, `checked`.

### Always add data through a seed script using scripts/seedlib.py
- `upsert(slug, *, name, city, level, year, source, checked, district=, address=, website=, phone=, religion=,
  curriculum=, yearAssumed=, registrationFee=, entryFee=, tuition=, otherFees=, notes=)` — creates/merges the
  school file and adds the fee entry. An existing entry with the **same level + academicYear + source URL is
  replaced**; anything else is appended. Older entries are never deleted. School fields passed as `None`
  (district, address, website, phone, religion) are ignored, but **fee fields passed as `None` are written as
  `null` and break the build** — omit fee keys you don't have (e.g. `**({"registrationFee": x} if x else {})`).
- `ensure_school(slug, *, name, city, levels, **fields)` — school record without fees (admission-only schools).
- `add_admission(slug, entry)` — add/replace an admission entry (matched on level + year + source URL).
- Helpers: `L(id, en)`, `fee(label_id, label_en, amount)`, tuples `UNIFORM`, `BOOKS`, `ACTIVITY`.
- Write a NEW script per batch, e.g. `scripts/seed_monthly_2026_12.py`, with a module docstring listing every
  source (title, URL, publish date) and how the academic year was decided. Run it from `scripts/`
  (`cd scripts && python3 seed_x.py`). Never hand-edit JSON for new data; small fixes to an existing
  script + re-run are fine (scripts are idempotent).
- Pattern used in many scripts: a small local helper `s(slug, name, city, district, address, source, year, ...)`
  that appends a standard caution note to every entry from the same source. Copy that style.
- When adding to a school that already exists, reuse its slug and exact current `name` and `city`
  (read the JSON first, or look it up with grep). Check for duplicates before creating any new school:
  `grep -il "<keyword>" src/content/schools/*.json` and `python3 scripts/research/stats.py`.

### Slugs and names
- Slug: lowercase, hyphenated, include the place for anything that could be ambiguous
  (`sd-islam-al-azhar-35-surabaya`, `sdk-penabur-gading-serpong`).
- **Same-name/chain schools must include the location in the name**: "SD Islam Al-Azhar Bekasi",
  "Sekolah Dian Harapan Medan", "SMA Muhammadiyah 4 Depok". `allSchools()` throws on duplicate names.
- Multi-level schools (TK–SMA under one yayasan/campus) are ONE record with several fee entries/levels,
  unless they are clearly separate campuses with different addresses.

## 5. Data rules (the owner's requirements — non-negotiable)

1. **Every figure has a source and an academic year.** Show the year exactly as the source states it.
   If the source does not state it, infer from context/publish date, set `yearAssumed: true`, and say how
   in the notes (e.g. "published Oct 2023 → 2023/2024 (assumed)"). Prefer the newest year; the target is
   the coming year (currently **2027/2028**), otherwise 2026/2027 or older — older data is allowed but
   must be labelled.
2. **Estimates and ranges are fine** (use entryFee min/max, notes for details) but must keep year + source.
   Never invent or "estimate" a number that is not in a source.
3. **Verify location from the page itself** (address, kecamatan, kota/kabupaten). Search-engine summaries
   frequently put schools in the wrong city (e.g. Al-Falaah turned out to be Ciputat, Mutiara Insani is
   Klaten, MIAS's page says "Kab." but Cihideung is Kota Tasikmalaya). If the city cannot be confirmed,
   do not add the school (or ask).
4. **Notes are bilingual** (`id` and `en`), short, factual: what the entry fee consists of, alternative
   tiers (gelombang/early bird, internal/external, putra/putri, boarding/fullday), caveats, typos in the
   source and how you read them (e.g. "artikel menulis Rp12.000.0000 (dibaca Rp12.000.000)").
5. **Mapping conventions**:
   - entryFee = uang pangkal / uang gedung / DSP / DPP / dana pengembangan / infaq pembangunan / sarana /
     capital fee (one-off). If several one-off parts exist, sum them only when the source clearly presents
     them as the entry cost; otherwise put the main one in entryFee and the rest in otherFees.
   - registrationFee = formulir/pendaftaran/tes. A big "biaya pendaftaran" that is obviously the entry
     package (e.g. Rp28 juta) goes to entryFee with a note saying so.
   - tuition = SPP / uang sekolah, with the right period (month/quarter/semester/year). If a source says
     "per tahun" for an amount that is obviously monthly, keep it monthly and note it.
   - A total that is not itemised (e.g. "estimasi biaya Rp7 juta") → otherFees "Estimasi biaya (tidak dirinci)".
   - Levels: MI → SD, MTs → SMP, MA → SMA (keep "MTs"/"MA" in the name). Pesantren with formal schools:
     one record, entries for the levels offered.
   - Fee 0 is only for government free-school programmes (Banten Sekolah Gratis, Pekanbaru partner SMPs);
     the site shows 0 as "Gratis"/"Free". Always add the note that it applies only to students admitted
     through the programme and that regular fees may differ.
6. **Do not copy competitor directories**: biayasekolah.id, bukusekolah.id, skulmu.com (owner agreed they
   may at most be used as a lead list of school names for empty cities; the data must come from the
   school's own or another original source).
7. **Do not bypass blocks**: sites that return 403/captcha to automated access stay unused (Kumparan,
   Tirto, timedoor, UlasBandung, Batamnews, makassarkota.go.id, Kemendikdasmen portal with captcha).
   Do not retry them with tricks.
8. **Skip unreliable sources and suspicious figures**: e.g. wartamakassar.com list (gave fees for public
   schools), harga.web.id (AI-generated filler), mejasekolah.com and smp5saketi.com (generic/spam),
   "SD Islam Al-Falaah Cipayung" Rp88 jt/Rp62,4 jt per year (looks mislabelled, repeated by copy blogs).
   Blogs that recycle old figures under a new year (Lembar Kerja Untuk Anak) were used only with the older
   year the content implies + yearAssumed + a caution note.
9. **Source priority**: (1) school's own SPMB/PPDB/fees page or PDF/brochure image; (2) local news/
   government lists (partner/free schools); (3) parenting/media lists (HaiBunda, Orami, Popmama,
   theAsianparent, Gebrak, CNBC, IDN Times, Akurat, SobatSekolah, Nakita, Data Pendidikan, Lokalfinds for
   Bali international schools). Official data wins; keep older article entries as history.
10. Schools with no published fees can be admission-only records (`ensure_school` + `add_admission`) when
    a credible source gives admission info (e.g. Tasikmalaya SSK partner SMAs, Dian Harapan campuses).
11. `checked` = the date you actually looked at the source. Never bump `checked` without re-verifying.

## 6. Research workflow (what works)

- Use WebSearch (standard; "extended" for niche cities) to find sources, then fetch pages with curl:
  `curl -sL -A "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/124 Safari/537.36" -m 30 -o page.html "<url>"`
  (WebFetch-type subagents have failed in this environment; curl works).
- Save downloads in your scratchpad directory, never in the repo. Convert and inspect with the repo helpers:
  - `python3 -I scripts/research/html2text.py page.html > page.txt`
  - `python3 -I scripts/research/feeblocks.py page.txt` (numbered list items that contain Rp figures)
  - `python3 -I scripts/research/tables.py page.html` (fee tables on school sites)
  - `grep -oE '"datePublished":"[^"]{10}' page.html` to get the publish date.
- Fee tables are often images or image-PDFs: download the image / `pdftoppm -r 110 -png file.pdf out`,
  then view it with the Read tool and transcribe carefully.
- Many school SPMB sites are JavaScript apps (no data in HTML) — move on.
- Good discovery queries: `"SPMB 2027/2028" "uang pangkal" <kota>`, `"<kota>" PPDB rincian biaya`,
  `biaya masuk SD swasta <kota> <year>`, theAsianparent `id.theasianparent.com/sd-swasta-di-<kota>`,
  HaiBunda "20 SD negeri dan swasta <kota> akreditasi ... estimasi biaya", Orami
  `orami.co.id/magazine/sd-swasta-<kota>`, school-group pages listing several units (YABICA, Ibadurrahman,
  Al-Ittihad, Ulil Albab, Adzkia, Al Fitrah), government partner/free-school lists (Balikpapan, Banten,
  Pekanbaru, Jabar SSK).
- `python3 scripts/research/stats.py` → counts per area and per year; `--stale 60` → the 60 schools with the
  oldest data (for the monthly refresh).

## 7. Site behaviour you must keep working

- **Area pages** (`src/views/AreaView.astro`): short H1 "Biaya Sekolah Swasta di <Area>" /
  "Private School Fees in <Area>"; the `<title>` keeps "— Uang Pangkal & SPP" for SEO. The intro paragraphs
  are **computed from the data at build time**: number of schools, list of cities with schools, school types
  present (Islam terpadu / Katolik & Kristen / Buddhis / Hindu / internasional → "sangat beragam dan
  berwarna" only with ≥3 types), and for SD, SMP, SMA the lowest–highest entry fee and monthly SPP using the
  latest entry per school, excluding zero (free-programme) amounts, shown only when ≥2 schools have the
  figure; plus "Sebanyak N sekolah sudah memiliki data tahun ajaran <CURRENT_YEAR-1> atau lebih baru".
  **Never hardcode numbers** (no medians — owner asked to remove them); levels without data are skipped.
- **Home hero** (`i18n.ts` heroTitle/heroLead): "Berapa biaya masuk sekolah swasta?" / "Bandingkan uang
  pangkal, SPP, dan prosedur pendaftaran lebih dari 600 sekolah swasta di 22 kota besar di Indonesia."
  Update the number only if the owner asks (or when it passes a round milestone, ask first).
- **CURRENT_YEAR** in i18n.ts = '2027/2028' (the "latest fees" badge and the recent-data sentence use it).
  Move it forward one year when the next SPMB cycle starts (around August–September), after asking the owner.
- Zero fees display as "Gratis"/"Free" (SchoolView and SchoolCard handle registration, entry and tuition).
- Correction form posts JSON to Formspree `https://formspree.io/f/mjywayed` (free plan: 50 submissions/month)
  with a `_gotcha` honeypot; contact email `info@uangpangkal.com` (Hostinger mail). Privacy policy page
  covers hosting, Formspree, Google Analytics and AdSense cookies — update it if you add any tracker/service.
- SEO: sitemap via @astrojs/sitemap, hreflang id/en, JSON-LD on school pages.

## 8. Ads and analytics (do not break)

- **AdSense**: publisher `ca-pub-4160138577851742` (in `src/lib/config.ts`; the script is in Base.astro
  `<head>`). `public/ads.txt` = `google.com, pub-4160138577851742, DIRECT, f08c47fec0942fa0`.
  **Never remove or change these.** Site approved Nov 2026; Auto ads appear to be on (Google inserts
  `ins.adsbygoogle`). Manual units: `<AdSlot slot="<data-ad-slot>" />` exists in Home, AreaView, SchoolView
  but renders nothing until the owner creates a Display ad unit and gives you its `data-ad-slot` number —
  then set it in those three places (consider a constant in config.ts). Never click ads or suggest anyone does.
  (The `PUBLIC_ADSENSE_CLIENT` env line in deploy.yml is obsolete and harmless.)
- **Google Analytics 4**: `G-DMXW2LLD0M` (config.ts, gtag in Base.astro).
- The owner checks AdSense/GA/Search Console via screenshots. They may later connect their own computer
  (Claude desktop app + Claude in Chrome) so an agent can operate their logged-in browser. Never ask for
  their Google password or 2-step codes.

## 9. Commit, push, deploy

```bash
npx astro build                     # must print "Complete!" with no errors
git add -A
git -c user.name="dityarysix" -c user.email="dityarysix@users.noreply.github.com" commit -m "<short summary>"
git push                             # deploys automatically (about 1–2 minutes)
```
- Add the commit attribution lines your environment instructs you to add (if any). Never put a model name
  in commit messages, code or pages.
- Commit after each coherent batch (don't leave work uncommitted; the cloud container is temporary).
- To confirm a deploy: `gh run list --repo dityarysix/uangpangkal --limit 1`, then
  `gh run watch <id> --repo dityarysix/uangpangkal --exit-status`, then curl the live page.

## 10. Scheduled monthly update (already set up — don't duplicate)

Two scheduled tasks start a fresh session that refreshes data (owner chose the "current" size):
- `trig_017Nj6RdJbte8yigGrQMPiPS` — day 29 of every month, 10:17 WIB (Asia/Jakarta).
- `trig_016VC5sRmbonuLGLtJgCEniD` — 28 February, 10:17 WIB (skips itself if a February update already ran).
Each run: refresh ~60 schools with the oldest data (look for newer official fees; add entries, never delete),
add 20–40 new schools (thin areas first), follow every rule in this file, write
`scripts/seed_monthly_YYYY_MM.py`, build, commit, push, and finish with a short summary (refreshed schools,
new schools per area, new total, problems). Push notifications go to the owner's phone.

### AdSense status and original content (Dec 2026)
- 2 Dec 2026: AdSense shows the site as **"Needs attention — Low-value content"** (ads.txt Authorised). Do NOT click "Request review"
  until the owner decides (fixes need time to be re-crawled; a rejected re-review lengthens the wait). Never remove/change the AdSense code or ads.txt.
- Response (4 Dec 2026): original guides in `src/lib/articles.ts` (6 articles ID+EN, routes `/panduan/<slug>/` and `/en/guide/<slug>/`, index `/panduan/`),
  a computed per-area fee article (the `data` block), richer About page, "Baca juga" links on school/area pages, sourced admission entries
  (`scripts/seed_admission_2026_12.py`), and school-page comparison/related-schools sections.
- Rules for articles (owner + Opus review): every concrete example/figure must already be in the site data (school JSON with source and year);
  label old data ("TA 2024/2025, data lama"); never use third-party/"AI content" posts as examples; no invented claims. The owner said:
  "no need to ask me again; if approval is needed, ask Opus and I agree with all his considerations" — get an Opus (subagent model "opus") review
  before publishing new editorial content or other judgement calls, then apply its changes.
- DECISIONS (8 Dec 2026, Opus; owner agreed to all of Opus's judgements):
  1. **Request review: wait until about 22 Dec 2026 at the earliest** (the status does not change by itself; a rejected review lengthens the wait).
     Before asking: key pages indexed in Search Console, thin school pages enriched.
  2. **AdSense script is loaded only on substantive pages.** `Base.astro` has an `ads` prop (default true); school pages pass
     `ads={!isThinSchool(school)}` (src/lib/schools.ts). Thin = no admission entry AND fewer than 2 fee entries AND the single entry is not
     (academic year >= 2026/2027 with >= 3 components). Thin pages also render no AdSlot. Home, areas, guides, articles, beasiswa, About keep the script;
     ads.txt and the publisher id are unchanged. The rule is automatic and reversible: a page that gains data gets ads again. 349 of 633 school pages were thin on 8 Dec.
  3. **Do NOT noindex thin school pages — enrich them** with data computed from sourced figures only: fee position vs the area, illustrative first-year
     total (registration + entry fee + 12 x tuition, labelled), freshness line (academic year + checked date), related schools with their figures, links to guides.
     The best fix is real data: official admission entries and newer official fees (the monthly update should prefer thin pages).

### Scholarship info (added Nov 2026)
- Home-page panel "Info Beasiswa" (left side rail on wide screens, collapsible block on small screens) + full pages
  `/beasiswa/` and `/en/scholarships/`. Data: `src/lib/beasiswa.ts` (read its header comment first). Panel and
  guide texts for the free-private-school plan: `src/lib/guide.ts` (guide pages `/panduan/sekolah-swasta-gratis-2027/`,
  `/en/guide/free-private-schools-2027/`).
- Rules (owner's): information ONLY from the scholarship provider's own official site/page (or an official
  press release on the provider's domain); never copy figures from media/aggregators (indbeasiswa, dealls etc.);
  focus SMA/SMK and university; every item has a link to the official site; summaries are drafted by a Haiku
  subagent from the extracted official text and verified by you; nothing that is not on the page (no amounts,
  dates, quotas). Sites that block automated access (Bank Indonesia, SatuBeasiswa, Djarum for bots) are not
  bypassed; Djarum is included from a screenshot of its official page supplied by the owner.
- A third scheduled task `trig_01H4Ph86VMpcUNMP8noRZQ3L` ("Update info beasiswa (akhir bulan)") fires on days
  28-31 at 10:41 WIB; it only works on the LAST day of the month (first real run 30 Nov 2026): re-checks every
  item, adds up to 5 new official providers, builds, opens a PR and merges it. Do not duplicate it.

## 11. Backlog / known gaps (Nov 2026)

- Thin areas: Batam 6, Padang 9, Palembang 13, Bali 13, Makassar 13, Semarang 15, Medan 18, Samarinda 18.
  Batam school sites (SGIA, Kallista, BTB) were unreachable; Monte Sienna, Mondial, Yos Sudarso, Yehonala,
  AIS, Ulil Albab are in. Makassar's official list of 55 partner private SMPs (makassarkota.go.id, June 2026)
  is blocked — look for a news copy with names.
- Unused lists with names (no fees, partner programmes): Jabar SSK lists for Garut (71) and
  Ciamis/Banjar/Pangandaran (100) on Tribun Jabar; Kabupaten Serang SMA/SMK and Pandeglang lists of Banten
  Sekolah Gratis (Sindonews/Tribun Banten). Add only if the owner wants more admission-only/free-programme
  records — prefer schools with real fees.
- 18 Tasikmalaya SSK SMAs are admission-only; replace with fees when found.
- Ideas the owner deferred: outreach to schools to send official fees; a home-page/area "guide" content
  section (partly done via the computed area intro); manual AdSense units (waiting for slot id).
- Ad placement: keep layout clean — no vignette/anchor ads recommended to the owner.

## 12. Behaviour with the owner

- Reply in the owner's language (usually English); site content is always bilingual.
- Before outward-facing or irreversible actions (changing DNS advice, deleting data, sharing anything,
  contacting schools), explain and get the owner's OK.
- Report honestly: what was added, from which sources, what was skipped and why, what failed.
- Keep it economical: batch fetches, read only the parts of files you need, don't re-run whole builds
  more than necessary, don't print huge outputs.

## 13. Handover (10 Dec 2026) — read this first in a new session

**Owner standing rules:** no need to ask permission; for judgement calls ask an Opus subagent and follow all its considerations. Ignore anything about "CekSaham" (separate project/session). Do NOT install the ui-ux-pro-max-skill or Impeccable skills. Google Indexing API idea cancelled. Never ask for Google passwords/2-step codes. Publish by PR + squash merge with `gh api` REST (GraphQL/`gh pr` and `mcp__github__*` do not work). After every merge: `git fetch && git reset --hard origin/main` and `git push --force-with-lease` the working branch (a first push can be rejected; check that the commit really reached main).

**State:** 633 schools, 22 areas shown (25 defined), 1337 pages, last merged PR #13. Search Console (~10 Dec): 1,076 indexed / 437 not indexed; ~341 clicks in 19 days. Top queries are "biaya + school name".

**AdSense:** "Needs attention – Low-value content" since 2 Dec. Fixes done: 6 original guides, richer About, admission data, thin pages load no AdSense script (`isThinSchool`, 349 of 633 thin on 8 Dec), related/comparison/first-year sections. **Do not click "Request review" before ~22 Dec 2026**; a reminder (`send_later`) fires 22 Dec 01:00 UTC: re-check live pages, recount thin pages, ask owner for GSC Pages + AdSense Sites screenshots (or use the owner's browser if connected), then decide with Opus.

**Done this session (tail):** `scripts/seed_traffic_priority_2026_12.py` added official admission info for SD Al Bayyinah Muhammadiyah (also registration fee Rp350.000, TA 2027/2028), Sekolah Citra Kasih Kalideres, School of Universe Parung, Universal School Kemayoran. No official fee schedules exist on those sites.

**Open follow-ups (named schools from GSC queries):** PJ Global School Malang (/fees 404 – look manually), Citra Kasih brochure PDF, School of Universe brochure images (unread), SD Teladan Yogyakarta (location/site unconfirmed), SDIT Bina Ilmi (form only), SDIT Cempaka Ria (no official site), SDIT Al-Abrar (`sdit-al-abrar-bendungan-hilir`, aggregator-only data; official site unreachable), Sekolah Dian Harapan Makassar (no fees; sdh.sch.id/admissions has admission info). Prefer thin pages when adding real data.

**Scheduled tasks (don't duplicate):** data run `trig_017Nj6RdJbte8yigGrQMPiPS` (29th monthly 10:17 WIB; next 29 Dec), Feb run `trig_016VC5sRmbonuLGLtJgCEniD`, scholarship run `trig_01H4Ph86VMpcUNMP8noRZQ3L` (last day of month 10:41 WIB; next 31 Dec; Garuda PDF; Haiku writes summaries). Each routine needs repository `dityarysix/uangpangkal` set in its settings (done).

**Owner-side to-do:** keep using "Request indexing" in Search Console (~10 URLs/day: guides, articles, /tentang/, /beasiswa/, area pages); supply brochures/screenshots for Manado, Pontianak, Jambi, Jember (@sdhjember); ask the owner before raising the hero count "22 kota" or moving CURRENT_YEAR.

## 14. Handover addendum (11 Des 2026, local Windows session)

**Setup:** the owner's Windows PC now has `gh` (logged in as dityarysix), Git, Python 3.12 and Node 22; the repo is cloned at `D:\UangPangkal`. Run seed scripts with `PYTHONUTF8=1` (seedlib now forces UTF-8/LF itself; before PR #17 it wrote cp1252 on Windows and corrupted one JSON file). Put downloads on drive D (`D:\unduhan-claude`), never C. Git identity is repo-local (noreply address). Claude in Chrome works from this session (Search Console, AdSense, Instagram).

**Merged 11 Des (PRs #16-#20):** official info for PJ Global School Malang (site facts; its /fees page is 404) and SDIT Bina Ilmi Palembang (admission flow from spmb.binailmi.sch.id); SMP Budi Cendekia Islamic School Depok (official PMB portal pmb.ypbic.or.id: flow, documents, form-fee tiers); SDIT Bina Ilmi fees plus 5 updated and 2 new Palembang SD schools from one theAsianparent list (published 2026-05-22; years assumed 2026/2027, Khalifah Annizam 2022/2023 as printed; every entry has a "recycled figures" caution).

**Thin pages (recount 11 Des):** 345 of 633 thin (193 with <3 fee components, 152 with data older than 2026/2027). Most schools publish no fees, so this will not fall much before 22 Des. Do not pad pages with weak data to remove thinness (Opus: AI Overview summaries and unverifiable social posts are not sources).

**Compromised school sites (do not link, tell the school):** binailmi.sch.id and bcischool.sch.id show hidden gambling/casino spam. bcischool.sch.id is still the `website` of `budi-cendekia-islamic-school-depok`; consider replacing it with the PMB portal.

**Skipped, no usable official source:** SD Teladan Yogyakarta (sekolahteladan.sch.id requires Google sign-in), SDIT Cempaka Ria, SDIT Al-Abrar, SDIT Cahaya Quran Depok (form only), Al-Haraki Depok (403), Bandung thin schools (no reachable sites; theAsianparent Bandung list is from 2022). Search Console (11 Des): 10 indexing requests made (/panduan/, 4 /en/area/*, 5 /en/school/*); next: remaining /en/area/* and /en/school/*, inspect first (the "Discovered" examples list can be stale).

## 15. Handover addendum (12 Des 2026)

**Merged after §14 (PRs #22-#25):** new records SMP IT Imam Syafii 2 Pekanbaru (official brochure 2026/2027), SMP Muhammadiyah 2 Pekanbaru (official Instagram post, 2025/2026), Perguruan Islam Ar Risalah Padang (official PMB brochures RA/SMP/MA 2027/2028; SD-Qu brochure not available), Sekolah Terpadu Putra 1 Jakarta (official news posts 2027/2028 + 2026/2027, KB-SMA). `budi-cendekia-islamic-school-depok` now links the PMB portal instead of the compromised bcischool.sch.id.

**Local tools:** downloads and helper scripts live in `D:\UangPangkal-Arsip` (`unduhan/`, `alat/txt.py`, `alat/lk.py`, `hasil/`) — this replaces `D:\unduhan-claude` in §14. PyMuPDF is in `D:\pylibs` (`PYTHONPATH=D:/pylibs`, `import pymupdf`) for image-only PDF brochures; npm cache is `D:\npm-cache`.

**Checked, nothing to add:** SIT Al Auliya Balikpapan and Nurul Fikri Depok (official data already present; Nurul Fikri's tiered registration fee and discounts are not yet in the notes). SMP Patra Dharma 2 Balikpapan post has only an expired discount, no fee amounts.

**Scheduled tasks verified 12 Des:** 22 Des AdSense reminder `trig_01PQdutZXY8oLVaZF63ivj9c`, monthly data (next 29 Des), scholarship (next 28 Des, acts 31), February run — all enabled.

**Search Console (12 Des):** 402 clicks, 1,076 indexed / 437 not. 10 indexing requests: the 6 newest school pages (ID) and the EN pages of Terpadu Putra 1, Ar Risalah, Imam Syafii 2, Al Furqon. /en/area/jakarta, bandung-raya, palembang-raya are already indexed. Next: EN pages of SMP Muhammadiyah 2 Pekanbaru and Sekolah Alam Indonesia Palembang, then remaining /en/school/*.

## 16. Handover addendum (17 Des 2026)

**Merged after §15:** PR #27 (Nurul Fikri Depok: SPP TK 1.75M, SD 2.4M, SMP/SMA 2.5M, annual fees, discounts, refund terms, 2027/2028) and PR #28 (cloud test run of the monthly update, 16 Des: `scripts/seed_monthly_2026_12.py`; 646 schools; new: SMA Kartini Batam, Sekolah Putra Batam, Lycée Français de Bali, SMP Regina Pacis Surakarta, SMA Muhammadiyah 1 Berkemajuan Pekanbaru, SD Dharma Karya UT Pamulang, Alexandria Islamic School Bekasi; updated: SDIT Tunas Harapan Ilahi Tangerang, SD Islam Al-Azhar BSD). Figures were re-checked against the official pages on 16 Des.

**Monthly data run:** the test run on 16 Des finished in 12 minutes with only 9 schools (target 30 refreshed + 20 new): it used generic searches instead of working through thin schools. On 16 Des the routine `trig_017Nj6RdJbte8yigGrQMPiPS` was rewritten: a fixed checklist of 23 thin schools that have a website (each needs a recorded result), then at least 30 more thin schools, then up to 20 new schools; the script name now carries the date (`seed_monthly_YYYY_MM_DD.py`). Untested. After the 29 Des run, check the PR, spot-check figures against the sources, and replace the checklist with new thin schools. Thin schools: 337 of 646 (16 Des).

**Owner away 23-31 Des (PC off):** the cloud routines run without the PC (29 Des data; scholarship fires 28-31 and acts on 31). Nothing needing Chrome (Search Console, AdSense, indexing requests) can run then.

**Search Console / AdSense (17 Des):** Pages report (data of 14 Des) 1.12k indexed / 412 not; 3-month performance 513 clicks, 28.4k impressions, position 11.1. AdSense: uangpangkal.com still "Needs attention - Low-value content" (updated 2 Dec), ads.txt column "Not found" although /ads.txt is live and correct. Request review NOT clicked; assess with Opus around 22 Des (reminder `trig_01PQdutZXY8oLVaZF63ivj9c`).

**Indexing requests (about 10 per rolling 24 h; check `date -u` before starting, quota errors otherwise):** 13 Des 1; 14 Des 10; 15 Des 10; 16 Des 10 (EN pages of sd-bias-yogyakarta-ii, sd-budi-mulia-dua-pandeansari, sd-budi-mulia-jakarta, sd-bunda-hati-kudus-jakarta, sd-darul-hikam-bandung, sd-emiisc-jakarta, sd-gandhi-ancol, sd-harapan-1-medan, sd-islam-al-azhar-2-pasar-minggu, sd-anak-saleh-malang); 17 Des 10 (ID pages of the 8 new/updated schools from PR #28 plus EN sma-kartini-batam and smp-regina-pacis-surakarta; sdit-tunas-harapan-ilahi-tangerang was already indexed). Next: EN pages of sekolah-putra-batam, sma-muhammadiyah-1-berkemajuan-pekanbaru, sd-dharma-karya-ut-pamulang, alexandria-islamic-school-bekasi, lycee-francais-de-bali, then remaining /en/school/*.

**Local tools:** `D:\UangPangkal-Arsip` (downloads in `unduhan/`, 16 Des source checks in `unduhan/cek-16des`). Note `python -I` ignores PYTHONUTF8: use `python -I -X utf8` for research helpers on Windows.

## 17. Handover addendum (30 Des 2026)

**29 Dec monthly update (PR #30):** 653 schools (7 new), 18 updated; thin pages 321 of 653. Checklist of 23: 9 got data. Figures of the new schools were checked against official sources on 30 Dec; PR #31 fixed the one gap (SMP Semen Padang participation fee) and three addresses (Providentia, Cahaya Quran Depok, Global Prestasi Bandung). Mentari Jakarta's stored address matches its contact page. Next monthly run (29 Jan) still carries the old checklist: replace it with new thin schools before then.

**Search Console access lost (found 30 Dec):** the account sees "you don't have access to this property". Public DNS has no `google-site-verification` TXT record any more (only the Hostinger SPF record; zone serial 2026122401 suggests an edit on 24 Dec). The owner must add the TXT record again at Hostinger (hPanel > Domains > uangpangkal.com > DNS records; type TXT, name @) and click Verify. Until then there are no indexing requests and no GSC checks.

**AdSense (30 Dec):** still "Needs attention - Low-value content", ads.txt "Not found" (file is live and correct). A banner asks for payment info (owner's task). Reassess "Request review" around 5-10 Jan (Opus, 22 Dec): needs the 29 Dec figures checked (done), "Discovered" falling with guides/area/About indexed, ads.txt column recovered (or ask anyway about 10 Jan); thin pages ideally 45% or lower. Ideas still open: a visible "how we collect and verify data" section; check the 184 "alternative page with proper canonical" URLs.

**Update later on 30 Des:** Search Console access is restored. The owner re-added the TXT record at Hostinger and the property auto-verified. Keep that record permanently. Pages report: "Discovered - currently not indexed" 168 (was 214), "Crawled - not indexed" 1 (was 11). 10 indexing requests sent: EN pages of sd-islam-teladan-suci-jakarta, sd-jabal-rahmah-mulia-medan, sd-jubilee-jakarta, sd-kalam-kudus-3-jakarta, sd-katolik-cor-jesu-malang, sd-labs-school-kaizen-bogor, sd-marsudirini-semarang, sd-muhammadiyah-2-jakarta, sd-muhammadiyah-alam-surya-mentari-surakarta, semen-padang-schools. Take the next URLs from the "Discovered" examples list (page 2 onward).

**Canonical check (30 Des, done):** all 184 "alternative page with proper canonical" URLs are correction-form links (`/koreksi/?sekolah=` 94, `/en/correction/?sekolah=` 90): intended, no fix needed. The built site has self-canonicals and reciprocal hreflang on every page (only 404.html differs, harmless).

**1 Jan 2027:** scholarship run of 31 Dec merged (PR #35). Monthly routine (next 29 Jan) got a new Part A checklist of 24 thin schools without a stored website (6 each Jakarta, Bandung, Tangerang Selatan, Depok); thin schools with websites are used up. Search Console: Discovered 160, Crawled-not-indexed 8. 10 indexing requests: EN pages of sd-muhammadiyah-palur, sd-shafiyyatul-amaliyyah-medan, sdi-an-najah-kembangan, sdia-unggulan-al-fatah-samarinda, sdit-al-haraki-depok, sdit-al-huda-kelapa-gading, sdit-al-mubarak-jakarta, sdit-albanna-denpasar, sdit-bina-ilmi-palembang, sdit-insan-permata-malang (Discovered list page 2; continue from page 3). The methodology article (/panduan/cara-kami-mengumpulkan-dan-memverifikasi-data/) already exists and is linked from /tentang/; no new section needed. AdSense: reassess Request review 5-10 Jan.

**2 Jan:** 8 "Crawled - not indexed" URLs inspected (1 Jan): 7 were already on Google (report lag). 10 indexing requests (~02:10-02:20 UTC 2 Jan): ID sd-islam-al-azhar-kelapa-gading; EN sdit-insantama-malang, sdit-raudhatul-jannah-cilegon, sdit-tahfidz-daarul-muminin-cilegon, sdk-penabur-gading-serpong, sds-muhammadiyah-8-jakarta, sekolah-alam-aminah-sukoharjo, sekolah-alam-bengawan-solo, sekolah-islam-ar-raafi-makassar, sekolah-islam-terpadu-al-falah-malang. Next: /en/school/sekolah-maitreyawira-palembang/, then Discovered list page 4 onward.
