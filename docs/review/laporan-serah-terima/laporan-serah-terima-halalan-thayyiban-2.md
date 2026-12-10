# Laporan Serah Terima — Entri Konsep Halalan Thayyiban (Green, Halal, Youth)

Tanggal: 2026-12-09
Penyusun: muse.ai (skill Buat Wiki)
Kurator: Ibrahim Aji
Status entri: `publication_status: draft`, `verification_status: unverified`, `verified_by: ""`
Belum `review`, belum `verified`, belum `published`, belum di-push ke repo ruangraya123/wikiwih.

## Berkas yang dihasilkan

- `prinsip-konsep-filosofi-halalan-thayyiban.md` — draf entri konsep
  (id `TBD`, slug saja), dari
  `Laporan_Knowledge_Base_Halalan_Thayyiban_WIH.md` yang diserahkan Ahmad.
- Laporan serah terima ini.

## Cek repo sebelum menulis (2026-12-09, GitHub terhubung akun ruangraya123)

- `_templates/` berisi 10 template (tpl-01 s.d. tpl-10). README repo
  tidak dipakai sebagai sumber angka (sudah kedaluwarsa).
- `01-halal-dan-regulasi/konsep/` dan
  `02-proses-halal-dan-keterlacakan/panduan-keterlacakan/` masing-masing
  hanya berisi `.gitkeep` — belum ada entri konsep di repo.
- Pencarian kode terotentikasi "halalan" dan "thayyiban": 0 hasil.
- tpl-01 di repo adalah contoh terisi PP 40/2026 (`RG-ID-000003`,
  `effective_date` placeholder `"2026-01-01"`, rujukan `EV-ID-000010`);
  nilai contohnya tidak disalin ke entri ini.

## Template dan klasifikasi

- Template: `tpl-01-halal-regulasi.md`, karena SOP menyatakan tpl-01
  dipakai untuk entitas RG maupun artikel konsep dasar
  Halal–Green–Youth. Tidak ada template baru yang dikarang.
- Artikel konsep tidak punya kode ID dalam sistem 10 kode WIH:
  `id: "TBD"`, `entity_type: concept` (bukan controlled vocabulary).
  Jangan memberinya ID RG/IN/CE.
- **Konflik domain, belum diputuskan:** laporan sumber menetapkan
  domain utama `02-proses-halal-dan-keterlacakan` + pendukung
  `01-halal-dan-regulasi`; SOP menempatkan artikel konsep ini di
  `01-halal-dan-regulasi/konsep/`. Draf mengikuti SOP untuk field
  `domain` dan mencatat usulan laporan di
  `domain_pendukung_usulan_laporan`. Kurator memutuskan penempatan final.
- **Tumpang tindih:** draf `green-halal-youth.md` (Domain 1,
  2026-12-07) sudah membahas tema yang sama dari laporan Domain 1.
  Entri baru ini tidak menggantikannya diam-diam. Kurator memutuskan:
  gabung, ganti, atau dua entri terpisah (mis. satu konsep pilar,
  satu prinsip/filosofi).

## Bukti (EV)

EV-ID-000018 sudah diusulkan untuk addendum teks primer UU 6/2023
(2026-12-09), jadi EV baru entri ini diusulkan mulai 000019 agar
tidak bertabrakan. Semua EV di bawah diusulkan sebagai file di
`05-relasi-dan-bukti/evidences/` mengikuti tpl-10-bukti.md; belum ada di repo.

| ID | Sumber | URL | Tanggal dokumen | Tingkat | Catatan |
| :--- | :--- | :--- | :--- | :--- | :--- |
| EV-ID-000004 | UU No. 33 Tahun 2014 (teks asli 2014) | peraturan.go.id (lihat entri RG-ID-000001) | 2014 | A | Dipakai ulang; bukan konsolidasi pasca-UU 6/2023 |
| EV-ID-000019 | Kemenag — "Kemenag Perkuat JPH dengan Konsep Green Halal. Apa itu?" | https://kemenag.go.id/nasional/kemenag-perkuat-jph-dengan-konsep-green-halal-apa-itu-Njk30 | Terbit 2026-02-10; pernyataan 2026-02-09 | A — `primary_official` | Pernyataan Sesditjen Bimas Islam: Green Halal = integrasi nilai keagamaan, ekonomi, keberlanjutan lingkungan. Pernyataan kebijakan, bukan pasal peraturan |
| EV-ID-000020 | Kemenag — "Direktur JPH: Industri Halal Dukung Pengembangan Ekoteologi" | https://kemenag.go.id/nasional/direktur-jph-industri-halal-dukung-pengembangan-ekoteologi-JSUY8 | Terbit 2025-07-13 | A — `primary_official` | Halal harus thayyib (baik, bersih, sehat, tidak membahayakan lingkungan), tak terpisahkan; limbah, energi terbarukan, tanggung jawab sosial |
| EV-ID-000021 | BPJPH — "Babe Haikal: Halal is Lifestyle, Berdimensi Sosial yang Luas" | https://bpjph.halal.go.id/read/abe-haikal-halal-is-lifestyle-berdimensi-sosial-yang-luas | Pernyataan 2025-11-17; tanggal terbit artikel `unknown` (tidak tercantum) | A — `primary_official` | Kepala BPJPH: halal = lifestyle, memastikan keberlanjutan ekosistem lingkungan |
| EV-ID-000022 | BPJPH — "Ini Kriteria Pelaku UMK yang dapat Mengajukan Sertifikat Halal Gratis Program SEHATI 2026" | https://bpjph.halal.go.id/read/ini-kriteria-pelaku-umk-yang-dapat-mengajukan-sertifikat-halal-gratis-program-sehati-2026 | `unknown` (tidak tercantum); program tahun 2026 | A — `primary_official` | Kuota 1,35 juta SEHATI 2026; kriteria self declare merujuk Kepkaban 146/2025: pemisahan lokasi/tempat/alat PPH, tanpa bahan berbahaya, verifikasi Pendamping PPH, Manual SJPH |

