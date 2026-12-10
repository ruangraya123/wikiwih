---
# === BAGIAN A: IDENTITAS & SKEMA (Diisi oleh muse.ai / Kurator) ===
# Template yang dipakai: tpl-01-halal-regulasi.md (repo _templates/),
# yang menurut SOP dipakai juga untuk artikel konsep dasar
# Halal–Green–Youth. Salinan tpl-01 di repo adalah contoh terisi
# PP 40/2026 (id RG-ID-000003, effective_date placeholder
# "2026-01-01", evidence EV-ID-000010) — nilai contoh itu TIDAK
# disalin ke entri ini.
# Penyimpangan yang harus diputuskan kurator Ibrahim Aji:
# - id: "TBD" — artikel konsep tidak punya kode ID dalam sistem
#   10 kode WIH (CO, BR, PR, FC, IN, CE, OR, RG, RL, EV).
# - entity_type: "concept" — bukan salah satu dari 10 kode entitas.
# - regulation_number / effective_date kosong: bukan peraturan.
# - DOMAIN BERTENTANGAN, belum diputuskan: laporan sumber menyebut
#   domain utama 02-proses-halal-dan-keterlacakan dan pendukung
#   01-halal-dan-regulasi, sedangkan SOP menempatkan artikel konsep
#   Halalan Thayyiban / Green-Halal-Youth di
#   01-halal-dan-regulasi/konsep/. Entri ini mengikuti SOP untuk
#   field domain, dengan domain laporan dicatat di bawah.
# - TUMPANG TINDIH: sudah ada draf konsep
#   green-halal-youth.md (Domain 1, 2026-12-07, draft/unverified).
#   Entri ini adalah pengembangan dari laporan baru dan TIDAK
#   menggantikannya secara diam-diam. Kurator memutuskan:
#   gabung, ganti, atau jadikan dua entri terpisah.
id: "TBD"
title: "Prinsip, Konsep, dan Filosofi Halalan Thayyiban (Green, Halal, Youth)"
entity_type: concept
domain: halal_dan_regulasi
domain_pendukung_usulan_laporan: proses_halal_dan_keterlacakan

regulation_number: ""
jurisdiction: ID
issuing_authority: "WIH / IPPH Global (artikel konsep — bukan regulator, bukan BPJPH, bukan MUI)"
effective_date: ""
version_status: draft

# === BAGIAN B: PEMETAAN DAMPAK SPESIFIK (Wajib Spesifik per Skala & Sektor) ===
affected_sectors:
  - food_beverage
affected_business_scales:
  - micro
  - small
  - medium
  - large
compliance_deadlines: []
# Catatan: artikel konsep tidak menetapkan tenggat kepatuhan apa pun.
# Tenggat kewajiban sertifikasi halal ada di entri regulasi
# (RG-ID-000001 s.d. RG-ID-000003), bukan di sini.

# === BAGIAN C: BUKTI & VERIFIKASI (Wajib Human-in-the-Loop untuk status verified) ===
# EV-ID-000018 sudah diusulkan untuk addendum teks primer
# UU 6/2023 (2026-12-09), jadi EV baru entri ini mulai 000019.
evidence_ids:
  - "EV-ID-000004"
  - "EV-ID-000019"
  - "EV-ID-000020"
  - "EV-ID-000021"
  - "EV-ID-000022"
evidence_quality: primary_official  # untuk pernyataan resmi Kemenag/BPJPH di EV-000019 s.d. 000022; sintesis konsep laporan sumber TIDAK punya sitasi dan belum terverifikasi
verification_status: unverified     # Ubah ke 'verified' HANYA oleh Kurator Manusia
verified_by: ""
verification_date: ""

# === BAGIAN D: TATA KELOLA & AKSES ===
access_level: public                # public | submitted | restricted | confidential
publication_status: draft           # draft | review | published
created_by: "muse.ai"
created_at: "2026-12-09T00:00:00Z"
updated_at: "2026-12-09T00:00:00Z"
---

