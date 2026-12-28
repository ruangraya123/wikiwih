---
# === BAGIAN A: IDENTITAS ARTIKEL PANDUAN PROSES (Knowledge Base) ===
# Template: _templates/tpl-12-panduan-proses.md (dirapikan 2026-12-14). Artikel knowledge base,
# bukan entitas ERE. Nomor KB di bawah adalah USULAN agen; kurator menetapkan final.
id: "KB-ID-000002"
title: "Keterlacakan Rantai Pasok Halal: Empat Simpul"
description: "Artikel ini menjelaskan kerangka keterlacakan rantai pasok halal di Wiki Industri Halal (WIH) untuk Domain 2, Proses Halal dan Keterlacakan."
entity_type: process_guide
domain: proses_halal_dan_keterlacakan
related_domains: []

# === BAGIAN B: KETERLACAKAN & RISIKO KEHALALAN ===
traceability_checkpoints:
  - origin_verification
  - ingredient_breakdown
  - toll_manufacturing_assurance
  - halal_cold_chain_integrity
related_regulation_ids: []          # ID RG yang menjadi dasar panduan
related_certificate_ids: []
related_company_ids: []
related_ingredient_ids: []          # ID IN bahan kritis yang dibahas panduan

# === BAGIAN C: BUKTI & VERIFIKASI ===
evidence_ids:
  - "EV-ID-000001"
  - "EV-ID-000002"
  - "EV-ID-000003"
  - "EV-ID-000008"
  - "EV-ID-000009"
  - "EV-ID-000010"
  - "EV-ID-000011"
  - "EV-ID-000012"
  - "EV-ID-000013"
  - "EV-ID-000014"
  - "EV-ID-000015"
evidence_quality: primary_official
curation_status: curated
curated_by: "Tim Gerakan Konsumen Jadi Produsen (GKJP)"

# === BAGIAN D: TATA KELOLA & AKSES ===
access_level: public
publication_status: published
created_by: "muse.ai"
created_at: "2026-12-07T00:00:00Z"
updated_at: "2026-12-14T00:00:00Z"
---

# Keterlacakan Rantai Pasok Halal: Empat Simpul

## Ringkasan Netral

Artikel ini menjelaskan kerangka keterlacakan rantai pasok halal
di Wiki Industri Halal (WIH) untuk Domain 2, Proses Halal dan
Keterlacakan. Kerangka ini memetakan integritas rantai pasok ke
dalam empat simpul hulu-ke-hilir: verifikasi asal-usul,
dekonstruksi bahan, jaminan maklon, dan integritas rantai dingin.

Sistem Jaminan Produk Halal (SJPH) di Indonesia tidak hanya
menitikberatkan pada hasil akhir produk, melainkan mencakup
pengawasan dari hulu ke hilir: verifikasi asal bahan baku,
dekonstruksi bahan kimia kompleks, pengawasan pabrik maklon,
serta integritas logistik berpendingin. Artikel ini bersifat
knowledge base: netral, faktual, dan bisa ditelusuri ke sumbernya.
Artikel ini bukan penentu status kehalalan produk apa pun. WIH
bukan lembaga sertifikasi, bukan LPH/auditor, dan bukan bagian
dari BPJPH.

Kerangka empat simpul di bawah ini adalah pemetaan WIH dari
Laporan Riset Knowledge Base WIH Domain 2. Laporan itu sendiri
adalah dokumen internal Tim Riset WIH dan tidak dibuka sebagai
EV di artikel ini; setiap simpul di bawah ini hanya ditulis
sejauh didukung sumber yang dibuka dan dicatat sebagai EV.

## Empat Simpul Keterlacakan

### 1. Origin Verification — Verifikasi Asal-Usul Hulu

Simpul ini memverifikasi kehalalan bahan baku hewani langsung
dari titik awal penyembelihan, seperti Rumah Potong Hewan/Unggas
(RPH/RPU) yang memiliki Sertifikat Halal dan Nomor Kontrol
Veteriner (NKV), serta merekam nomor batch pengiriman dan
dokumen pemasok primer.

