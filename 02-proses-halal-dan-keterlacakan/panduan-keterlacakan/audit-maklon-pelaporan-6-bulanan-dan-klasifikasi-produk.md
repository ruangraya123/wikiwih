---
# === BAGIAN A: IDENTITAS ARTIKEL PANDUAN ===
# Catatan template: tidak ada template khusus artikel panduan proses di
# _templates/ repo ruangraya123/wikiwih. Artikel ini memakai struktur
# terdekat yang tersedia, tpl-02-proses-halal-ingredient.md (dibaca ulang
# dari repo 2026-12-11, SHA 30609a50dde2764fedd3da009c0aea383eb731bc),
# dan menyesuaikannya hanya sejauh panduan mengizinkan. Template baru
# TIDAK dibuat. Artikel panduan ini BUKAN entri entitas, sehingga TIDAK
# diberi ID permanen entitas (bukan RG, IN, CE, CO, BR, PR, FC, OR, RL,
# atau EV). Lihat laporan serah terima untuk penjelasan.
id: ""
title: "Audit Maklon, Pelaporan 6 Bulanan, dan Klasifikasi Produk Wajib Halal"
entity_type: "process_guide"
domain: "proses_halal_dan_keterlacakan"

# === BAGIAN B: KETERLACAKAN & RISIKO KEHALALAN ===
traceability_checkpoints:
  - origin_verification
  - ingredient_breakdown
  - toll_manufacturing_assurance
  - halal_cold_chain_integrity
related_certificate_ids: []
related_company_ids: []

# === BAGIAN C: BUKTI & VERIFIKASI ===
# Penomoran EV melanjutkan draf Domain 2 sebelumnya (terakhir EV-ID-000023).
# EV-ID-000002 dan EV-ID-000003 dipakai ulang. Campuran tingkat bukti
# artikel ini adalah A, B, C, dan D; satu nilai evidence_quality di bawah
# tidak bisa mewakili campuran itu — lihat laporan serah terima.
evidence_ids:
  - "EV-ID-000002"
  - "EV-ID-000003"
  - "EV-ID-000024"
  - "EV-ID-000025"
  - "EV-ID-000026"
  - "EV-ID-000027"
  - "EV-ID-000028"
  - "EV-ID-000029"
  - "EV-ID-000030"
  - "EV-ID-000031"
  - "EV-ID-000032"
  - "EV-ID-000033"
  - "EV-ID-000034"
  - "EV-ID-000035"
  - "EV-ID-000036"
  - "EV-ID-000037"
evidence_quality: primary_official
verification_status: unverified
verified_by: ""
verification_date: ""

# === BAGIAN D: TATA KELOLA & AKSES ===
access_level: public
publication_status: draft
created_by: "muse.ai"
created_at: "2026-12-11T00:00:00Z"
updated_at: "2026-12-11T00:00:00Z"
---

# Audit Maklon, Pelaporan 6 Bulanan, dan Klasifikasi Produk Wajib Halal

## Ringkasan Netral

Artikel panduan ini merangkum pembahasan Day 3 Domain 2 Wiki Industri
Halal (WIH) dari dokumen sumber
`wih-domain-02-day3-audit-maklon-pelaporan-klasifikasi.md`: pengendalian
kepatuhan halal pada fasilitas maklon (jasa pengolahan), pelaporan
berkala 6 bulanan dan pelaporan perubahan komposisi bahan kepada BPJPH,
harmonisasi penahapan antara Keputusan Kepala BPJPH Nomor 382 Tahun 2026
dan PP Nomor 40 Tahun 2026, klasifikasi jenis produk wajib dalam
Keputusan Kepala BPJPH Nomor 387 Tahun 2026, batas kewajiban untuk bahan
B2B dan kelompok produk kimiawi/biologi/rekayasa genetik/barang gunaan,
penelusuran dokumen multi-level dan pengujian laboratorium produk
campuran, serta kerangka perubahan daftar pengecualian bahan dari KMA
Nomor 1360 Tahun 2021 ke Keputusan Kepala BPJPH Nomor 301 Tahun 2026.

Domain utama artikel ini adalah `02-proses-halal-dan-keterlacakan`,
dengan irisan `01-halal-dan-regulasi` untuk harmonisasi penahapan
2026–2028, sanksi administratif, dan daftar produk wajib serta bahan
yang dikecualikan.

Artikel ini bersifat knowledge base: netral, faktual, dan bisa
ditelusuri ke sumbernya. Artikel ini bukan penentu status kehalalan
produk apa pun. WIH bukan lembaga sertifikasi, bukan LPH/auditor, dan
bukan bagian dari BPJPH. Bagian yang hanya berasal dari dokumen sumber
dan belum dibuka teks primernya dalam penyusunan draf ini ditandai
sebagai **belum terverifikasi** dan dirinci di laporan serah terima.
Keputusan `verified`/`published` tetap di tangan kurator, Ibrahim Aji.

Artikel ini melengkapi draf panduan Domain 2 sebelumnya di folder yang
sama (`proses-sertifikasi-halal-reguler-bpjph.md`,
`keterlacakan-rantai-pasok-halal-empat-simpul.md`, dan
`proses-halal-dan-keterlacakan-digital-rantai-pasok.md`), bukan
menggantikannya secara otomatis. Kurator memutuskan hubungan antar
draf tersebut.