# Prinsip, Konsep, dan Filosofi Halalan Thayyiban (Green, Halal, Youth)

> Artikel ini adalah artikel konsep Knowledge Base, bukan peraturan
> dan bukan penentu status kehalalan produk apa pun. WIH bukan lembaga
> sertifikasi, bukan BPJPH, bukan LPH/auditor, dan bukan otoritas
> fatwa/MUI. Isi artikel ini memisahkan tiga lapis secara eksplisit:
> (1) pernyataan resmi Kemenag/BPJPH yang dirujuk EV, (2) sintesis
> konsep dari Laporan Knowledge Base Halalan Thayyiban WIH
> (laporan sumber, tanpa daftar sitasi), dan (3) rekomendasi/usulan
> laporan tersebut. Lapis (2) dan (3) bukan norma hukum dan bukan
> fakta terverifikasi.

## Ringkasan Netral

Laporan sumber membaca *halalan thayyiban* sebagai kerangka nilai
yang melampaui kepatuhan formal pada produk akhir: *halal* menunjuk
kepatuhan syariat, sedangkan *thayyib* diperluas mencakup kebaikan,
kebersihan/higienitas, keamanan, dan keberlanjutan proses. Laporan
itu menyebut perluasan ini "*Halalan Thayyiban 2.0*" dan
"*value-based*" — kedua istilah itu adalah istilah laporan sumber,
belum ditemukan sebagai istilah resmi dalam sumber primer yang
dibuka untuk entri ini.

Arah yang sejalan memang dinyatakan pejabat Kemenag dan BPJPH.
Kementerian Agama menyatakan Jaminan Produk Halal (JPH) tidak hanya
berorientasi sertifikasi dan administrasi, melainkan mengusung
semangat *green halal* yang ramah lingkungan dan berkelanjutan, dan
mendefinisikan *Green Halal* sebagai integrasi nilai keagamaan,
ekonomi, dan keberlanjutan lingkungan [EV-ID-000019]. Direktur JPH
Kemenag menyatakan konsumsi halal harus *thayyib* — baik, bersih,
sehat, dan tidak membahayakan lingkungan — dan bahwa keduanya tidak
bisa dipisahkan [EV-ID-000020]. Kepala BPJPH menyatakan halal
adalah gaya hidup yang juga memastikan keberlanjutan ekosistem
lingkungan serta kualitas hidup masyarakat [EV-ID-000021].
Pernyataan-pernyataan itu adalah pernyataan kebijakan/nilai dari
pejabat, bukan bunyi pasal peraturan; dasar hukum kewajiban
sertifikasi halal tetap peraturan perundang-undangan JPH
[EV-ID-000004].

## Prinsip dan Filosofi (Sintesis Laporan Sumber)

* **Dari kepatuhan produk akhir ke rantai nilai menyeluruh:**
  menurut laporan sumber, pendekatan *compliance-based* berfokus di
  hilir memastikan produk akhir bebas bahan haram/najis, sedangkan
  pendekatan *value-based* menilai dari hulu ke hilir, termasuk
  etika kerja, keadilan upah, kelestarian lingkungan tempat bahan
  dipanen, efisiensi energi, dan dampak kesehatan jangka panjang.
  Ini kerangka analisis laporan, bukan kategori resmi BPJPH.
* **Perluasan makna *thayyib*:** laporan sumber memasukkan keamanan
  pangan (termasuk HACCP), gizi seimbang, sanitasi dan higienitas
  pengolahan, serta kesejahteraan hewan (*animal welfare*) ke dalam
  *thayyib*. Belum terverifikasi dari sumber primer bahwa
  unsur-unsur itu merupakan syarat sertifikasi halal; jangan
  menuliskannya sebagai ketentuan SJPH.