Titik kritis pada simpul ini, menurut jurnal yang dibuka,
meliputi bahan baku, proses produksi, aditif, penyimpanan,
transportasi, dan sertifikasi pada produk turunan hewani —
tulang, kulit, bulu, lemak, darah, jeroan, plasenta, susu,
telur, dan ikan — yang semuanya memerlukan verifikasi
kehalalan berdasarkan syariat Islam. [EV-ID-000014]

### 2. Ingredient Breakdown — Dekonstruksi Bahan Tambahan dan Penolong

Simpul ini melakukan dekonstruksi multi-level terhadap bahan
kompleks seperti perisa (flavor), pengemulsi (emulsifier),
penstabil, dan premix hingga ke turunan komponen paling dasar,
termasuk media pertumbuhan mikrobial, pelarut, katalis, serta
bahan penolong proses.

Bahan tambahan pangan (BTP) dikategorikan sebagai titik kritis
kehalalan karena asal-usul dan metode pemrosesannya yang
kompleks. Rinciannya ada di bagian "Bahan Tambahan Pangan
Kritis" di bawah. Dokumen yang perlu ditelusuri untuk simpul
ini, menurut laporan riset Domain 2, adalah nama kimia
spesifik, Kode E, Nomor CAS, asal-usul sumber bahan baku,
Sertifikat Halal BPJPH atau LHLN terakreditasi MRA, lembar
spesifikasi teknis, MSDS, dan diagram alir proses produksi.
Daftar dokumen itu dicatat dari laporan riset internal dan
**belum diverifikasi satu per satu** dari sumber primer yang
dibuka dalam penyusunan draf ini.

### 3. Toll Manufacturing Assurance — Jaminan Maklon

Simpul ini memastikan pabrik pihak ketiga (toll manufacturer)
mematuhi kriteria SJPH terkait pemisahan penuh lini produksi,
peralatan, dan area penyimpanan dari bahan non-halal atau najis,
serta validasi pencatatan pembersihan (thaharah/cleaning
validation).

Rincian kriteria SJPH yang dipakai di simpul ini, termasuk
rujukan HAS 23000 dan perizinan berusaha yang disebut laporan
riset Domain 2, **belum diverifikasi** dari sumber primer yang
dibuka dalam penyusunan draf ini. Artikel ini tidak mengarang
rincian tersebut. Perlu dicek kurator pada dokumen SJPH/BPJPH
atau dijadikan entri IN/FC terpisah bila ada bukti.

### 4. Halal Cold Chain Integrity — Integritas Rantai Dingin Halal

Simpul ini mengatur pengawasan terhadap fasilitas penyimpanan
dingin dan armada transportasi berpendingin, dengan pemisahan
muatan untuk mencegah kontaminasi silang antara produk
bersertifikat halal dengan bahan segar non-halal selama transit.

Klasifikasi usaha yang dipakai di simpul ini adalah KBLI 52102,
Aktivitas Cold Storage. Menurut OSS/Kementerian Investasi,
kelompok ini mencakup usaha penyimpanan barang yang memerlukan
pendinginan dalam jangka waktu pengawetan tertentu atas dasar
balas jasa atau kontrak, sebelum barang dikirim ke tujuan akhir,
termasuk gudang pembekuan cepat (blast freezing). Kode 52102
tetap digunakan pada KBLI 2025. [EV-ID-000011]

Kerangka konseptual rantai dingin halal, menurut jurnal ANTHOR
yang dibuka, mengintegrasikan tiga dimensi: infrastruktur dan
pengendalian suhu, tata kelola kelembagaan dan koordinasi
antaraktor, serta integritas halal dan pengelolaan risiko
kontaminasi silang, dengan ketertelusuran digital sebagai
instrumen pemantauan, dokumentasi, pertukaran informasi, dan
verifikasi produk sepanjang rantai pasok. Jurnal itu memakai
contoh rantai pasok ikan salmon impor. [EV-ID-000012]