## 1. Audit Fasilitas Maklon: Tidak Ada Jalan Pintas

Menurut dokumen sumber, dalam regulasi teknis BPJPH (Keputusan Kepala
BPJPH Nomor 20 Tahun 2023, Nomor 78 Tahun 2023, Nomor 80 Tahun 2024, dan
Nomor 22 Tahun 2024) serta skema pemeriksaan LPH (FM-8.6.12 LPH BSPJI
Banjarbaru dan panduan Istana UMKM BPOM), tidak terdapat pengecualian
yang membebaskan auditor LPH dari memeriksa fasilitas maklon meskipun
pabrik penerima kontrak telah mengantongi sertifikat halal jasa
pengolahan. Pada pengajuan produk maklon, objek pemeriksaan tetap
mencakup bahan, proses, dan fasilitas produksi pihak ketiga, dan tarif
pemeriksaan LPH tetap dihitung per lokasi fasilitas produksi.
Sertifikat halal jasa maklon dan perjanjian komitmen sesuai masa
kontrak kerja sama berfungsi sebagai syarat pendukung, sedangkan
penyederhanaan audit hanya bersifat penghematan fokus pada bahan dan
fasilitas tambahan saat pengembangan produk atau mitra pada sertifikat
aktif. [EV-ID-000027, EV-ID-000028, EV-ID-000029, EV-ID-000030,
EV-ID-000032, EV-ID-000033]

### Empat risiko utama fasilitas multi-client

1. Kontaminasi silang antar-lini antara produk halal dan produk
   non-halal milik klien lain.
2. Penggunaan peralatan atau ruang penyimpanan bersama dengan bahan
   turunan hewani maupun etanol klien lain.
3. Bahan penolong tersembunyi yang tidak tertulis pada formula merek,
   seperti pelumas mesin (*grease*) dan bahan pembersih lini.
4. Perubahan operasional sepihak berupa pergantian pemasok atau
   pemindahan lokasi produksi.

### Mekanisme pengendalian risiko lintas pihak

- Manual SJPH yang ruang lingkupnya mencakup fasilitas maklon.
- Personel pabrik maklon sebagai pengawas operasional Penyelia Halal
  harian di bawah koordinasi kebijakan pemilik merek.
- Klausul kontrak terkait hak akses audit LPH dan pelaporan pergantian
  pemasok.
- Dokumentasi *shared facility*: daftar produk, bahan, proses
  pengolahan, serta bukti pencucian atau penyamakan antar-produksi.
- Audit internal serta kaji ulang manajemen minimal satu kali setahun.

### Empat objek yang tetap diperiksa auditor LPH

1. Daftar bahan baku dan bahan penolong riil yang digunakan di lini
   produksi.
2. Alur produksi serta mesin dan peralatan spesifik produk yang
   diajukan.
3. Tata letak dan pemisahan penyimpanan bahan maupun produk jadi.
4. Validitas prosedur pembersihan lini produksi antar-*batch* dan
   pengendalian perubahan (*change management*).

**Belum terverifikasi:** apakah ada kuota pengurangan *mandays* secara
numerik bagi mitra maklon yang sudah bersertifikat jasa pengolahan —
`unknown`, perlu verifikasi lanjutan.

## 2. Pelaporan 6 Bulanan dan Pelaporan Perubahan

Menurut dokumen sumber, berdasarkan Keputusan Kepala BPJPH Nomor 20
Tahun 2023, Manual SJPH, dan Pasal 25 UU JPH (UU Nomor 33 Tahun 2014 jo.
UU Nomor 6 Tahun 2023), pemegang sertifikat halal wajib menyampaikan
laporan komposisi bahan dan Proses Produk Halal (PPH) setiap 6 bulan
sekali kepada BPJPH, serta melaporkan setiap perubahan bahan, pemasok,
atau proses untuk pembaruan sertifikat. [EV-ID-000027, EV-ID-000031]

### Format pencatatan dan permohonan perubahan

Sumber yang tersedia tidak merinci templat formulir terpisah atau nama
menu unggah khusus di SIHALAL untuk laporan rutin 6 bulanan. Pencatatan
resmi mengacu pada Format Template Manual SJPH BPJPH: matriks Daftar
Bahan Halal (Lampiran 5), Daftar Bahan pada Setiap Produk (Lampiran 6),
rangkaian catatan PPH (Lampiran 7–14), serta Surat Permohonan
Persetujuan Penggunaan Bahan Baru (Lampiran 15) berkop perusahaan yang
ditujukan kepada Kepala BPJPH dan Kepala LPH. Bahan baru — termasuk
bahan lama yang berganti produsen — baru boleh digunakan setelah
mendapat persetujuan tertulis dari BPJPH dan LPH. [EV-ID-000031]

Nama menu antarmuka khusus SIHALAL untuk unggah berkala 6 bulanan:
`unknown`.

### Isi data komposisi bahan dan PPH