* ***Rahmatan lil 'alamin* sebagai etika universal:** laporan
  sumber menerjemahkannya menjadi etika produksi yang inklusif —
  kebersihan tinggi, larangan eksploitasi alam dan manusia, dan
  keamanan pangan. Kemenag secara terpisah menyatakan halal menarik
  perhatian non-Muslim sebagai jaminan kualitas, kebersihan, dan
  kesehatan [EV-ID-000019]; klaim laporan yang lebih spesifik
  tentang motif konsumen di Eropa, Jepang, Korea Selatan, dan
  Amerika Serikat belum terverifikasi.
* **Pemetaan *maqasid al-shariah*:** laporan sumber memetakan
  *thayyib* ke *hifz al-nafs* (menjaga jiwa), *hifz al-bi'ah*
  (menjaga lingkungan), *hifz al-nasl* (menjaga keturunan), dan
  *hifz al-mal* (menjaga harta), serta mengaitkannya dengan ESG dan
  SDG 8 (*Decent Work*) dan SDG 12 (*Responsible Consumption and
  Production*). Pemetaan ini adalah interpretasi laporan; rujukan
  keilmuan (ulama/akademik) untuk *hifz al-bi'ah* sebagai kategori
  maqasid dan dokumen resmi untuk pemetaan ESG/SDG belum dibuka.
* **Indikator produk *thayyib* menurut laporan:** keamanan fisik,
  kimia, dan biologi; proses etis terhadap pekerja dan hewan;
  kemasan aman dan ramah lingkungan; serta manfaat
  kesehatan/gizi tanpa risiko jangka panjang. Ini indikator usulan
  laporan, bukan standar yang sudah ditetapkan regulator.

## Ketertelusuran dan Pemisahan Sarana Produksi

Laporan sumber menekankan ketertelusuran (*traceability*) dari
asal bahan baku, rumah potong hewan, pengolahan, logistik, sampai
penyajian, serta risiko kontaminasi silang bila peralatan dan
fasilitas dipakai bergantian untuk produk halal dan non-halal.

Yang terverifikasi dari sumber resmi yang dibuka lebih sempit:
kriteria Program SEHATI 2026 untuk UMK *self declare* mensyaratkan,
antara lain, bahan yang telah dipastikan kehalalannya, proses
produksi sederhana yang terjamin kehalalannya, tidak menggunakan
bahan berbahaya, lokasi/tempat/alat Proses Produk Halal yang
terpisah dari proses produk tidak halal, verifikasi oleh
Pendamping PPH, dan Manual SJPH [EV-ID-000022]. Kriteria itu
berlaku untuk skema *self declare* UMK; prosedur penyucian
(*thaharah*) peralatan yang pernah terpapar bahan non-halal dan
aturan pemisahan fasilitas secara umum belum dibaca dari teks
primer SJPH untuk entri ini.

**Klaim laporan yang tidak diulang sebagai fakta:** laporan sumber
menyatakan Sertifikat Halal dan Label Halal BPJPH adalah
"satu-satunya bukti sah bahwa auditor halal telah menguji langsung
fasilitas produksi". Rumusan itu bertabrakan dengan skema
*self declare*, yang verifikasinya dilakukan Pendamping PPH
[EV-ID-000022], bukan pengujian langsung oleh auditor LPH.
Kurator perlu memutuskan rumusan yang benar per skema.

## Pilar Green dan Keadilan Kerja

* **Pernyataan resmi:** Kemenag mengarahkan pengembangan industri
  halal untuk mendukung pembangunan berkelanjutan, mencakup aspek
  lingkungan, efisiensi sumber daya, pengelolaan limbah, dan
  tanggung jawab sosial dalam seluruh rantai produksi
  [EV-ID-000019]. Direktur JPH Kemenag mendorong pengelolaan
  limbah yang baik, tidak merusak sumber daya alam, penggunaan
  energi terbarukan bila memungkinkan, serta tanggung jawab sosial
  dan lingkungan [EV-ID-000020].