Penelitian traceability rantai pasok halal pada industri
makanan di Indonesia yang dibuka juga mencatat bahwa blockchain
diidentifikasi sebagai teknologi yang efektif dalam meningkatkan
transparansi dan mengurangi penipuan dalam rantai pasokan halal,
dan bahwa setiap pihak dalam aktivitas rantai pasok diwajibkan
memiliki sertifikasi halal dari hulu sampai hilir.
[EV-ID-000013]

## Bahan Tambahan Pangan Kritis

### Perisa (Flavor)

Perisa terdiri dari kombinasi puluhan hingga ratusan senyawa
sintetis maupun alami. Titik kritis meliputi sumber bahan
penyusun (ekstrak hewani vs nabati), jenis pelarut, serta
penggunaan media mikrobial. Penyedap rasa berbasis hewani juga
dianalisis untuk memastikan tidak terjadi kontaminasi dari hewan
yang tidak halal. [EV-ID-000014, EV-ID-000015]

### Pengemulsi (Emulsifier) dan Penstabil

Senyawa turunan asam lemak seperti mono- dan digliserida (E471),
garam/ester asam lemak (E470–E495), serta turunan gliserin
(E422). Titik kritis terletak pada sumber asam lemak: apabila
bersumber dari lemak hewani, wajib dipastikan kehalalan hewan
dan keabsahan penyembelihannya; apabila dari minyak nabati,
berstatus halal menurut laporan riset Domain 2. Kode E dan
contoh senyawa di atas dicatat dari laporan riset itu dan
**perlu dicek kurator** pada sumber kimia/regulasi primer
sebelum dipakai sebagai fakta entri IN.

### Gelatin dan Kolagen

Gelatin adalah hasil hidrolisis parsial kolagen kulit atau
tulang hewan yang digunakan sebagai pengemulsi, penstabil, atau
cangkang kapsul. Titik kritis berada pada jenis spesies hewan
(babi diharamkan secara mutlak) dan kepatuhan proses
penyembelihan syar'i untuk hewan halal seperti sapi atau
kambing. [EV-ID-000015]

### Enzim dan Produk Mikrobial

Enzim penggumpal seperti renin/rennet pada pembuatan keju, atau
enzim pemotong protein (pepsin, tripsin, amilase). Titik kritis
meliputi sumber pemisahan enzim (pankreas/lambung hewan vs
isolat mikrobial) serta kehalalan media pertumbuhan fermentasi.
Rincian enzim di atas dicatat dari laporan riset Domain 2 dan
**perlu dicek kurator** pada sumber primer sebelum dipakai
sebagai fakta entri IN.

## Tata Kelola Status Data

WIH memisahkan dua dimensi status, karena keduanya mengukur
objek yang berbeda:

**Status verifikasi entitas WIH** — `verified` | `self_declared` |
`secondary_source` | `unverified` | `disputed` | `outdated`.
`verified` hanya bila data entitas telah diperiksa penuh oleh
tim kurator WIH berdasarkan bukti Tingkat A/B.

**Status sertifikat halal BPJPH/LHLN** — `active` | `expired` |
`revoked` | `suspended` | `not_found` | `unknown`.

Sebuah perusahaan dapat memiliki entitas berstatus `verified`
karena profilnya valid, namun sertifikat halalnya berstatus
`expired` karena sedang perpanjangan administrasi. Penggabungan
kedua status akan menimbulkan kerancuan hukum dan informasi.

## Instrumen Sertifikasi Lintas Negara: MRA, RA, dan RSHLN

### Mutual Recognition Agreement (MRA)

MRA adalah perjanjian pengakuan timbal balik secara resiprokal
antara BPJPH dan otoritas halal negara mitra. Pada 20 Mei 2026,
BPJPH menandatangani MRA dengan Moroccan Institute of
Standardization (IMANOR) Kerajaan Maroko sebagai pengakuan
timbal balik sertifikat halal kedua negara. MRA ditandatangani
oleh Kepala BPJPH Ahmad Haikal Hasan dan Duta Besar Kerajaan
Maroko untuk Indonesia Redouane Houssaini, di Kantor BPJPH
Jakarta. [EV-ID-000008]