- Komposisi bahan: nama dan merek bahan, kategori bahan (baku,
  tambahan, penolong), nama produsen, negara asal, pemasok, lembaga
  penerbit sertifikat halal, nomor dan masa berlaku sertifikat halal,
  dokumen pendukung atau keterangan *positive list*, serta pemetaan per
  produk. Permohonan bahan baru melampirkan sertifikat halal,
  spesifikasi bahan, dan diagram alir proses.
- PPH: catatan pembelian dan pemeriksaan label kedatangan bahan
  (Lampiran 7–8), catatan penyimpanan (Lampiran 11), diagram alir dan
  catatan hasil produksi (Lampiran 12–13), catatan distribusi/penjualan
  (Lampiran 14), serta hasil audit internal dan kaji ulang manajemen
  minimal satu tahun sekali.

### Siklus pengawasan berkala 6 bulanan

Menurut dokumen sumber, sejalan dengan Pasal 120 PP Nomor 42 Tahun
2024, Keputusan Kepala BPJPH Nomor 170 Tahun 2025 menetapkan pengawasan
berkala BPJPH sebanyak 1 kali setiap 6 bulan berbasis prioritas dan
analisis risiko untuk mencocokkan dokumen SJPH/SIHALAL dengan bahan
aktual di lapangan, tanpa satu tanggal kalender batas unggah yang
seragam bagi seluruh pelaku usaha. Selain pengawasan berkala, BPJPH
melakukan pengawasan sewaktu-waktu dengan waktu kajian dugaan
pelanggaran maksimal 14 hari kerja dan pemeriksaan maksimal 30 hari
kerja. [EV-ID-000002]

**Belum terverifikasi:** teks primer Keputusan 170/2025 tidak disertai
URL dalam dokumen sumber dan belum dibuka dalam penyusunan draf ini;
tanggal batas unggah yang seragam tetap `unknown`.

### Sanksi kelalaian pelaporan

Menurut dokumen sumber, Pasal 17 Peraturan BPJPH Nomor 2 Tahun 2026
menetapkan kelalaian melaporkan perubahan komposisi atau proses
sebagai pelanggaran yang dikenai sanksi administratif berjenjang maupun
kumulatif berupa peringatan tertulis, denda administratif, pencabutan
sertifikat halal, hingga penarikan barang dari peredaran (maksimal 60
hari sejak sanksi ditetapkan menurut Pasal 186 ayat (1) PP 42/2024),
dengan hak pengajuan keberatan maksimal 5 hari kerja (Pasal 38–41).
Meskipun Pasal 170 ayat (7) PP 42/2024 menetapkan plafon denda
administratif paling banyak Rp2 miliar, aturan teknis mengenai jenis
pelanggaran dan mekanisme pembayaran denda masih dalam proses
pengharmonisasian di Kementerian Keuangan sehingga penegakan di
lapangan diawali dari peringatan tertulis. Produk yang terlanjur
diproduksi memakai bahan di luar Daftar Bahan Halal yang disetujui
dilarang dijual ke konsumen halal, tidak boleh di-*rework*,
di-*downgrade*, atau direformulasi sebagai produk halal, serta wajib
ditarik dan dimusnahkan (atau dimanfaatkan sebagai pakan) dengan bukti
pemusnahan. [EV-ID-000002, EV-ID-000026]

Metadata yang dicek langsung 2026-12-11 di JDIH BPK: Peraturan BPJPH
Nomor 2 Tahun 2026 ditetapkan 11 Mei 2026, diundangkan dan berlaku
5 Juni 2026, BN 2026 (365), 19 halaman, status berlaku. [EV-ID-000026]
Isi pasal-pasalnya di atas berasal dari dokumen sumber dan belum
dibaca pasal demi pasal dalam penyusunan draf ini.

## 3. Harmonisasi Penahapan 382/2026 dan PP 40/2026

Perbedaan tanggal mulai wajib halal untuk jasa pengolahan makanan dan
minuman antara Keputusan Kepala BPJPH Nomor 382 Tahun 2026
(18 Oktober 2026) dan PP Nomor 40 Tahun 2026 (18 Oktober 2028)
dijelaskan dokumen sumber melalui kronologi penetapan dan hierarki
peraturan perundang-undangan. Penjelasan ini sejalan dengan draf
jawaban kerja Q33 yang sudah ada (`riset-Q33-penahapan-maklon-382-vs-pp40.md`),
tetapi dirumuskan lebih tegas; perbedaan ketegasan itu dicatat di bawah
dan diserahkan ke kurator.

1. **Kronologi selisih satu hari.** Metadata JDIH BPJPH yang dicek
   langsung 2026-12-11 mencatat Keputusan Kepala BPJPH Nomor 382 Tahun
   2026 tentang Pedoman Pelaksanaan SJPH Jasa Pengolahan ditetapkan dan
   diundangkan di Jakarta pada **13 Oktober 2026**, status "Masih
   Berlaku". [EV-ID-000024] PP Nomor 40 Tahun 2026 ditetapkan dan mulai
   berlaku **14 Oktober 2026** (LN RI Tahun 2026 No. 156, Tambahan LN
   No. 7202). [EV-ID-000003] Karena itu konsiderans dan Diktum KEDUA
   Keputusan 382/2026 masih merujuk penahapan lama PP Nomor 42 Tahun
   2024 (18 Oktober 2026) bagi jasa pengolahan makanan, minuman,
   kosmetik, serta obat bahan alam, obat kuasi, dan suplemen kesehatan.
