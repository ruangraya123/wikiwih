---
# === BAGIAN A: IDENTITAS ARTIKEL PANDUAN PROSES (Knowledge Base) ===
# Template: _templates/tpl-12-panduan-proses.md (dirapikan 2026-12-14). Artikel knowledge base,
# bukan entitas ERE. Nomor KB di bawah adalah USULAN agen; kurator menetapkan final.
id: "KB-ID-000003"
title: "Proses Halal, Regulasi, dan Keterlacakan Digital Rantai Pasok"
description: "Artikel ini menjelaskan kerangka proses halal, regulasi, dan keterlacakan digital rantai pasok di Wiki Industri Halal (WIH) untuk Domain 2, Proses Halal dan…"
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
  - "EV-ID-000016"
  - "EV-ID-000017"
  - "EV-ID-000018"
  - "EV-ID-000019"
  - "EV-ID-000020"
  - "EV-ID-000021"
  - "EV-ID-000022"
  - "EV-ID-000023"
evidence_quality: primary_official
curation_status: curated
curated_by: "Tim Gerakan Konsumen Jadi Produsen (GKJP)"

# === BAGIAN D: TATA KELOLA & AKSES ===
access_level: public
publication_status: published
created_by: "muse.ai"
created_at: "2026-12-08T00:00:00Z"
updated_at: "2026-12-14T00:00:00Z"
---

# Proses Halal, Regulasi, dan Keterlacakan Digital Rantai Pasok

## Ringkasan Netral

Artikel ini menjelaskan kerangka proses halal, regulasi, dan
keterlacakan digital rantai pasok di Wiki Industri Halal (WIH)
untuk Domain 2, Proses Halal dan Keterlacakan, berdasarkan
dokumen sumber `wih-domain-02-proses-halal-dan-keterlacakan__1.md`
(Panduan Riset Proses Halal, Regulasi, dan Keterlacakan Digital
Rantai Pasok, Domain 02 WIH).

Artikel ini melengkapi — bukan menggantikan secara otomatis —
draf panduan sebelumnya di folder yang sama,
`keterlacakan-rantai-pasok-halal-empat-simpul.md` (2026-12-07).
Draf sebelumnya memetakan empat simpul keterlacakan; draf ini
memperluasnya ke perizinan cold storage, dekonstruksi bahan
kritis Level 1–2, keterlacakan digital, serta tata kelola
pengakuan global dan penahapan PP 40/2026. Kurator memutuskan
apakah keduanya dipertahankan terpisah, digabung, atau salah
satu menggantikan yang lain.

Artikel ini bersifat knowledge base: netral, faktual, dan bisa
ditelusuri ke sumbernya. Artikel ini bukan penentu status
kehalalan produk apa pun. WIH bukan lembaga sertifikasi, bukan
LPH/auditor, dan bukan bagian dari BPJPH. Bagian yang hanya
berasal dari dokumen sumber dan belum dibuka sumber primernya
ditandai secara eksplisit sebagai **belum terverifikasi** —
bukan sebagai fakta.

## 1. Perizinan Usaha, PB UMKU, dan Rantai Dingin Halal (KBLI 52102)

Fasilitas gudang dingin (*cold storage*) di bawah **KBLI 52102**
(Aktivitas Cold Storage / Aktivitas Gudang Dingin) memikul
tanggung jawab ganda: memenuhi Perizinan Berusaha Untuk
Menunjang Kegiatan Usaha (PB UMKU) sektoral sesuai komoditas
yang disimpan dan menjaga integritas halal jasa penyimpanan.
Kode 52102 tetap digunakan pada KBLI 2025. [EV-ID-000011]

**Tanda Daftar Gudang (TDG)** adalah bukti pendaftaran gudang
yang diberikan kepada pemilik gudang, dan pengajuannya
ditempatkan sebagai salah satu PB UMKU melalui OSS, dengan
rujukan Lampiran II Permendag No. 33 Tahun 2025.
[EV-ID-000021 — ringkasan sekunder; teks primer Permendag
33/2025 belum dibuka penuh dalam penyusunan draf ini.]

Dokumen sumber mencatat delapan PB UMKU berbasis komoditas
untuk KBLI 52102, meliputi SMKPO di Sarana Peredaran (BPOM
untuk pangan olahan), NKV dan Registrasi Produk Hewan (produk
hewan), SKP, HACCP, dan Sertifikat Penerapan Distribusi Ikan
(perikanan), serta SPPB-PSAT (pangan segar asal tumbuhan).
Daftar ini **belum terverifikasi** satu per satu dari portal
OSS-RBA — kurator perlu mengeceknya sebelum dipakai sebagai
fakta.

**Konflik yang belum diselesaikan:** dokumen sumber menyatakan
KBLI 52102 berisiko Menengah Rendah untuk skala Mikro/Kecil
dan Menengah Tinggi untuk skala Menengah/Besar di bawah
PP No. 28/2025. Pencarian 2026-12-08 menemukan sumber lain
yang menyatakan tingkat risiko Rendah untuk semua skala.
Artikel ini **tidak menegaskan** tingkat risiko KBLI 52102.
Kurator perlu memeriksa lampiran PP 28/2025 secara langsung.

**Kewajiban sertifikasi halal jasa penyimpanan:** BPJPH
mengategorikan KBLI 52102 sebagai jasa penyimpanan dalam
rantai pasok wajib halal. Berdasarkan PP No. 40 Tahun 2026,
kewajiban bagi jasa terkait makanan, minuman, dan hasil
sembelihan selain jasa penyembelihan untuk usaha menengah
dan besar dimulai pada **18 Oktober 2028** (penahapan hingga
17 Oktober 2028). Lihat §5 untuk tabel penahapan lengkap.