### Recognition Agreement (RA)

RA adalah perjanjian pengakuan yang diterbitkan BPJPH bagi
Lembaga Halal Luar Negeri (LHLN) yang telah diaudit dan terbukti
memenuhi standar SJPH Indonesia.

Pada hari yang sama, 20 Mei 2026, BPJPH juga menandatangani RA
dengan WHAD Italian Halal Certification Center, Global Halal
Systems France, GL Halal Center Korea, FUIN Halal Certification
Center China, dan Shanghai Museling Testing and Certification.
[EV-ID-000008]

Pada H20 Summit 2025, 15–17 November 2025 di Johannesburg,
Afrika Selatan, BPJPH menerbitkan Recognition Agreement bagi
31 Lembaga Halal Luar Negeri (LHLN) dari 21 negara. Forum itu
dihadiri 233 peserta dari 49 negara. [EV-ID-000009]

Daftar lengkap rincian 31 LHLN penerima RA itu **belum
terverifikasi** dalam penyusunan draf ini — laporan riset
Domain 2 mencatatnya sebagai celah data, dan artikel BPJPH
yang dibuka tidak memuat daftar namanya. Jangan menulis daftar
itu sebelum kurator membukanya dari sumber BPJPH.

### Registrasi Sertifikat Halal Luar Negeri (RSHLN)

Laporan riset Domain 2 mencatat RSHLN sebagai prosedur wajib
bagi produk atau bahan baku impor yang masuk ke Indonesia
melalui SIHALAL dengan melampirkan Laporan Pemastian Produk
Halal (LPPH).

**Catatan konflik yang harus diselesaikan kurator:** PP No. 40
Tahun 2026, menurut ringkasan BSPJI Pontianak yang dipakai di
entri proses sertifikasi halal reguler, menyatakan ketentuan
pemastian kesesuaian produk halal luar negeri sebagaimana diatur
dalam Peraturan BPJPH No. 4 Tahun 2026 **dicabut dan dinyatakan
tidak berlaku**. Artikel ini tidak menegaskan status RSHLN/LPPH
saat ini. Kurator perlu memeriksa teks PP 40/2026 dan peraturan
BPJPH yang berlaku sebelum bagian ini dipakai sebagai fakta.
[EV-ID-000003]

## Implementasi Nyata

Satu contoh implementasi yang terverifikasi dari sumber BPJPH
yang dibuka: Yongma Logistic, perusahaan logistik asal Korea
Selatan, memperoleh sertifikat halal Indonesia dengan lingkup
jasa penyimpanan dan distribusi, melalui lembaga sertifikasi
halal GL Halal Certification Center yang memiliki kerja sama
pengakuan dengan BPJPH. Kepala BPJPH Ahmad Haikal Hasan
menyatakan hal itu pada 1 Desember 2026, dan menegaskan bahwa
pengelolaan fasilitas, sarana, dan proses distribusi perlu
memenuhi ketentuan pemisahan penanganan produk halal dan
nonhalal serta pencegahan kontaminasi sesuai regulasi yang
berlaku. [EV-ID-000010]

Klaim lain dalam laporan riset Domain 2 — PT Sreeya Sewu
Indonesia mengadopsi teknologi Halal Blockchain bekerja sama
dengan HARA, serta audit RPH oleh BPJPH bersama Kemenko
Perekonomian dan Kementerian Agama — **tidak dimasukkan
sebagai fakta di artikel ini**, karena tidak ada sumber primer
dengan URL yang dibuka dalam penyusunan draf ini. Keduanya
dicatat sebagai entri berikutnya yang perlu bukti, di laporan
serah terima.

## Dasar Regulasi dan Tenggat Kepatuhan

Landasan hukum yang dipakai artikel ini adalah UU No. 33 Tahun
2014, PP No. 42 Tahun 2024, dan PP No. 40 Tahun 2026.
[EV-ID-000001, EV-ID-000002, EV-ID-000003]