2. **Mandat penyesuaian dan kedudukan hukum.** Menurut dokumen sumber,
   melalui perubahan Pasal 160 ayat (1a) dalam PP Nomor 40 Tahun 2026,
   kewajiban bersertifikat halal bagi produk jasa untuk makanan,
   minuman, dan hasil sembelihan — kecuali jasa penyembelihan —
   disesuaikan menjadi **18 Oktober 2028** (penahapan sampai 17 Oktober
   2028), sementara jasa penyembelihan usaha menengah dan besar tetap
   berlaku sejak 18 Oktober 2024. Pasal II angka 1 huruf a PP Nomor 40
   Tahun 2026 mewajibkan seluruh peraturan pelaksanaan PP Nomor 42
   Tahun 2024 disesuaikan dengan PP Nomor 40 Tahun 2026. Dengan
   demikian, meski status Keputusan 382/2026 di JDIH BPJPH tercatat
   "Masih Berlaku", tenggat wajib halalnya mengikuti tanggal
   **18 Oktober 2028**, sedangkan ketentuan teknis pelaksanaan SJPH
   Jasa Pengolahan pada Lampirannya tetap berlaku sebagai acuan
   operasional. [EV-ID-000003, EV-ID-000024]

**Catatan konflik/ketidakpastian yang tidak dipilih diam-diam:** draf
Q33 sebelumnya (2026-12-10) mencatat bahwa apakah "jasa pengolahan"
termasuk "jasa terkait" dalam Pasal 160 ayat (1a) **belum
terkonfirmasi** dan belum ditemukan amandemen atau klarifikasi BPJPH
atas Keputusan 382/2026. Dokumen Day 3 merumuskan pembacaan yang sama
secara lebih definitif. Artikel ini mencatat pembacaan itu sebagai
pembacaan dokumen sumber, bukan sebagai fakta hukum final. Naskah
penyesuaian formal atau surat edaran revisi Diktum KEDUA pasca-PP
40/2026: `unknown`, perlu verifikasi lanjutan oleh kurator pada teks
primer PP 40/2026 dan Keputusan 382/2026.

## 4. Klasifikasi Produk Wajib: Keputusan 387/2026

Menurut dokumen sumber, Keputusan Kepala BPJPH Nomor 387 Tahun 2026
tentang Jenis Produk yang Wajib Bersertifikat Halal ditetapkan
15 Oktober 2026 dan berlaku sejak 18 Oktober 2026. [EV-ID-000025]

1. **Struktur Lampiran.** Dokumen sumber mencatat Lampiran setebal 504
   halaman dengan 14 kategori (A–N) dan 1.404 rincian jenis produk,
   disusun berjenjang *Jenis Produk → Klasifikasi Produk → Rincian
   Jenis Produk* lengkap dengan definisi dan karakteristik dasar:
   makanan dan minuman (A), obat (B), kosmetik (C, terbagi 20
   subkategori dan sekitar 130 entri), produk kimiawi (D), produk
   biologi (E), produk rekayasa genetik (F), barang gunaan (G,
   termasuk PKRT seperti deterjen cair nomor 11.2.5 dan
   pelembut/pewangi/pelicin kain nomor 11.2.7 serta peralatan rumah
   tangga seperti *rice cooker*), serta jasa penyembelihan (H),
   pengolahan (I), penyimpanan (J), pengemasan (K), pendistribusian
   (L), penjualan (M), dan penyajian (N).
2. **Sasaran B2C, B2B, dan syarat pembatas.** Diktum KETIGA menyasar
   produk akhir (B2C), bahan baku/tambahan/penolong (B2B) yang bertitik
   kritis kehalalan, serta jasa terkait makanan, minuman, obat, dan
   kosmetik. Khusus barang gunaan dan PKRT, Lampiran menyertakan
   catatan pembatas agar kewajiban hanya berlaku bila terkait unsur
   hewan, bersentuhan langsung dengan pangan atau bahan pangan, atau
   memengaruhi sah tidaknya ibadah.
3. **Produk multi-kriteria.** Teks Diktum Keputusan 387/2026 tidak
   mencantumkan pasal pemutus prioritas (*tie-breaker*) eksplisit
   apabila satu produk memenuhi lebih dari satu kategori. Pemetaan
   dilakukan berdasarkan ciri komposisi bahan penyusun dan/atau proses
   produksi (Diktum KEDUA) serta fungsi dan peruntukan produk (prinsip
   SE BPJPH Nomor 2 Tahun 2026), disaring oleh catatan pembatas
   Lampiran serta Pasal 157–158 PP 42/2024. Berdasarkan Diktum KETUJUH,
   ciri produk menentukan jumlah formulir pendaftaran dan biaya sesuai
   jumlah jenis produk yang didaftarkan. Jika terjadi keraguan atau
   irisan klasifikasi, pelaku usaha membawa komposisi, alur proses, dan
   CoA/MSDS untuk diverifikasi LPH/BPJPH atau mengajukan permohonan
   penentuan klasifikasi ke Direktorat Standardisasi Halal BPJPH
   (Diktum KEEMPAT–KELIMA).