**Parameter suhu dan pengendalian termal — belum
terverifikasi:** dokumen sumber menyebut integritas termal
mencegah pencairan produk beku yang memicu cairan eksudat
sebagai bahaya kontaminasi silang, serta menyebut standar
GSO 2055-1, OIC/SMIIC 1:2019, UAE.S 2055-1, dan MS 2400-1
dengan *multi-sensor dataloggers*, sensor IoT *real-time*,
segregasi baki penampung kondensasi, dan selimut termal
reflektif saat bongkar muat di *tarmac* bersuhu melebihi
50°C. Tidak ada angka batas suhu spesifik (°C) per kategori
ruang dingin vs. ruang beku dalam dokumen sumber, dan
standar-standar itu belum dibuka dari sumber primer dalam
penyusunan draf ini. Jangan memakai rincian ini sebagai
fakta sebelum kurator membukanya.

**Pencatatan dan dokumentasi wajib — belum terverifikasi
penuh:** dokumen sumber menyebut Catatan Penyimpanan Bahan
dan Produk (Lampiran 11 SJPH), Catatan Distribusi/Penjualan
Produk (Lampiran 14 SJPH), catatan pencucian antar-*batch*
bila memakai *shared facility*, prinsip integritas data
ALCOA (*Attributable, Legible, Contemporaneous, Original,
Accurate*), alur stok FIFO/FEFO, sertifikat pencucian
kontainer, catatan *Pre-Trip Inspection* (PTI), segel baut
pengaman bernomor seri, pemindaian *barcode* di *cross-dock*,
WMS *put-away locks*, *blockchain-backed custody logs*,
Sertifikat Kebersihan dan Kesiapan kapal curah dari *marine
surveyor* (memastikan *prior cargo* bebas *lard*/*tallow*),
serta Sertifikat Validasi *Samak* yang ditandatangani
*Internal Halal Officer* bila terjadi paparan
*Najis al-Mughallazah*. Semua itu dicatat dari dokumen
sumber saja; Manual SJPH / lampirannya belum dibuka penuh
dalam penyusunan draf ini.

**Audit dan verifikasi integritas — belum terverifikasi:**
dokumen sumber menyebut audit internal minimal 1 kali
setahun dalam Manual SJPH BPJPH dan 2 kali setahun dalam
kriteria HAS 23000 LPPOM MUI, kaji ulang manajemen tahunan,
*Annual Surveillance Audits* oleh lembaga sertifikasi
(MS 2400-1 dan OIC/SMIIC 17), serta verifikasi prosedur
*samak* lewat inspeksi fisik dan uji *rapid ATP surface
hygiene swabs*. Rincian itu belum dicek ke dokumen SJPH /
HAS 23000 primer.

## 2. Dekonstruksi Multi-Level Bahan Kritis

Bahan campuran seperti perisa (*flavor*), *premix*,
pengemulsi, enzim, dan media fermentasi tidak dapat dinilai
kehalalannya hanya dari nama generik pada label kemasan,
karena mengandung pelarut, bahan pembawa (*carrier*), dan
bahan penolong yang tidak tertulis di label. Produk yang
menggunakan bahan-bahan berisiko ini wajib menempuh
**jalur reguler** untuk diaudit oleh Lembaga Pemeriksa
Halal (LPH). Pernyataan jalur reguler ini dicatat dari
dokumen sumber; kurator perlu mengecek rujukan regulasinya.

### 2.1 Perisa: Sumber Bahan dan Pelarut Khamr vs. Non-Khamr

Penelusuran dilakukan melalui dokumen teknis produsen,
pemetaan nomor indeks CAS terhadap *Halal Positive List*
(SK12 LPPOM / KMA 1360/2021), dan uji laboratorium (FTIR,
GC-MS, *Real-Time PCR* DNA spesies). Rincian metode itu
dicatat dari dokumen sumber dan **belum terverifikasi**
dari sumber primer.

**Fatwa MUI — terverifikasi dari situs MUI:** Fatwa MUI
No. 11 Tahun 2009 tentang Hukum Alkohol membedakan khamr
dan alkohol — setiap khamr mengandung alkohol, tetapi tidak
semua alkohol dikategorikan sebagai khamr. Fatwa MUI
No. 10 Tahun 2018 tentang Produk Makanan dan Minuman yang
Mengandung Alkohol/Etanol menetapkan minuman dengan kadar
alkohol/etanol lebih dari 0,5% dikategorikan sebagai khamr,
sehingga najis dan haram. Alkohol/etanol hasil industri
khamr hukumnya haram dan najis; alkohol/etanol hasil
industri non-khamr (sintesis kimiawi dari petrokimia atau
fermentasi non-khamr) tidak najis dan boleh dipakai dalam
proses produksi bila secara medis tidak membahayakan.
[EV-ID-000020]

Catatan penting dari sumber fatwa: angka 0,5% itu adalah
batas untuk **minuman** — bukan ketentuan umum untuk semua
makanan. Dokumen sumber menyatakan kadar etanol pada produk
akhir **minuman** kurang dari 0,5%, dan kadar di perisa
umumnya 2–5% dengan dosis di produk eceran 1–2%; angka
kadar perisa itu dicatat dari dokumen sumber saja dan belum
terverifikasi.

Bahan nabati/non-hewani dibuktikan dengan surat pernyataan
bebas bahan hewani (dan *Statement of Pork-Free Facility*
untuk asam lemak Level 1), sedangkan bahan dari hewan
sembelihan atau enzim hewani wajib disertai sertifikat
halal yang diakui. Perisa alami masa lalu dapat memakai
sekresi hewan (*civet, musk oil, ambergris, castoreum*)
yang kini banyak digantikan senyawa sintesis (*civetone,
ambroxol, muscone*). Rincian ini dicatat dari dokumen
sumber.

**Studi kasus dokumen SJPH — belum terverifikasi:** kasus
Perisa Daging (TDS, diagram alir, surat konsistensi Level 1,
sertifikat halal untuk komponen Level 2, pernyataan sumber
protein dan enzim penghidrolisis, surat konsistensi enzim
untuk *carrier* maltodekstrin) dan Perisa Vanila Cair
(diagram alir ekstraksi, surat produsen etanol non-khamr
dan bebas babi, pernyataan bebas bahan hewani untuk
gliserol Level 1 / triasetin Level 2), dicatat pada
Lampiran 5 (Daftar Bahan Halal), dipetakan per produk pada
Lampiran 6, dikontrol kedatangannya pada Lampiran 8, dan
perubahan pemasok/bahan diajukan persetujuan tertulis
melalui Lampiran 15. Manual SJPH belum dibuka penuh dalam
penyusunan draf ini.

### 2.2 Pengemulsi dan Alur Keputusan Seleksi Pemasok

Pengemulsi seperti **E471, E472**, ester sorbitol dengan
asam lemak (**polisorbat 20, 40, 80**), lesitin, dan
**gliserol/gliserin** memiliki gugus lipofilik berbasis
asam lemak (umumnya C16+) yang berpotensi berasal dari
minyak nabati atau lemak hewani (*lard, tallow*, hasil
samping sabun/biodiesel) serta diproses secara enzimatis.

Alur keputusan berjenjang menurut dokumen sumber
(**belum terverifikasi** dari sumber primer):

1. **Tahap 1 — *Positive List*:** bila bahan tercantum
   pada *Halal Positive List* dan memakai nama kimia yang
   sama, tidak wajib dokumen pendukung; bila memakai nama
   dagang berbeda, wajib melampirkan spesifikasi bahan.
2. **Tahap 2 — Validasi sertifikat halal pemasok:**
   lembaga penerbit diakui BPJPH (atau LHLN MRA
   teregistrasi di SIHALAL), masa berlaku aktif, varian /
   kode produk tercantum di lampiran sertifikat, serta nama
   produk, merek, produsen, dan negara asal pada kemasan
   cocok persis.
3. **Tahap 3 — Penelusuran dokumen teknis (bila belum
   bersertifikat halal):** TDS dan diagram alir dari
   produsen asli. Sumber babi/turunannya langsung ditolak;
   sumber hewan sembelihan atau enzim hewani wajib memiliki
   sertifikat halal yang diakui (Level 1 maupun Level 2);
   sumber nabati/non-hewani Level 1 wajib dilengkapi surat
   pernyataan bebas bahan hewani dan *Statement of
   Pork-Free Facility* dari **produsen asam lemak asli**
   (bukan distributor/*supplier*).
4. **Tahap 4 — Penguncian SJPH:** bahan baru atau bahan
   lama yang berganti produsen wajib memperoleh persetujuan
   tertulis BPJPH dan LPH (Lampiran 15) sebelum digunakan
   dan diperiksa saat kedatangan (Lampiran 8).

Dokumen sumber membahas E471, E472, polisorbat, lesitin,
dan gliserol secara spesifik, tetapi belum merinci satu
per satu seluruh kode dalam rentang E470–E495 maupun
kode E422 secara eksplisit.

### 2.3 Enzim dan Media Pertumbuhan Fermentasi

Enzim dan media pertumbuhan merupakan bahan penolong yang
umumnya tidak muncul di label produk akhir. Klasifikasi
menurut dokumen sumber (**belum terverifikasi** dari sumber
primer):

- **Enzim hewani** (mis. *rennet* abomasum sapi atau enzim
  pankreas) wajib memiliki sertifikat halal yang diakui.
- **Enzim tanaman** (mis. papain/bromelin) memerlukan surat
  pernyataan bebas bahan hewani dari produsen enzim.
- **Enzim isolat mikrobial** wajib memenuhi syarat Bahan
  Mikrobial Level 1: pernyataan kultur non-rekayasa genetika
  atau materi genetik non-haram/non-manusia, isolat awal
  bebas darah/babi/kotoran, media pertumbuhan bebas bahan
  hewani, *Statement of Pork-Free Facility* dari produsen
  asli, bebas hewani untuk bahan penolong seperti *antifoam*,
  karbon aktif bukan tulang hewan, dan resin penukar ion
  bebas gelatin babi. Bila enzim berada di Level 2 (mis.
  penghidrolisis pati/protein), produsen Level 1 wajib
  menerbitkan surat konsistensi penggunaan enzim.

**Media pertumbuhan (bebas pepton darah/babi):** pepton
daging babi dilarang mutlak, sedangkan pepton sapi wajib
berasal dari sapi sembelihan syar'i bersertifikat halal.
Tripton/pepton kasein memiliki dua titik kritis: enzim
*rennet* penggumpal susu dan enzim pankreas penghidrolisis
kasein (kerap berasal dari babi). Formulasi halal
memprioritaskan pepton nabati atau khamir (*Soy, Rice, Pea,
Yeast Peptone*) yang tetap wajib dilengkapi pernyataan
bebas hewani yang mencakup sumber protein sekaligus
*hydrolyzing agent*-nya. Media juga wajib bebas darah,
serum, kuning telur, dan garam empedu/empedu sapi.

**Studi kasus industri — belum terverifikasi:** produksi
Asam Hialuronat (AH) fermentasi mikroba (*Streptococcus
zooepidemicus* atau *Bacillus subtilis*) dengan enam titik
audit, serta probiotik, yogurt, dan keju — media perbanyakan
kultur starter memprioritaskan pepton nabati/khamir atau
media jadi bersertifikat halal LHLN (dokumen sumber menyebut
seri berkode H bersertifikat THIDA nomor 116 di direktori
BPJPH), sementara produk samping keju (laktosa, *sweet whey
protein*, kasein) wajib didukung sertifikat halal dari
lembaga terekognisi. Tidak ada daftar lengkap merek dagang
media kultur bersertifikat halal selain contoh itu dalam
dokumen sumber.

## 3. Keterlacakan Digital End-to-End

Arsitektur yang digambarkan dokumen sumber adalah integrasi
sensor IoT (suhu/lingkungan) dan *permissioned blockchain*
berbasis *smart contracts*, dipadukan dengan kode QR/RFID
di tingkat fisik serta portal otoritas (SIHALAL BPJPH)
sebagai jangkar kepercayaan hukum.

**Angka efektivitas simulasi — TIDAK terverifikasi, jangan
dipakai sebagai fakta:** dokumen sumber mengutip simulasi
*Design Science Research* pada jaringan logistik protein
global dengan 300 *node* (Rasul & Rinaldi, 2026) dengan
klaim pelacakan 7 hari menjadi kurang dari 30 menit,
*paperwork* turun 85%, akurasi deteksi penyimpangan IoT
99,8%, *throughput* 350 transaksi per detik dengan latensi
kurang dari 2 detik, dan kepercayaan konsumen naik 89%.
Pencarian pada 2026-12-08 **tidak menemukan** publikasi
dengan judul / penulis / angka itu. Artikel ini tidak
memberi EV untuk klaim tersebut. Kurator wajib menemukan
sumber primernya sebelum angka apa pun dipakai — atau
menghapusnya.

Yang dapat dicatat secara umum, dari literatur yang dibuka
dalam pencarian: teknologi digital seperti blockchain, QR,
dan IoT dipakai untuk meningkatkan efisiensi dan transparansi
pengawasan rantai pasok halal hulu-ke-hilir — tetapi itu
adalah temuan kualitatif umum, bukan pembuktian angka
simulasi di atas.

**Pencegahan klaim *self-declared*:** Pasal 4A UU No. 6/2023
mengatur skema *self-declare* UMK, tetapi pelaku usaha tetap
wajib mengunggah matriks bahan dan melewati verifikasi
Pendamping PPH. *Immutable audit trail* menutup celah
pemalsuan pada sistem kertas tradisional dengan mengunci
riwayat pemasok hulu secara permanen, menautkan pengesahan
digital lembaga sertifikasi sebagai *trusted anchor* langsung
ke *batch* produk (diakses via QR/RFID), serta mengotomatiskan
aturan kepatuhan melalui *smart contracts* (*"Halal by
Design"*). Namun hak input dan validasi wajib dibatasi hanya
bagi otoritas resmi agar tidak menciptakan **"ilusi
kepercayaan"** akibat mengunci data yang belum terverifikasi.
Rincian Pasal 4A dan mekanisme ini dicatat dari dokumen
sumber dan **belum dicek** ke teks UU 6/2023 dalam
penyusunan draf ini.

**Interoperabilitas dan kepemilikan data — sebagian dari
dokumen sumber, belum terverifikasi penuh:** sinkronisasi
nasional digambarkan melalui integrasi *real-time* OSS-RBA
dan SIHALAL (NIB/KBLI), penerusan ID Izin via *Single
Sign-On* (SSO) ke portal BPOM (e-Reg RBA/e-Sertifikasi),
serta alur STTD antara SIHALAL dan sistem LPH (mis.
CEROL-SS23000). Pada kerja sama lintas negara (MRA
BPJPH–LHLN) dan maklon, literatur yang dirujuk dokumen
sumber merekomendasikan format sertifikat digital bersama,
skema data bersama, serta *privacy-preserving analytics* /
*federated learning* untuk melindungi rahasia dagang.

Pembagian penguasaan data menurut dokumen sumber:
**Produsen bahan asli** menerbitkan spesifikasi, CoA, dan
*Statement of Pork-Free Facility*; **Pemilik merek maklon**
memegang hak atas Manual SJPH, Sertifikat Halal produk, dan
izin edar BPOM MD; **Pabrik maklon** mengelola catatan lini
harian, penggunaan bahan riil, dan pencucian; **Operator
logistik / *cold storage*** mengelola catatan gudang,
telematika suhu, PTI, dan log serah terima; **BPJPH & LPH**
mengelola basis data SIHALAL, sertifikat digital berkode QR,
dan laporan hasil pemeriksaan; **LHLN** mengelola sertifikat
asal dan lampiran daftar produknya. Kerangka hukum tunggal
kepemilikan data lintas simpul belum seragam — itu dicatat
sebagai celah, bukan fakta hukum.

**Biaya dan hambatan adopsi — belum ada angka TCO:**
investasi awal *blockchain*, sensor IoT, konektivitas,
pelatihan SDM, dan keamanan siber masih berat bagi UMK,
dan bukti empiris mengenai *Total Cost of Ownership* (TCO)
bagi UKM masih terbatas. Hambatan tambahan: fragmentasi
pencatatan manual di hulu, literasi digital, ketidakjelasan
*data ownership*, serta perbedaan regulasi antarnegara.
Solusi yang direkomendasikan dokumen sumber: model
keterlacakan berbiaya rendah (*low-cost traceability*)
bertahap bagi UMK melalui kode QR terverifikasi, digitalisasi
modular mulai dari simpul bernilai tinggi, serta pemanfaatan
infrastruktur digital bersama dan kemitraan industri.
Tidak ada angka nominal biaya implementasi (Rp/USD) dalam
dokumen sumber.

## 4. Tata Kelola Pengakuan Global: MRA, RA, LHLN, dan RSHLN

### 4.1 MRA BPJPH–IMANOR Maroko

Pada 20 Mei 2026, BPJPH menandatangani MRA dengan Moroccan
Institute of Standardization (IMANOR) Kerajaan Maroko sebagai
pengakuan timbal balik sertifikat halal kedua negara. MRA
ditandatangani oleh Kepala BPJPH Ahmad Haikal Hasan dan Duta
Besar Kerajaan Maroko untuk Indonesia Redouane Houssaini, di
Kantor BPJPH Jakarta. [EV-ID-000008]

Pada hari yang sama, 20 Mei 2026, BPJPH juga menandatangani
RA dengan WHAD Italian Halal Certification Center, Global
Halal Systems France, GL Halal Center Korea, FUIN Halal
Certification Center China, dan Shanghai Museling Testing
and Certification. [EV-ID-000008]

**Tindak lanjut — terverifikasi sebagian:** pada 9 Juli 2026,
Wakil Menteri Perdagangan Dyah Roro Esti menerima Wakil
Menteri Perdagangan Maroko Omar Hejira di Jakarta; kedua
belah pihak membahas MRA BPJPH–IMANOR 20 Mei 2026 sebagai
tonggak pengaktifan kembali perundingan *Preferential Trade
Agreement* (PTA) Indonesia–Maroko. [EV-ID-000022 — liputan
sekunder; rincian delegasi 9–10 Juli 2026 dalam dokumen
sumber (IMANOR, ASMEX, FENAGRI, AMDIE, Morocco Foodex)
belum terverifikasi satu per satu.]

### 4.2 Audit, Daftar, dan Masa Berlaku LHLN

Pada H20 Summit 2025, 15–17 November 2025 di Johannesburg,
Afrika Selatan, BPJPH menerbitkan Recognition Agreement bagi
31 Lembaga Halal Luar Negeri (LHLN) dari 21 negara. Forum itu
dihadiri 233 peserta dari 49 negara. [EV-ID-000009]

Daftar lengkap rincian 31 LHLN penerima RA itu **belum
terverifikasi** dalam penyusunan draf ini — artikel BPJPH
yang dibuka tidak memuat daftar namanya. Dokumen sumber
menyebut seluruh LHLN aktif (tercatat 127 LHLN di portal
publik) beserta ruang lingkup dan tanggal kedaluwarsanya
(sekitar 2028–2030) dipublikasikan di direktori Data LHLN
BPJPH (`bpjph.halal.go.id/cari/lembaga-halal-luar-negeri`).
Angka 127 itu dicatat dari dokumen sumber dan belum dicek
langsung ke direktori tersebut dalam penyusunan draf ini.

**Peraturan BPJPH No. 3 Tahun 2023 — teks dibuka:**
peraturan ini mengatur Pedoman Akreditasi dan/atau Penilaian
Kesesuaian LHLN. LHLN dapat didirikan oleh pemerintah atau
lembaga keagamaan Islam negara setempat, bersifat mandiri,
dan penetapan saling pengakuan dilakukan melalui akreditasi
dan/atau penilaian kesesuaian melalui asesmen, pemeriksaan,
dan penandatanganan MRA. LHLN wajib memiliki akreditasi
sebagai lembaga sertifikasi halal berdasarkan ISO/IEC 17065;
bila di negaranya tidak ada lembaga akreditasi, LHLN
diakreditasi tim akreditasi LPH. [EV-ID-000017]

Dokumen sumber merinci tahapan: permohonan di SIHALAL,
verifikasi dokumen, asesmen *on-desk*, asesmen lapangan
(*on-site* terhadap legalitas, minimal 3 anggota dewan
syariah/ulama berijazah S1 keagamaan Islam, minimal 3
auditor halal Muslim berijazah S1 bersertifikat kompetensi,
serta akses laboratorium ISO 17025), perbaikan CAPA, dan
penandatanganan MRA/RA, dilanjutkan surveilans berkala dan
asesmen penyaksian (*witness*). Rincian jumlah personel dan
tahapan itu dicatat dari dokumen sumber / lampiran peraturan
dan **belum dicek pasal per pasal** dalam penyusunan draf ini.
Demikian pula klaim masa berlaku akreditasi/penilaian
kesesuaian LHLN **4 tahun** (wajib diperpanjang minimal
60 hari kerja sebelum berakhir) — dicatat dari dokumen
sumber, perlu cek lampiran PerBPJPH 3/2023.

### 4.3 Pencabutan LPPH dan Keberlanjutan RSHLN Pasca-PP 40/2026

Sebelumnya, Peraturan BPJPH No. 4/2026 dan Kepkaban
No. 328/2026 mewajibkan **Laporan Pemastian Produk Halal
(LPPH)** — dokumen elektronik hasil pemeriksaan
pra-pengapalan di negara asal melalui empat lembaga
inspeksi (PT Sucofindo, PT Surveyor Indonesia, PT Anindya,
PT Mutu Agung Lestari) yang terhubung ke SINSW. Rincian
lembaga inspeksi dan SINSW itu dicatat dari dokumen sumber
dan belum dibuka sumber primernya.

Melalui **Pasal II angka 1 huruf b PP No. 40/2026**
(berlaku 14 Oktober 2026), ketentuan pemastian kesesuaian
produk halal luar negeri dalam Peraturan BPJPH No. 4/2026
tersebut **resmi dicabut dan dinyatakan tidak berlaku**.
Pencabutan ini kini dikuatkan oleh beberapa analisis hukum
sekunder yang independen dan sepakat: AHK/EKONID dan
PureGlobal sama-sama menyatakan Pasal II angka 1 huruf b
mencabut ketentuan pemastian kesesuaian produk halal luar
negeri dalam PerBPJPH 4/2026, dan Pasal II angka 1 huruf a
mengarahkan peraturan pelaksana PP 42/2024 disesuaikan.
[EV-ID-000016, EV-ID-000023]

**Catatan kehati-hatian yang tetap berlaku:** teks resmi
penuh PP 40/2026 dari JDIH **belum dibuka** dalam
penyusunan draf ini. EV-000016 dan EV-000023 adalah
koroborasi sekunder, bukan bukti primer. Kurator tetap
perlu memeriksa teks JDIH sebelum bagian ini dipakai
sebagai fakta hukum definitif.

Mekanisme **Registrasi Sertifikat Halal Luar Negeri
(RSHLN)** tetap berjalan di SIHALAL berdasarkan PP
No. 42/2024 Pasal 147, **Keputusan Kepala BPJPH No. 221
Tahun 2025** (biaya Rp 800.000 per sertifikat per pengajuan,
pembaruan 60 hari sebelum habis, daftar barang ber-HS Code
8 digit, serta aturan *co-label*), dan **Surat Edaran
BPJPH No. 2 Tahun 2026** (mekanisme penentuan kategori
produk yang belum tercantum eksplisit dalam daftar wajib
halal/pengecualian). [EV-ID-000018, EV-ID-000019]

Biaya Rp 800.000 itu terverifikasi dari Panduan RSHLN
BPJPH (cmsbl.halal.go.id). SE BPJPH No. 2/2026 terverifikasi
dari daftar JDIH BPJPH: ditetapkan 20 Februari 2026,
ditandatangani Ahmad Haikal Hasan, tentang Mekanisme
Penentuan Kategori Produk dalam Registrasi SHLN untuk
produk yang belum tercantum. Rincian Pasal 147 dan
aturan *co-label* dicatat dari dokumen sumber dan perlu
cek teks primer.

## 5. Penahapan Wajib Halal Pasca-PP 40/2026

Landasan hukum yang dipakai artikel ini adalah UU No. 33
Tahun 2014, PP No. 42 Tahun 2024, dan PP No. 40 Tahun 2026.
[EV-ID-000001, EV-ID-000002, EV-ID-000003]

PP No. 40 Tahun 2026 ditetapkan dan diundangkan
14 Oktober 2026, berlaku sejak diundangkan, LN RI Tahun
2026 No. 156, Tambahan LN No. 7202. Pemerintah menyesuaikan
tenggat wajib halal tahap kedua (yang sebelumnya diproyeksikan
berlaku serentak pada 18 Oktober 2026) untuk memberi waktu
kesiapan bagi pelaku usaha (khususnya UMK), kapasitas LPH,
Auditor Halal, Pendamping PPH, infrastruktur, rantai pasok,
serta penyelesaian MRA, tanpa mengubah prinsip wajib halal.

Tabel berikut disalin dari dokumen sumber; penahapan per
kelompok produk perlu ditetapkan kurator dari teks
PP 40/2026 sebelum dipakai sebagai fakta umum:

| Kelompok Produk / Jasa & Skala Usaha | Ketentuan Berlaku Pasca-PP 40/2026 |
| :--- | :--- |
| Makanan, minuman, hasil sembelihan, & jasa penyembelihan — Usaha Menengah & Besar | Tetap wajib sejak 18 Oktober 2024 |
| Makanan, minuman, hasil sembelihan, & jasa penyembelihan — UMK | Diperpanjang s.d. 17 Oktober 2028 |
| Jasa terkait makanan, minuman, & hasil sembelihan (selain penyembelihan, mis. penyimpanan & distribusi) — Usaha Menengah & Besar | Dimulai 18 Oktober 2028 (penahapan s.d. 17 Oktober 2028) |
| Produk luar negeri (impor): makanan, minuman, hasil sembelihan, & jasa penyembelihan | Dimulai 18 Oktober 2028 (mempertimbangkan penyelesaian MRA) |
| Obat bahan alam, obat kuasi, & suplemen kesehatan | Diperpanjang s.d. 17 Oktober 2028 |
| Kosmetik, produk kimiawi, & produk rekayasa genetik | Diperpanjang s.d. 17 Oktober 2028 |
| Barang gunaan (sandang, penutup kepala, aksesori, PKRT, peralatan rumah tangga, perlengkapan ibadah Islam, alat tulis, perlengkapan kantor) | Diperpanjang s.d. 17 Oktober 2028 |
| Alat kesehatan kelas risiko A | Diperpanjang s.d. 17 Oktober 2028 |
| Obat bebas & obat bebas terbatas | Tetap s.d. 17 Oktober 2029 |
| Alat kesehatan kelas risiko B | Tetap s.d. 17 Oktober 2029 |
| Obat keras (kecuali psikotropika) | Tetap s.d. 17 Oktober 2034 |
| Alat kesehatan kelas risiko C | Tetap s.d. 17 Oktober 2034 |

Pasal 161 ayat (2) menetapkan penahapan jasa terkait
kelompok produk non-pangan mengikuti jadwal penahapan
masing-masing produknya, dan Pasal 161 ayat (3) tetap
memperbolehkan pelaku usaha mengajukan sertifikat halal
lebih awal sebelum masa penahapan berakhir. Rincian pasal
ini dicatat dari dokumen sumber.

## 6. Implementasi Nyata

Satu contoh implementasi yang terverifikasi dari sumber
BPJPH yang dibuka: Yongma Logistic, perusahaan logistik
asal Korea Selatan, memperoleh sertifikat halal Indonesia
dengan lingkup jasa penyimpanan dan distribusi, melalui
lembaga sertifikasi halal GL Halal Certification Center
yang memiliki kerja sama pengakuan dengan BPJPH. Kepala
BPJPH Ahmad Haikal Hasan menyatakan hal itu pada
1 Desember 2026. [EV-ID-000010]

Klaim lain dalam dokumen sumber — PT Sreeya Sewu Indonesia
mengadopsi teknologi Halal Blockchain bekerja sama dengan
HARA — **tidak dimasukkan sebagai fakta di artikel ini**,
karena tidak ada sumber primer dengan URL yang dibuka dalam
penyusunan draf ini.

## 7. Tata Kelola Status Data

WIH memisahkan dua dimensi status, karena keduanya mengukur
objek yang berbeda:

**Status verifikasi entitas WIH** — `verified` |
`self_declared` | `secondary_source` | `unverified` |
`disputed` | `outdated`. `verified` hanya bila data entitas
telah diperiksa penuh oleh tim kurator WIH berdasarkan
bukti Tingkat A/B.

**Status sertifikat halal BPJPH/LHLN** — `active` |
`expired` | `revoked` | `suspended` | `not_found` |
`unknown`.

Sebuah perusahaan dapat memiliki entitas berstatus
`verified` karena profilnya valid, namun sertifikat halalnya
berstatus `expired` karena sedang perpanjangan administrasi.
Penggabungan kedua status akan menimbulkan kerancuan hukum
dan informasi.

## 8. Keterkaitan dengan Pilar Green, Halal, dan Youth

Bagian ini adalah framing IPPH Global / WIH dari dokumen
sumber, bukan klaim dari sumber primer yang dibuka:

- **Green:** substitusi bahan berbasis nabati (pepton
  nabati/khamir, asam hialuronat fermentasi mikroba)
  mengurangi ketergantungan pada ekstraksi hewan; pemantauan
  IoT suhu *real-time* dan pencatatan *blockchain* diklaim
  memangkas dokumen kertas — angka 85% itu termasuk klaim
  simulasi yang belum terverifikasi di §3, jangan dipakai
  sebagai fakta. Prinsip *halalan thayyiban* mendorong bahan
  pengemas ramah lingkungan dan proses yang tidak mencemari
  lingkungan.
- **Halal:** kehalalan dijaga dari verifikasi bahan baku
  hulu, dekonstruksi bahan kimia BTP, hingga penanganan
  fasilitas manufaktur dan armada distribusi; mencegah
  kontaminasi silang dan klaim halal sepihak tanpa bukti.
- **Youth:** generasi muda sebagai konsumen kritis yang
  mampu memeriksa ketertelusuran produk, serta pelibatan
  melalui program edukasi universitas dan jaringan pemuda
  keagamaan untuk literasi JPH dan adopsi teknologi
  keterlacakan digital. Kebutuhan Auditor Halal, Penyelia
  Halal, dan Pendamping PPH untuk mengejar kesiapan UMK
  menuju tenggat 17 Oktober 2028 dicatat dari dokumen
  sumber. Contoh program yang disebut dokumen sumber —
  akademik farmasi UNIDA Gontor dan Majelis Subuh GenZi —
  **belum diverifikasi** dari sumber primer.

## Daftar Bukti dan Rujukan Primer

- `[EV-ID-000001]` — UU No. 33 Tahun 2014 tentang Jaminan
  Produk Halal, teks resmi via peraturan.go.id, diakses
  2026-12-07. Tingkat A `primary_official`. (Dipakai ulang
  dari draf sebelumnya.)
- `[EV-ID-000002]` — PP No. 42 Tahun 2024 tentang
  Penyelenggaraan Bidang Jaminan Produk Halal, JDIH BPK,
  ditetapkan/diundangkan/berlaku 17 Oktober 2024, LN 2024
  No. 229, TLN No. 6998, diakses 2026-12-07. Tingkat A
  `primary_official`. (Dipakai ulang.)
- `[EV-ID-000003]` — PP No. 40 Tahun 2026 tentang Perubahan
  atas PP 42/2024, dirangkum BSPJI Pontianak (Kemenperin),
  diperbarui 20 Oktober 2026, diakses 2026-12-07. Tingkat C
  `institutional`. (Dipakai ulang; teks JDIH penuh belum
  dibuka.)
- `[EV-ID-000008]` — BPJPH Kemenag RI, "BPJPH Teken Kerja
  Sama dengan Lembaga Halal Maroko, China, Korea, Italia,
  dan Prancis", 20 Mei 2026, diakses 2026-12-07.
  https://bpjph.halal.go.id/read/bpjph-teken-kerja-sama-dengan-lembaga-halal-maroko-china-korea-italia-dan-prancis
  Tingkat A `primary_official`. (Dipakai ulang.)
- `[EV-ID-000009]` — BPJPH Kemenag RI, "BPJPH Terbitkan
  Recognition Agreement untuk 31 Lembaga Halal Dunia pada
  H20 Summit 2025", 15–17 November 2025, diakses
  2026-12-07.
  https://bpjph.halal.go.id/read/bpjph-terbitkan-recognition-agreement-untuk-31-lembaga-halal-dunia-pada-h20-summit-202
  Tingkat A `primary_official`. (Dipakai ulang.)
- `[EV-ID-000010]` — BPJPH Kemenag RI, "Kepala BPJPH:
  Standar Halal Indonesia Perkuat Rantai Pasok Produk Halal
  Global", 1 Desember 2026, diakses 2026-12-07.
  https://bpjph.halal.go.id/read/kepala-bpjph-standar-halal-indonesia-perkuat-rantai-pasok-produk-halal-global
  Tingkat A `primary_official`. (Dipakai ulang.)
- `[EV-ID-000011]` — Kementerian Investasi / BKPM, OSS RBA,
  "Aktivitas Cold Storage (KBLI 52102)", diakses 2026-12-07.
  https://oss.go.id/kbli/detail/472ef97b-fe1f-4767-82f7-5df8c972fec8
  Tingkat A `primary_official`. (Dipakai ulang.)
- `[EV-ID-000016]` — AHK / EKONID, "Postponement of Halal
  Certification Obligations Until 2028 and Revocation of
  Halal Conformity Assurance", diakses 2026-12-08.
  https://indonesien.ahk.de/en/regulatory-radar/postponement-of-halal-certification-obligations-until-2028-and-revocation-of-halal-conformity-assurance
  Tingkat D `secondary_source`. Koroborasi sekunder untuk
  Pasal II angka 1 huruf b PP 40/2026 — bukan bukti primer.
- `[EV-ID-000017]` — Peraturan BPJPH No. 3 Tahun 2023
  tentang Pedoman Akreditasi dan/atau Penilaian Kesesuaian
  LHLN, teks peraturan (salinan PDF di BBIA), diakses
  2026-12-08.
  https://bbia.go.id/wp-content/uploads/2025/10/20.-Perkaban-3-Tahun-2023-Pedoman-Akred-LHLN.pdf
  Tingkat A `primary_official` (salinan teks peraturan).
- `[EV-ID-000018]` — BPJPH, Panduan Registrasi Sertifikat
  Halal Luar Negeri (RSHLN) melalui SIHALAL (Kepkaban
  No. 221/2025), PDF resmi BPJPH, diakses 2026-12-08.
  https://cmsbl.halal.go.id/uploads/Panduan_Registrasi_Sertifikat_Halal_Luar_Negeri_RSHLN_38c39bfa36.pdf
  Tingkat A `primary_official`. Biaya Rp 800.000 per
  sertifikat per pengajuan.
- `[EV-ID-000019]` — JDIH BPJPH, daftar dokumen hukum:
  Surat Edaran Kepala BPJPH No. 2 Tahun 2026 tentang
  Mekanisme Penentuan Kategori Produk dalam Registrasi
  SHLN, ditetapkan 20 Februari 2026, diakses 2026-12-08.
  https://staging-jdih.halal.go.id/jdih/klasifikasi/semua
  Tingkat A `primary_official` (daftar JDIH; teks SE
  belum dibuka penuh).
- `[EV-ID-000020]` — MUI, "Obat Mengandung Alkohol, Apakah
  Haram? Simak Keterangan Fatwa MUI", memuat Fatwa MUI
  No. 11/2009 dan No. 10/2018, diakses 2026-12-08.
  https://mui.or.id/baca/bimbingan/obat-mengandung-alkohol-apakah-haram-simak-keterangan-fatwa-mui
  Tingkat B `primary_entity`.
- `[EV-ID-000021]` — Prolegal, "TDG Setelah Akuisisi Cold
  Storage: Masih Berlaku?", merujuk Permendag 33/2025
  Lampiran II dan PP 29/2021 Pasal 61, diakses 2026-12-08.
  https://prolegal.id/tdg-setelah-akuisisi-cold-storage/
  Tingkat D `secondary_source`. Teks primer Permendag
  33/2025 belum dibuka penuh.
- `[EV-ID-000022]` — Faktual, "Terima Wakil Perdagangan
  Luar Negeri Maroko, Wamendag Roro: Masih Ada Ruang
  Memperluas Perdagangan dan Investasi", pertemuan
  9 Juli 2026, MRA BPJPH–IMANOR 20 Mei 2026, diakses
  2026-12-08.
  https://faktualid.com/ekonomi/aagwaa/i-maroko-wamendag-roro/
  Tingkat D `secondary_source`.
- `[EV-ID-000023]` — PureGlobal, "Indonesia Extends Class
  A Device Halal Phasing to 2028", PP 40/2026 Pasal II
  angka 1 huruf b mencabut ketentuan pemastian dalam
  PerBPJPH 4/2026, diakses 2026-12-08.
  https://www.pureglobal.com/news/indonesia-pp-40-2026-halal-certification-class-a-medical-devices
  Tingkat D `secondary_source`. Koroborasi sekunder kedua
  untuk pencabutan LPPH — bukan bukti primer.

Tidak ada sumber Tingkat E (media sosial/forum) yang dipakai
sebagai dasar verifikasi.

## Riwayat Perubahan

- `2026-12-08`: Draf awal disusun oleh `muse.ai` dari dokumen
  sumber `wih-domain-02-proses-halal-dan-keterlacakan__1.md`,
  status `draft`, `verification_status: unverified`, menunggu
  tinjauan kurator manusia (Ibrahim Aji).
* `2026-12-14`: Frontmatter dirapikan ke template knowledge base (tpl-11/tpl-12) oleh `muse.ai`; nomor KB usulan menunggu penetapan kurator.