`accessed_at` EV-000019 s.d. 000022: 2026-12-09.

Relasi yang diusulkan (belum dibuat sebagai file RL):
- artikel konsep — `berdasar_pada` → RG-ID-000001 (UU 33/2014). Bukti: EV-ID-000004.
- artikel konsep — `berkaitan_dengan` → draf `green-halal-youth` (keputusan gabung/ganti/terpisah di kurator).

## Pemisahan lapis klaim di dalam entri

1. **Pernyataan resmi** Kemenag/BPJPH — dirujuk EV-000019 s.d. 000022.
2. **Sintesis konsep laporan sumber** — ditulis sebagai "menurut
   laporan sumber", bukan fakta. Laporan itu tidak menyertakan
   daftar sitasi.
3. **Rekomendasi/usulan laporan** — ditandai eksplisit sebagai usulan.

## Yang belum terverifikasi / butuh kurator

1. Istilah "Halalan Thayyiban 2.0", "value-based halal", "radical
   transparency" — istilah laporan; belum ditemukan sebagai istilah
   resmi Kemenag/BPJPH dalam sumber yang dibuka.
2. HACCP, gizi seimbang, kesejahteraan hewan sebagai unsur thayyib —
   belum terverifikasi sebagai syarat sertifikasi/SJPH.
3. Pemetaan maqasid (termasuk `hifz al-bi'ah`), ESG, SDG 8 dan 12 —
   interpretasi laporan; rujukan keilmuan dan dokumen pemetaan resmi
   belum dibuka.
4. Fair labor (upah adil, keselamatan kerja) sebagai syarat thayyib —
   sintesis laporan; belum ada sumber primer yang menjadikannya
   syarat sertifikasi.
5. Perilaku Gen Z/Gen Alpha dan motif konsumen non-Muslim per negara
   (Eropa, Jepang, Korea Selatan, AS) — klaim empiris tanpa data/sitasi.
   Yang terverifikasi hanya pernyataan umum Kemenag bahwa halal
   menarik non-Muslim sebagai jaminan kualitas/kebersihan/kesehatan
   [EV-ID-000019].
6. Prosedur thaharah peralatan dan pemisahan fasilitas secara umum —
   belum dibaca dari teks primer SJPH. Yang terverifikasi hanya
   kriteria pemisahan untuk self declare UMK [EV-ID-000022].
7. **Konflik rumusan:** laporan menyebut Sertifikat/Label Halal
   "satu-satunya bukti sah bahwa auditor halal telah menguji langsung
   fasilitas produksi", padahal skema self declare diverifikasi
   Pendamping PPH [EV-ID-000022]. Draf tidak mengulang rumusan itu
   sebagai fakta; kurator memutuskan rumusan per skema.
8. Keuangan syariah hijau (green banking/sukuk/waqf), joint audit
   ISO 14001/Fair Trade/Rainforest Alliance, inovasi youth
   (blockchain/QR, kemasan rumput laut, clean beauty), peran DMI dan
   Halal Center dalam pendampingan UMK — usulan/contoh laporan,
   belum terverifikasi.
9. Indikator keberhasilan dan tantangan hulu (RPH bersertifikat,
   logistik halal, biaya kemasan UMK) — analisis laporan tanpa
   baseline data yang dibuka.
10. Kanal verifikasi nomor registrasi halal yang spesifik — belum
    dibuka/dicatat sebagai EV.
11. Keputusan kurator: ID/nama file final, domain penempatan
    (01/konsep vs 02/panduan-keterlacakan), hubungan dengan
    `green-halal-youth.md`, dan alokasi EV-ID-000019 s.d. 000022.

## QC

- YAML frontmatter: divalidasi ter-parse (lihat catatan pengiriman).
- Semua ID yang dirujuk: EV-ID-000004 (sudah diusulkan sebelumnya),
  EV-ID-000019 s.d. 000022 (diusulkan di laporan ini, file EV belum
  dibuat). Tidak ada ID template (RG-ID-000003 / EV-ID-000010) yang
  terbawa ke entri.
- Status tidak diubah: draft / unverified / verified_by kosong.
  Tidak ada merge, publish, atau push.