* ***Fair labor* dan ekonomi sirkular (sintesis laporan):** laporan
  sumber menilai produk tidak layak disebut *thayyib* bila
  produksinya melibatkan eksploitasi tenaga kerja, upah tidak
  adil, atau lingkungan kerja berbahaya, dan membaca pengurangan
  sampah makanan, pengolahan limbah, serta kemasan daur ulang
  sebagai pelaksanaan larangan *israf* (pemborosan) dan *fasad*
  (perusakan). Belum ada sumber primer yang dibuka yang menjadikan
  upah adil syarat status *thayyib* dalam sertifikasi.
* **Usulan laporan, bukan fakta:** rantai pasok hijau UMK melalui
  efisiensi energi/air, pemasok lokal, dan instrumen keuangan
  syariah hijau (*green banking*, *green sukuk*, *green waqf*);
  serta harmonisasi/*joint audit* sertifikasi halal dengan
  sertifikasi hijau internasional (ISO 14001, Fair Trade,
  Rainforest Alliance). Ketersediaan, syarat, dan status resmi
  skema-skema itu belum terverifikasi untuk entri ini.
* **Fasilitas yang terverifikasi:** BPJPH membuka kuota 1,35 juta
  sertifikat halal gratis melalui Program SEHATI 2026 bagi UMK
  yang memenuhi kriteria *self declare* [EV-ID-000022]. Angka dan
  kuota itu adalah cuplikan program tahun 2026, bukan janji
  permanen; jangan menyajikannya tanpa tahunnya.

## Pilar Youth

Laporan sumber memposisikan Gen Z dan Gen Alpha sebagai
*conscious consumers* yang menuntut transparansi asal bahan, jejak
karbon, etika perusahaan, dan nomor sertifikasi resmi, serta
sebagai *co-creators*: inovasi penelusuran berbasis *blockchain*
atau QR-code, kemasan terurai hayati, *clean & safe beauty* dan
fesyen ramah lingkungan, dan edukasi digital berbasis bukti.
Seluruh gambaran perilaku dan contoh inovasi itu adalah sintesis
laporan tanpa data/sitasi yang dibuka untuk entri ini — belum
terverifikasi sebagai temuan riset konsumen. Peran pemuda dalam
narasi IPPH Global (*Halal Lifestyle for a Better World*) adalah
kerangka kampanye, bukan ketentuan peraturan.

## Edukasi Publik dan Anti-*Washing*

Laporan sumber membedakan *halal-washing* (klaim sepihak
"100% Halal" tanpa sertifikasi resmi) dan *greenwashing* (klaim
ramah lingkungan/organik tanpa bukti audit lingkungan), serta
menyebut miskonsepsi bahwa "bahan alami" atau "tanpa babi" otomatis
halal dan *thayyib*. Anjuran laporan agar masyarakat memverifikasi
nomor registrasi resmi dan menuntut bukti adalah rekomendasi
literasi; kanal verifikasi resmi yang spesifik belum dibuka dan
dicatat sebagai EV untuk entri ini.

## Implikasi bagi Ekosistem IPPH Global (Green, Halal, Youth)

* **Dampak ke UMKM Desa & Rantai Pasok:** nilai *thayyib* dalam
  artikel ini adalah narasi konsep; kewajiban dan fasilitasi nyata
  bagi UMK mengikuti regulasi JPH dan program seperti SEHATI
  [EV-ID-000022], bukan artikel ini.
* **Peran Pendampingan / Simpul Masjid:** laporan sumber menyebut
  pendampingan UMK melalui jaringan Halal Center dan Dewan Masjid
  Indonesia (DMI). Peran kelembagaan itu belum terverifikasi dari
  sumber primer untuk entri ini.
* **Indikator keberhasilan dan tantangan (usulan/analisis
  laporan):** peningkatan UMK bersertifikat halal dan ramah
  lingkungan, penurunan klaim sepihak, dan indeks literasi
  *halalan thayyiban*; tantangannya meliputi keterbatasan RPH
  bersertifikat, keandalan logistik halal, biaya awal kemasan
  ramah lingkungan bagi UMK, dan risiko sertifikasi tereduksi
  menjadi formalitas administrasi. Belum ada data dasar
  (*baseline*) yang dibuka untuk indikator-indikator itu.

## Batasan dan yang Belum Terverifikasi

* Laporan sumber tidak menyertakan daftar sitasi; klaim empirisnya
  (perilaku konsumen muda dan non-Muslim, motif pasar global,
  tantangan hulu) belum terverifikasi.
* Istilah "*Halalan Thayyiban 2.0*", "*value-based halal*", dan
  "*radical transparency*" adalah istilah laporan, belum ditemukan
  sebagai istilah resmi Kemenag/BPJPH dalam sumber yang dibuka.
* Pemetaan maqasid/ESG/SDG, indikator *thayyib*, *fair labor*
  sebagai syarat *thayyib*, dan skema keuangan hijau serta
  *joint audit* adalah interpretasi/rekomendasi, bukan ketentuan.
* Prosedur *thaharah* peralatan dan aturan pemisahan fasilitas
  secara umum belum dibaca dari teks primer SJPH.
* Domain utama (01 vs 02), ID/nama file final, dan hubungan entri
  ini dengan draf `green-halal-youth.md` menunggu kurator
  Ibrahim Aji.

## Daftar Bukti & Rujukan Primer

* `[EV-ID-000004]` — UU No. 33 Tahun 2014 tentang Jaminan Produk
  Halal, PDF resmi peraturan.go.id (teks asli 2014, bukan
  konsolidasi pasca-UU 6/2023). Diakses 2026-12-07.
* `[EV-ID-000019]` — Kemenag, "Kemenag Perkuat JPH dengan Konsep
  Green Halal. Apa itu?", diterbitkan 2026-02-10 (pernyataan
  2026-02-09), https://kemenag.go.id/nasional/kemenag-perkuat-jph-dengan-konsep-green-halal-apa-itu-Njk30 — diakses 2026-12-09.
* `[EV-ID-000020]` — Kemenag, "Direktur JPH: Industri Halal Dukung
  Pengembangan Ekoteologi", diterbitkan 2025-07-13,
  https://kemenag.go.id/nasional/direktur-jph-industri-halal-dukung-pengembangan-ekoteologi-JSUY8 — diakses 2026-12-09.
* `[EV-ID-000021]` — BPJPH, "Babe Haikal: Halal is Lifestyle,
  Berdimensi Sosial yang Luas", pernyataan Kepala BPJPH
  2025-11-17 (tanggal terbit artikel tidak tercantum dalam teks
  yang dibuka), https://bpjph.halal.go.id/read/abe-haikal-halal-is-lifestyle-berdimensi-sosial-yang-luas — diakses 2026-12-09.
* `[EV-ID-000022]` — BPJPH, "Ini Kriteria Pelaku UMK yang dapat
  Mengajukan Sertifikat Halal Gratis Program SEHATI 2026"
  (tanggal terbit tidak tercantum dalam teks yang dibuka; kriteria
  merujuk Kepkaban BPJPH 146/2025), https://bpjph.halal.go.id/read/ini-kriteria-pelaku-umk-yang-dapat-mengajukan-sertifikat-halal-gratis-program-sehati-2026 — diakses 2026-12-09.

## Riwayat Perubahan

* `2026-12-09`: Draf awal disusun oleh `muse.ai` mengikuti skill
  Buat Wiki, dari Laporan Knowledge Base Halalan Thayyiban WIH yang
  diserahkan Ahmad. Repo ruangraya123/wikiwih dicek lebih dulu:
  folder `01-halal-dan-regulasi/konsep/` dan
  `02-proses-halal-dan-keterlacakan/panduan-keterlacakan/` hanya
  berisi `.gitkeep`, pencarian kode "halalan" dan "thayyiban"
  0 hasil, `_templates/` berisi 10 template. Status `draft`,
  `verification_status: unverified`, `verified_by: ""`. Menunggu
  tinjauan kurator manusia, Ibrahim Aji. Belum `review`, belum
  `verified`, belum `published`, belum di-push ke repo.