Tenggat yang dipakai adalah tenggat PP 40/2026 sebagaimana
dirangkum BSPJI Pontianak dan dipakai di entri proses
sertifikasi halal reguler: pelaku usaha menengah dan besar
untuk makanan, minuman, hasil sembelihan, dan jasa
penyembelihan sampai dengan 17 Oktober 2024; UMK untuk
kelompok yang sama sampai dengan 17 Oktober 2028; kosmetik,
produk kimiawi, dan produk rekayasa genetik sampai dengan
17 Oktober 2028; dan kelompok lain mengikuti Pasal 161 PP
42/2024 sebagaimana diubah PP 40/2026.

**Catatan konflik sumber:** laporan riset Domain 2 dan artikel
LPPOM MUI "Wajib Halal Oktober 2026" (diterbitkan 31 Agustus
2026, diperbarui 15 Oktober 2026) masih membingkai 18 Oktober
2026 sebagai tonggak kewajiban untuk 7 kelompok produk.
Pernyataan itu tidak dipakai di artikel ini sebagai tenggat
umum, karena PP 40/2026 yang diundangkan 14 Oktober 2026
memperpanjang penahapan sejumlah kelompok itu hingga 2028.
Artikel LPPOM itu hanya dipakai di artikel ini untuk daftar
titik kritis BTP, bukan untuk tanggal tenggat. Kurator perlu
menetapkan penahapan yang berlaku per kelompok produk.
[EV-ID-000003, EV-ID-000015]

## Keterkaitan dengan Pilar Green, Halal, dan Youth

Bagian ini adalah framing IPPH Global / WIH dari laporan riset
Domain 2, bukan klaim dari sumber primer yang dibuka:

- **Green:** penerapan standar Halal Cold Chain (KBLI 52102)
  yang terintegrasi mencegah kerusakan produk pangan selama
  penyimpanan dan distribusi; prinsip halalan thayyiban
  mendorong bahan pengemas ramah lingkungan dan proses yang
  tidak mencemari lingkungan.
- **Halal:** kehalalan dijaga dari verifikasi bahan baku hulu,
  dekonstruksi bahan kimia BTP, hingga penanganan fasilitas
  manufaktur dan armada distribusi; mencegah kontaminasi silang
  dan klaim halal sepihak tanpa bukti.
- **Youth:** generasi muda sebagai konsumen kritis yang mampu
  memeriksa ketertelusuran produk, serta pelibatan melalui
  program edukasi universitas dan jaringan pemuda keagamaan
  untuk literasi JPH dan adopsi teknologi keterlacakan digital.
  Contoh program yang disebut laporan riset — akademik farmasi
  UNIDA Gontor dan Majelis Subuh GenZi — **belum diverifikasi**
  dari sumber primer yang dibuka.

## Daftar Bukti dan Rujukan Primer

- `[EV-ID-000001]` — UU No. 33 Tahun 2014 tentang Jaminan
  Produk Halal, teks resmi via peraturan.go.id, diakses
  2026-12-07. Tingkat A `primary_official`. (Diperkenalkan di
  entri proses sertifikasi halal reguler; dipakai ulang di sini.)
- `[EV-ID-000002]` — PP No. 42 Tahun 2024 tentang
  Penyelenggaraan Bidang Jaminan Produk Halal, JDIH BPK,
  ditetapkan/diundangkan/berlaku 17 Oktober 2024, LN 2024
  No. 229, TLN No. 6998, diakses 2026-12-07. Tingkat A
  `primary_official`.
- `[EV-ID-000003]` — PP No. 40 Tahun 2026 tentang Perubahan
  atas PP 42/2024, dirangkum BSPJI Pontianak (Kemenperin),
  diperbarui 20 Oktober 2026, diakses 2026-12-07. Tingkat C
  `institutional`.
- `[EV-ID-000008]` — BPJPH Kemenag RI, "BPJPH Teken Kerja Sama
  dengan Lembaga Halal Maroko, China, Korea, Italia, dan
  Prancis", 20 Mei 2026, diakses 2026-12-07.
  https://bpjph.halal.go.id/read/bpjph-teken-kerja-sama-dengan-lembaga-halal-maroko-china-korea-italia-dan-prancis
  Tingkat A `primary_official`.