**Belum terverifikasi:** angka 504 halaman, 1.404 rincian, 20
subkategori/±130 entri kosmetik, dan nomor rincian PKRT berasal dari
dokumen sumber; Lampiran Keputusan 387/2026 belum dibuka penuh dalam
penyusunan draf ini. Teks SE BPJPH Nomor 2 Tahun 2026 juga belum dibuka
(tidak ada URL dalam dokumen sumber). Ketiadaan *tie-breaker* eksplisit
dicatat sebagai celah data, bukan diisi dengan tafsir artikel ini.

## 5. Penahapan Bahan B2B dan Ketertelusuran Proses Kimiawi

Dalam Keputusan Kepala BPJPH Nomor 20 Tahun 2023, bahan yang wajib
dikelola dalam SJPH mencakup bahan baku, bahan tambahan, bahan
penolong, serta bahan kontak langsung (kemasan, pelumas/*grease*,
*sanitizer*, bahan pencuci, dan media validasi). [EV-ID-000027]

| Kelompok bahan / skala usaha | Status & jadwal wajib halal | Dasar & catatan |
| :--- | :--- | :--- |
| Bahan baku, BTP, & bahan penolong pangan (menengah & besar) | Sudah wajib sejak 18 Oktober 2024 | PP 42/2024; tidak termasuk penundaan PP 40/2026 |
| UMK pangan & kelompok kimiawi, kosmetik, PRG, obat bahan alam/kuasi/suplemen | Diperpanjang hingga 17 Oktober 2028 | PP 40/2026; kimiawi terkait makanan, minuman, obat, atau kosmetik |
| Produk pangan impor & jasa sembelihan luar negeri | Mulai wajib 18 Oktober 2028 | PP 40/2026; sebelumnya masa transisi |
| Bahan pada daftar pengecualian (*positive list*) | Dikecualikan dari wajib sertifikat halal | KMA 1360/2021 & Keputusan 301/2026 jo. 378/2026; tetap dapat diverifikasi saat audit |

Untuk bahan hasil **proses kimiawi** yang belum tercantum dalam daftar
pengecualian maupun daftar wajib, pelaku usaha wajib menyiapkan alur
proses produksi, komposisi produk, dan *Certificate of Analysis*
(CoA). Ketertelusuran membedah komponen Level 1 hingga Level 2 melalui
Nomor CAS:

- Ekstraksi, kondensasi, rektifikasi: telusuri pelarut etanolnya
  (wajib non-*khamr* dan bebas bahan hewani).
- Esterifikasi, transesterifikasi, laktonisasi, saponifikasi,
  fraksinasi, reaksi asam lemak: telusuri sumber asam lemak/gliserol
  (pernyataan bebas hewani dan fasilitas bebas babi).
- Hidrogenasi dan reduksi/oksidasi: telusuri sumber bahan dan
  katalisnya.
- Hidrolisis dan proses enzimatis: telusuri sumber enzim dan media
  pertumbuhannya (sertifikat halal bila hewani/mikrobial).
- Pemurnian sekunder: telusuri asal karbon aktif (non-tulang hewan)
  dan resin penukar ion (bebas gelatin/bebas babi).

Di fasilitas pengguna, ketertelusuran internal dijaga sesuai Kriteria 3
SJPH melalui pemeriksaan label kedatangan bahan oleh Penyelia Halal,
pengkodean internal yang konsisten, serta jejak balik dua arah antara
kode produksi, catatan hasil produksi, resep, dan catatan pembelian.

## 6. Batas Cakupan dan Pengujian Produk Campuran

Secara normatif, **Pasal 157 PP Nomor 42 Tahun 2024** dan Lampiran
Keputusan 387/2026 membatasi kewajiban bersertifikat halal bagi produk
kimiawi, produk biologi, dan produk rekayasa genetik (PRG) hanya pada
produk yang terkait makanan, minuman, obat, atau kosmetik.
**Pasal 158 PP Nomor 42 Tahun 2024** dan Lampiran Keputusan 387/2026
membatasi kewajiban barang gunaan hanya apabila berasal dari dan/atau
mengandung unsur hewan, bersentuhan langsung dengan pangan/bahan
pangan, atau memengaruhi sah tidaknya ibadah; di luar itu bersifat
sukarela. [EV-ID-000002, EV-ID-000025]

Dalam SJPH tidak terdapat ambang batas persentase toleransi untuk bahan
haram atau najis; satu-satunya ambang batas kadar yang diatur spesifik
menurut dokumen sumber adalah residu etanol non-*khamr* atau hasil
fermentasi pada produk akhir minuman (<0,5%). Angka 0,5% ini adalah
batas untuk **minuman**, bukan generalisasi untuk semua produk.

Pengujian produk campuran dilakukan melalui dua lapis:

1. **Dekonstruksi dokumen multi-level:** membedah komponen Level 1–2
   melalui Nomor CAS, menyandingkan dengan *positive list*, dan
   mengumpulkan TDS, CoA, diagram alir proses, sertifikat halal
   komponen hewani/enzim, serta pernyataan bebas bahan
   hewani/babi/non-*khamr* dari produsen asli sebelum diverifikasi di
   pabrik.
2. **Pengujian laboratorium terakreditasi SNI ISO/IEC 17025:** dilakukan
   bila bahan campuran masih diragukan pada audit LPH atau pengawasan
   *post-market* BPJPH dan BPOM. Metode menurut matriks campuran:
   *Real-Time* PCR (acuan SNI ISO/TS 20224-3:2020) untuk residu DNA
   babi/hewan pada matriks terolah; ELISA dan *Pork Detection Kit*
   (*rapid test*) untuk skrining antigen protein babi; LC-MS/MS dan
   LC-HRMS (parameter *porcine peptide*) untuk matriks kompleks di mana
   DNA berpotensi terdegradasi; GC-MS dan SNI 8965:2021 untuk
   kuantifikasi etanol dan senyawa volatil; FTIR untuk profil lemak
   pada pengemulsi; serta uji daya tembus air untuk produk kosmetik
   atau barang gunaan terkait wudhu.

**Belum terverifikasi:** ambang batas deteksi spesifik (*limit of
detection*) masing-masing laboratorium LPH untuk tiap parameter uji —
`unknown`. Rincian naskah akademik di balik Pasal 157–158 juga
`unknown`.

## 7. Daftar Pengecualian: KMA 1360/2021 ke Keputusan 301/2026

Menurut dokumen sumber, **KMA Nomor 1360 Tahun 2021** mengatur
pengecualian wajib halal bagi bahan alam tumbuhan dan tambang tanpa
pengolahan serta bahan olahan yang tidak berisiko
mengandung/terkontaminasi bahan tidak halal dan tidak bersinggungan
dengan bahan haram. Pembaruannya, **Keputusan Kepala BPJPH Nomor 301
Tahun 2026** (ditetapkan 31 Agustus 2026, diubah oleh Keputusan Nomor
378 Tahun 2026 pada 12 Oktober 2026), mulai masa transisi
18 Oktober 2026–28 Februari 2027 dan berlaku penuh **1 Maret 2027**.
Keputusan 301/2026 mengelompokkan **4.574 entri *positive list*** ke
dalam 7 klasifikasi: tumbuhan (719 entri), hewan halal non-sembelihan
(179 entri), alga (15 entri), air alam (1 entri), bahan kimia
tambang/pemurnian (32 entri), bahan kimia sintesis anorganik/organik
bukan fermentasi mikrobial ber-CAS (3.613 entri), dan lainnya (16
entri), dengan 9 kriteria serta 20 jenis pengolahan minimal.

**Belum terverifikasi:** naskah primer lengkap KMA 1360/2021 dan
Keputusan 301/2026 jo. 378/2026 tidak disertai URL dalam dokumen sumber
dan belum dibuka dalam penyusunan draf ini. Rincian perubahan item per
item, alasan dikeluarkannya biji kacang merah dari daftar pengecualian
(sementara tepung kacang merah tercatat wajib dalam Lampiran Keputusan
387/2026 menurut dokumen sumber), dan daftar produk yang statusnya
berbalik dari bebas menjadi wajib belum terverifikasi dari naskah
primer.

## 8. Keterkaitan Pilar Green, Halal, dan Youth

- **Green:** pengendalian sanitasi dan pencucian antar-*batch* pada
  *shared facility* serta pemusnahan/pemanfaatan sebagai pakan atas
  produk terkontaminasi menuntut pengelolaan limbah dan *sanitizer*
  yang terukur; ketertelusuran proses kimiawi mendorong penelusuran
  bahan nabati, karbon aktif non-tulang, dan sintesis yang efisien.
- **Halal:** peniadaan jalan pintas audit maklon, pelaporan perubahan
  bahan/pemasok sebelum digunakan (Lampiran 15 SJPH), pengawasan
  berkala 6 bulanan, dan sanksi administratif menutup celah kontaminasi
  silang, bahan penolong tersembunyi, dan manipulasi komposisi;
  dekonstruksi multi-level hingga Nomor CAS dan uji laboratorium
  terakreditasi menjaga integritas rantai pasok.
- **Youth:** pemetaan rincian jenis produk, entri *positive list*,
  pencocokan Nomor CAS, dan dokumentasi SJPH lintas pihak membuka peran
  talenta muda di teknik kimia, teknologi pangan, farmasi, analisis
  laboratorium, dan pengembangan basis data/alat bantu klasifikasi
  digital bagi Penyelia Halal dan auditor muda.

Bagian ini adalah analisis keterkaitan pilar dari dokumen sumber, bukan
klaim faktual regulasi.

## 9. Entitas Terkait dan Celah Data

Entitas di bawah ini **tidak** dibuat sebagai entri terpisah dalam draf
ini; mereka dicatat sebagai usulan entri berikutnya, tanpa ID permanen
baru dan tanpa relasi yang diasumsikan tanpa EV.

| Entitas (tipe usulan) | Relasi kunci menurut dokumen sumber | Celah data |
| :--- | :--- | :--- |
| Kepkaban BPJPH 382/2026 (RG) | Pedoman SJPH Jasa Pengolahan, ditetapkan 13 Okt 2026; tenggatnya dibaca mengikuti PP 40/2026 menjadi 18 Okt 2028 | Naskah penyesuaian formal Diktum KEDUA `unknown` |
| PP 40/2026 (RG) | Berlaku 14 Okt 2026; memperpanjang penahapan UMK pangan, kimiawi, kosmetik, PRG, obat bahan alam/kuasi/suplemen, impor, dan jasa terkait (kecuali penyembelihan) hingga 17–18 Okt 2028 | Naskah akademik Pasal 157–158 PP 42/2024 `unknown` |
| Kepkaban BPJPH 387/2026 (RG) | 14 kategori (A–N), 1.404 rincian menurut dokumen sumber; acuan formulir/biaya dan usulan klasifikasi | *Tie-breaker* multi-kriteria tidak eksplisit |
| Kepkaban 170/2025 & Perban BPJPH 2/2026 (RG) | Pengawasan berkala 6 bulanan; sanksi kelalaian pelaporan perubahan | Batas unggah seragam SIHALAL dan aturan turunan Kemenkeu soal denda `unknown` |
| KMA 1360/2021 & Kepkaban 301/2026 jo. 378/2026 (RG) | Daftar pengecualian (*positive list*), berlaku penuh 1 Mar 2027 menurut dokumen sumber | Naskah primer dan perubahan item per item belum terverifikasi |
| Fasilitas maklon / jasa pengolahan (FC) | Tetap diaudit LPH meski bersertifikat jasa pengolahan | Kuota pengurangan *mandays* numerik `unknown` |
| BPJPH, LPH, BPOM (OR) | BPJPH menerbitkan sertifikat, mengawasi, memberi sanksi; LPH memeriksa dan menunjuk lab; BPOM mengawasi izin edar dan *post-market* | — |
| Manual SJPH & Sertifikat Halal (CE/dokumen) | Kerangka pencatatan bahan, PPH, dan permohonan bahan baru | Menu SIHALAL khusus 6 bulanan `unknown`; tidak ada nomor sertifikat ditulis di artikel ini |
| Bahan kimiawi proses, perisa, pengemulsi, enzim, pepton, produk campuran (IN) | Didekonstruksi Level 1–2 via CAS dan diuji laboratorium | *Limit of detection* per lab LPH `unknown` |

## Daftar Bukti dan Rujukan

Tanggal akses 2026-12-11 hanya untuk sumber yang benar-benar dibuka
dalam penyusunan draf ini. Sumber lain dicantumkan sebagaimana dirujuk
dokumen sumber Day 3, dengan URL-nya, dan **belum dibuka penuh** dalam
penyusunan draf ini — kurator perlu membukanya sebelum artikel naik ke
`review`. Sumber Tingkat E tidak diberi EV dan tidak dipakai sebagai
dasar verifikasi (lihat laporan serah terima).

- `[EV-ID-000002]` — PP Nomor 42 Tahun 2024, JDIH BPK,
  https://peraturan.bpk.go.id/Details/304896/pp-no-42-tahun-2024,
  diakses 2026-12-11. Tingkat A `primary_official`. Metadata dicek:
  ditetapkan/diundangkan/berlaku 17 Oktober 2024, LN 2024 No. 229,
  TLN No. 6998.
- `[EV-ID-000003]` — PP Nomor 40 Tahun 2026 tentang Perubahan atas
  PP 42/2024, salinan PDF via halalmui.org sebagaimana dirujuk dokumen
  sumber,
  https://halalmui.org/wp-content/uploads/2026/10/PP-40-Tahun-2026-tentang-Perubahan-atas-PP-42-Tahun-2024-tentang-Penyelenggaraan-Bidang-Jaminan-Produk-Halal_compressed.pdf
  — belum dibuka penuh dalam penyusunan draf ini. Tingkat A menurut
  dokumen sumber; kurator memverifikasi teks resminya.
- `[EV-ID-000024]` — Keputusan Kepala BPJPH Nomor 382 Tahun 2026,
  JDIH BPJPH,
  https://jdih.halal.go.id/jdih/dokumen/b1589df4-8e6d-4206-bf9f-6764e5deb76c,
  diakses 2026-12-11. Tingkat A `primary_official`. Metadata dicek:
  ditetapkan/diundangkan 13 Oktober 2026 di Jakarta, status masih
  berlaku. Isi Diktum/Lampiran berasal dari dokumen sumber.
- `[EV-ID-000025]` — Keputusan Kepala BPJPH Nomor 387 Tahun 2026,
  salinan PDF via halalmui.org sebagaimana dirujuk dokumen sumber,
  https://halalmui.org/wp-content/uploads/2026/05/Salinan-387.2026-Jenis-Produk-yang-Wajib-Bersertifikat-Halal-1_compressed-1.pdf
  — belum dibuka penuh dalam penyusunan draf ini. Tingkat A menurut
  dokumen sumber.
- `[EV-ID-000026]` — Peraturan BPJPH Nomor 2 Tahun 2026, JDIH BPK,
  https://peraturan.bpk.go.id/Details/357399/peraturan-bpjph-no-2-tahun-2026-pengenaan-sanksi-administratif-pelanggaran-penye,
  diakses 2026-12-11. Tingkat A `primary_official`. Metadata dicek:
  ditetapkan 11 Mei 2026, diundangkan/berlaku 5 Juni 2026, BN 2026
  (365). Isi pasal berasal dari dokumen sumber.
- `[EV-ID-000027]` — Keputusan Kepala BPJPH Nomor 20 Tahun 2023,
  https://www.pekerti.co.id/wp-content/uploads/2023/06/KEPKABAN-NOMOR-20-Tahun-2023-tentang-Perubahan-SJPH.pdf
  — belum dibuka dalam penyusunan draf ini. Tingkat A menurut dokumen
  sumber (salinan di situs pihak ketiga; kurator memeriksa salinan
  resmi).
- `[EV-ID-000028]` — Keputusan Kepala BPJPH Nomor 78 Tahun 2023,
  https://cmsbl.halal.go.id/uploads/78_2023_SK_Pedoman_Sertifikasi_Halal_Makanan_dan_Minuman_dengan_Pengelolahan_3aa915efdf.pdf
  — belum dibuka dalam penyusunan draf ini. Tingkat A.
- `[EV-ID-000029]` — Keputusan Kepala BPJPH Nomor 80 Tahun 2024,
  https://cmsbl.halal.go.id/uploads/Keputusan_Kepala_BPJPH_Nomor_80_Tahun_2024_SOP_Sertifikasi_Halal_dan_Pedoman_Fasilitasi_PU_U_8abb694e60.pdf
  — belum dibuka dalam penyusunan draf ini. Tingkat A.
- `[EV-ID-000030]` — Keputusan Kepala BPJPH Nomor 22 Tahun 2024,
  https://cmsbl.halal.go.id/uploads/Kepkaban_22_2024_Perubahan_IV_Kepkaban_141_Tahun_2021_9a2ede13b7.pdf
  — belum dibuka dalam penyusunan draf ini. Tingkat A.
- `[EV-ID-000031]` — Format Template Manual SJPH BPJPH,
  https://cmsbl.halal.go.id/uploads/FORMAT_TEMPLATE_SJPH_0a72aa6a26.pdf
  — belum dibuka dalam penyusunan draf ini. Tingkat A.
- `[EV-ID-000032]` — Skema Pemeriksaan FM-8.6.12, LPH BSPJI Banjarbaru
  (Kemenperin),
  https://bspjibanjarbaru.kemenperin.go.id/wp-content/uploads/2025/10/FM-8.6.12_Skema-MAKANAN.pdf
  — belum dibuka dalam penyusunan draf ini. Tingkat A menurut dokumen
  sumber.
- `[EV-ID-000033]` — Istana UMKM BPOM, tahapan pemeriksaan halal,
  https://istanaumkm.pom.go.id/blog/post/tahapan-pemeriksaan-halal-apa-saja-yang-dicek-saat-pemeriksaan-halal
  — belum dibuka dalam penyusunan draf ini. Tingkat A menurut dokumen
  sumber.
- `[EV-ID-000034]` — LPH LPPOM MUI, aturan sertifikasi halal peralatan
  rumah tangga,
  https://halalmui.org/rice-cooker-sharp-halal/ — belum dibuka dalam
  penyusunan draf ini. Tingkat B `primary_entity`.
- `[EV-ID-000035]` — Forum Advokasi Halal Indonesia (FAHI), memahami
  Perban BPJPH 2/2026,
  https://fahi.or.id/?page=article&slug=perban-bpjph-2-2026-sanksi-administratif
  — belum dibuka dalam penyusunan draf ini. Tingkat C `institutional`.
  Bukan dasar verifikasi sanksi.
- `[EV-ID-000036]` — Jurnal Mutu Pangan IPB, profil bahan perisa kritis
  halal,
  https://journal.ipb.ac.id/jmpi/article/download/40978/24327 — belum
  dibuka dalam penyusunan draf ini. Tingkat C `institutional`.
- `[EV-ID-000037]` — GlobalCosing (CIRS), jenis produk wajib
  bersertifikat halal termasuk kosmetik,
  https://globalcosing.chemradar.com/news/detail/g2k964r7q58g — belum
  dibuka dalam penyusunan draf ini. Tingkat D `secondary_source`.
  Konteks tambahan saja.

Sumber tanpa URL dalam dokumen sumber — SE BPJPH Nomor 2 Tahun 2026,
Keputusan Kepala BPJPH Nomor 170 Tahun 2025, KMA Nomor 1360 Tahun 2021,
Keputusan Kepala BPJPH Nomor 301 Tahun 2026 jo. 378 Tahun 2026 — tidak
diberi EV karena `source_url` wajib ada. Klaim yang bergantung padanya
ditandai belum terverifikasi di isi artikel.

## Riwayat Perubahan

- `2026-12-11`: Draf awal disusun oleh `muse.ai` dari dokumen sumber
  Day 3 Domain 2 atas permintaan user ("Jadikan ini entry wiki"),
  status `draft`, `verification_status: unverified`, menunggu tinjauan
  kurator manusia (Ibrahim Aji). Belum dikirim ke repo
  `ruangraya123/wikiwih`.