- `[EV-ID-000009]` — BPJPH Kemenag RI, "BPJPH Terbitkan
  Recognition Agreement untuk 31 Lembaga Halal Dunia pada H20
  Summit 2025", 15–17 November 2025, diakses 2026-12-07.
  https://bpjph.halal.go.id/read/bpjph-terbitkan-recognition-agreement-untuk-31-lembaga-halal-dunia-pada-h20-summit-202
  Tingkat A `primary_official`.
- `[EV-ID-000010]` — BPJPH Kemenag RI, "Kepala BPJPH: Standar
  Halal Indonesia Perkuat Rantai Pasok Produk Halal Global",
  1 Desember 2026, diakses 2026-12-07.
  https://bpjph.halal.go.id/read/kepala-bpjph-standar-halal-indonesia-perkuat-rantai-pasok-produk-halal-global
  Tingkat A `primary_official`.
- `[EV-ID-000011]` — Kementerian Investasi / BKPM, OSS RBA,
  "Aktivitas Cold Storage (KBLI 52102)", diakses 2026-12-07.
  https://oss.go.id/kbli/detail/472ef97b-fe1f-4767-82f7-5df8c972fec8
  Tingkat A `primary_official`.
- `[EV-ID-000012]` — Mutmainah, Wan Ruslan Abdul Ghani, Ahmad
  Habibi, "Rekonstruksi Ekosistem Halal Cold Chain pada Rantai
  Pasok Salmon Impor di Indonesia", ANTHOR: Education and
  Learning Journal, DOI 10.31004/anthor.v5i6.1762, diakses
  2026-12-07. https://anthor.org/anthor/article/view/1762
  Tingkat C `institutional`.
- `[EV-ID-000013]` — Yelly dkk., "Traceability Rantai Pasok
  Halal pada Industri Makanan di Indonesia", EKONAM: Jurnal
  Ekonomi Vol. 08 No. 1 2024, hlm. 25–30, diakses 2026-12-07.
  https://ejournal.uicm.ac.id/index.php/ekonam/article/download/763/584
  Tingkat C `institutional`.
- `[EV-ID-000014]` — Sumarlin dkk., "Identifikasi Titik Kritis
  Kehalalan Produk Turunan Hewani", Jurnal AKMEN Vol. 21 No. 1
  Agustus 2024, diakses 2026-12-07.
  https://e-jurnal.nobel.ac.id/index.php/akmen/article/download/4683/2703/12362
  Tingkat C `institutional`.
- `[EV-ID-000015]` — LPPOM MUI, "Wajib Halal Oktober 2026:
  7 Kelompok Produk Ini Wajib Bersertifikat", diterbitkan
  31 Agustus 2026, diperbarui 15 Oktober 2026, diakses
  2026-12-07. https://halalmui.org/wajib-halal-oktober-2026-kelompok-produk/
  Tingkat B `primary_entity`. Dipakai hanya untuk daftar titik
  kritis BTP; tanggal tenggatnya tidak dipakai (lihat konflik
  di atas).

Tiga sumber internal di daftar sumber laporan riset Domain 2
("Laporan Riset: Jawaban Domain 2 WIH", "Laporan Riset
Lanjutan: Pendalaman Domain 2 Proses Halal WIH", "Daftar
Pertanyaan Riset Knowledge Base — WIH") **tidak dipakai
sebagai EV**, karena tidak ada URL dan dokumennya tidak dibuka
dalam penyusunan draf ini.

Tidak ada sumber Tingkat E (media sosial/forum) yang dipakai
sebagai dasar verifikasi.

## Riwayat Perubahan

- `2026-12-07`: Draf awal disusun oleh `muse.ai` dari Laporan
  Riset Knowledge Base WIH Domain 2, status `draft`,
  `verification_status: unverified`, menunggu tinjauan kurator
  manusia (Ibrahim Aji).
* `2026-12-14`: Frontmatter dirapikan ke template knowledge base (tpl-11/tpl-12) oleh `muse.ai`; nomor KB usulan menunggu penetapan kurator.
