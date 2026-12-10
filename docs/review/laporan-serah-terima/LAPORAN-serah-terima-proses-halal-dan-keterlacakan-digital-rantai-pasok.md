# Laporan Serah Terima — Proses Halal, Regulasi, dan Keterlacakan Digital Rantai Pasok

**Tanggal:** 2026-12-08
**Sumber tugas:** `workspace/user/files/wih-domain-02-proses-halal-dan-keterlacakan__1.md` — Panduan Riset Proses Halal, Regulasi, dan Keterlacakan Digital Rantai Pasok (Domain 02 WIH)
**Repo tujuan:** `ruangraya123/wikiwih`, branch `main`
**Lokasi file draf:** `02-proses-halal-dan-keterlacakan/panduan-keterlacakan/proses-halal-dan-keterlacakan-digital-rantai-pasok.md`
**Status:** `publication_status: draft`, `verification_status: unverified`, `verified_by: ""`
**Kurator:** Ibrahim Aji (satu-satunya yang menetapkan `verified` / `published` dan merge ke `main`)

## 1. Keputusan cakupan

Dokumen sumber bukan satu entri entitas, melainkan sintesis Domain 2 yang diperluas: perizinan PB UMKU / cold storage KBLI 52102, dekonstruksi multi-level bahan kritis (perisa, pengemulsi, enzim, media fermentasi), keterlacakan digital end-to-end, tata kelola MRA/RA/RSHLN, penahapan PP 40/2026, implementasi nyata, dan pilar Green/Halal/Youth, plus tabel ekstraksi 10 entitas.

Satu topik = satu entri. Karena itu yang dibuat adalah **satu artikel panduan proses** — "Proses Halal, Regulasi, dan Keterlacakan Digital Rantai Pasok" — bukan 10 entri sekaligus. Entitas-entitas di tabel ekstraksi §4 dokumen sumber **tidak** dibuat sebagai entri terpisah dalam draf ini; mereka dicatat sebagai entri berikutnya di §6 di bawah, dengan celah datanya masing-masing.

**Hubungan dengan draf sebelumnya:** draf ini melengkapi, bukan menggantikan secara otomatis, draf `keterlacakan-rantai-pasok-halal-empat-simpul.md` (2026-12-07) di folder yang sama. Draf lama memetakan empat simpul; draf baru memperluas ke PB UMKU, dekonstruksi Level 1–2, keterlacakan digital, dan penahapan PP 40/2026. Kurator memutuskan apakah keduanya dipertahankan terpisah, digabung, atau salah satu menggantikan yang lain.

Tidak ada duplikasi di repo: file tujuan belum ada di `ruangraya123/wikiwih` (cek `get_file_contents` 2026-12-08, mengembalikan tidak ada), dan head `main` masih `77ad398d7f4fa6a767b89f69f39be267fb6e1a15`.

## 2. Pilihan template

Tidak ada template khusus artikel panduan proses di `_templates/` repo. Dipakai tpl-02-proses-halal-ingredient.md sebagai template terdekat, dinyatakan eksplisit di frontmatter artikel. Template itu dibaca ulang dari repo pada 2026-12-08 (SHA 30609a50...), isinya sama dengan yang dipakai draf sebelumnya. Tidak dibuat template baru.

Konsekuensi yang sama seperti dua draf sebelumnya, dan harus diputuskan kurator:

- Artikel panduan **bukan entri entitas**, jadi **tidak diberi ID permanen** — frontmatter memakai `id: ""`.
- `entity_type: "process_guide"` adalah penanda artikel panduan, **bukan** nilai controlled vocabulary tpl-02 (yang hanya mengenal `ingredient`).
- `evidence_quality: primary_official` di frontmatter **tidak mewakili campuran bukti** artikel ini (A, B, dan D). Campuran itu dilaporkan di sini, bukan disembunyikan di balik satu nilai.
- `traceability_checkpoints` di frontmatter memakai empat nilai simpul dari draf sebelumnya; nilai-nilai itu bukan dari tpl-02 dan perlu diputuskan kurator apakah dipertahankan sebagai controlled vocabulary baru atau dipindah ke isi artikel saja.

## 3. Sumber yang dibuka / dicek (2026-12-08)

Penomoran EV melanjutkan draf sebelumnya (EV-ID-000001 s.d. 000015 sudah dipakai). EV baru di draf ini: 000016–000023.

| ID yang diusulkan | Sumber | Tingkat | Hasil |
|---|---|---|---|
| EV-ID-000001 | UU No. 33/2014, peraturan.go.id | A | Dipakai ulang dari draf sebelumnya |
| EV-ID-000002 | PP No. 42/2024, JDIH BPK | A | Dipakai ulang |
| EV-ID-000003 | PP No. 40/2026, ringkasan BSPJI Pontianak | C | Dipakai ulang; teks JDIH penuh belum dibuka |
| EV-ID-000008 | BPJPH, MRA/RA 20 Mei 2026 | A | Dipakai ulang |
| EV-ID-000009 | BPJPH, RA 31 LHLN H20 Summit 2025 | A | Dipakai ulang |
| EV-ID-000010 | BPJPH, Yongma Logis, 1 Des 2026 | A | Dipakai ulang |
| EV-ID-000011 | OSS RBA, KBLI 52102 | A | Dipakai ulang |
| EV-ID-000016 | AHK/EKONID, analisis PP 40/2026 | D | Baru — koroborasi sekunder Pasal II 1b |
| EV-ID-000017 | PerBPJPH No. 3/2023, teks peraturan (salinan PDF BBIA) | A | Baru — teks dibuka via pencarian |
| EV-ID-000018 | BPJPH, Panduan RSHLN (Kepkaban 221/2025), PDF resmi | A | Baru — biaya Rp 800.000 terverifikasi |
| EV-ID-000019 | JDIH BPJPH, daftar dokumen: SE BPJPH No. 2/2026 | A | Baru — daftar JDIH; teks SE belum dibuka penuh |
| EV-ID-000020 | MUI, Fatwa 11/2009 & 10/2018 | B | Baru — situs MUI |
| EV-ID-000021 | Prolegal, TDG / Permendag 33/2025 Lamp. II | D | Baru — ringkasan sekunder; teks primer belum dibuka |
| EV-ID-000022 | Faktual, pertemuan Wamendag–Maroko 9 Juli 2026 | D | Baru — tindak lanjut MRA, sebagian |
| EV-ID-000023 | PureGlobal, PP 40/2026 Pasal II 1b | D | Baru — koroborasi sekunder kedua untuk pencabutan LPPH |

Tidak ada sumber Tingkat E yang dipakai sebagai dasar verifikasi.

## 4. Konflik sumber dan temuan pengecekan yang TIDAK diselesaikan diam-diam

1. **Pencabutan LPPH — koroborasi menguat, bukti primer tetap belum dibuka.** Sebelumnya (catatan kurator 2026-12-07) pencabutan PerBPJPH 4/2026 hanya dikuatkan tiga analisis hukum sekunder. Pada 2026-12-08, AHK/EKONID dan PureGlobal — dua analisis independen — sama-sama menyatakan Pasal II angka 1 huruf b PP 40/2026 mencabut ketentuan pemastian kesesuaian produk halal luar negeri dalam PerBPJPH 4/2026, dan Pasal II angka 1 huruf a mengarahkan peraturan pelaksana disesuaikan. Ini menguatkan, tetapi **tetap koroborasi sekunder, bukan bukti primer**. Teks resmi penuh PP 40/2026 dari JDIH belum dibuka. Kurator tetap perlu memeriksa teks JDIH sebelum bagian ini dipakai sebagai fakta hukum definitif.
2. **Tingkat risiko KBLI 52102 — KONFLIK BARU.** Dokumen sumber menyatakan Menengah Rendah (Mikro/Kecil) dan Menengah Tinggi (Menengah/Besar) di bawah PP 28/2025. Pencarian 2026-12-08 menemukan sumber lain (kbli.co.id) yang menyatakan risiko Rendah untuk semua skala, sementara sumber lain (legalizin) menyebut Mikro/Kecil Menengah Rendah. Artikel **tidak menegaskan** tingkat risiko apa pun. Kurator perlu memeriksa lampiran PP 28/2025 secara langsung.
3. **Angka simulasi IoT + blockchain Rasul & Rinaldi (2026) — TIDAK DITEMUKAN.** Dokumen sumber mengutip simulasi 300 node dengan klaim: pelacakan 7 hari → <30 menit, paperwork −85%, akurasi IoT 99,8%, throughput 350 transaksi/detik, latensi <2 detik, kepercayaan konsumen +89%. Pencarian pada 2026-12-08 **tidak menemukan** publikasi dengan judul/penulis/angka itu. Artikel tidak memberi EV untuk klaim tersebut dan menampilkannya hanya di bagian "tidak terverifikasi, jangan dipakai sebagai fakta". Kurator wajib menemukan sumber primernya sebelum angka apa pun dipakai — atau menghapusnya. Hal yang sama berlaku untuk analisis bibliometrik 160 artikel Scopus (2015–2025) yang dikutip dokumen sumber tanpa tautan yang dibuka.
4. **Angka 0,5% etanol — nuansa penting.** Fatwa MUI 10/2018: angka 0,5% adalah batas untuk **minuman**. Artikel menuliskan nuansa itu secara eksplisit, karena dokumen sumber dan ringkasan umum sering menggeneralisasikannya ke semua produk.
5. **Daftar lengkap 31 LHLN penerima RA — tetap celah data.** Artikel BPJPH tidak memuat daftar namanya. Dokumen sumber menyebut 127 LHLN aktif di direktori BPJPH dengan kedaluwarsa sekitar 2028–2030; angka 127 itu belum dicek langsung ke direktori dalam penyusunan draf ini.
6. **Tabel penahapan PP 40/2026** disalin dari dokumen sumber. Secara umum sejalan dengan analisis AHK (UMK s.d. 17 Okt 2028, impor mulai 18 Okt 2028, kosmetik/kimia/rekayasa genetik s.d. 17 Okt 2028), tetapi kurator perlu menetapkan penahapan per kelompok dari teks PP 40/2026 sebelum dipakai sebagai fakta umum.

## 5. Hal yang belum terverifikasi / tidak ditegaskan di artikel

- Rincian 8 PB UMKU sektoral KBLI 52102 (SMKPO, NKV, SKP/HACCP, SPPB-PSAT) — dari dokumen sumber saja, belum dicek portal OSS-RBA satu per satu.
- Parameter suhu spesifik (°C) ruang dingin vs. ruang beku; standar GSO 2055-1, OIC/SMIIC 1:2019, UAE.S 2055-1, MS 2400-1; multi-sensor dataloggers, drip trays, selimut termal reflektif, tarmac >50°C — dari dokumen sumber saja.
- Lampiran SJPH 5, 6, 8, 11, 14, 15; prinsip ALCOA; FIFO/FEFO; wash certificates; PTI; bolt seals; WMS put-away locks; Sertifikat Kebersihan kapal curah; Sertifikat Validasi Samak — dari dokumen sumber saja; Manual SJPH belum dibuka penuh.
- Frekuensi audit internal (1x/tahun SJPH vs 2x/tahun HAS 23000), Annual Surveillance Audits, verifikasi samak via ATP swab — dari dokumen sumber saja.
- Metode penelusuran perisa (pemetaan CAS ke Halal Positive List SK12 LPPOM / KMA 1360/2021; FTIR, GC-MS, Real-Time PCR); kadar perisa 2–5% dan dosis eceran 1–2% — dari dokumen sumber saja.
- Alur keputusan 4 tahap pengemulsi; rincian E470–E495 dan E422 satu per satu; studi kasus Perisa Daging dan Perisa Vanila Cair — dari dokumen sumber saja.
- Klasifikasi enzim Level 1/Level 2, media fermentasi, studi kasus Asam Hialuronat dan probiotik/keju, contoh THIDA nomor 116 — dari dokumen sumber saja; tidak ada daftar lengkap merek media kultur bersertifikat halal.
- Rincian tahapan audit LHLN (minimal 3 dewan syariah, 3 auditor halal, lab ISO 17025), masa berlaku akreditasi LHLN 4 tahun dan perpanjangan 60 hari kerja — dari dokumen sumber; perlu cek lampiran PerBPJPH 3/2023 pasal per pasal.
- Rincian Pasal 147 PP 42/2024, aturan co-label RSHLN, pembaruan 60 hari, HS Code 8 digit — dari dokumen sumber; biaya Rp 800.000 sudah terverifikasi via EV-000018.
- Rincian Pasal 4A UU 6/2023 (self-declare UMK), Pasal 161 ayat (2)–(3) PP 42/2024 jo. PP 40/2026, rincian delegasi Maroko 9–10 Juli 2026 — dari dokumen sumber saja.
- Klaim PT Sreeya Sewu Indonesia (Halal Blockchain dengan HARA) — tidak dimasukkan sebagai fakta, tidak ada sumber primer dengan URL yang dibuka.
- Contoh program pilar Youth (UNIDA Gontor, Majelis Subuh GenZi) — belum diverifikasi dari sumber primer.
- Teks resmi penuh PP 40/2026 dari JDIH; teks primer Permendag 33/2025, PP 28/2025, UU 6/2023, dan SE BPJPH 2/2026 — belum dibuka penuh.
- Angka nominal biaya implementasi (Rp/USD) dan data empiris TCO bagi UKM; kapasitas nasional cold storage terakreditasi halal; persentase RPH halal; kuota sertifikasi gratis UMK — semuanya `unknown` di dokumen sumber dan tetap `unknown` di sini.

## 6. Entri berikutnya yang diusulkan (belum dibuat)

Dari tabel ekstraksi §4 dokumen sumber, dengan celah data yang sama:

- **RG** — UU 6/2023, PP 28/2025, Permendag 33/2025, Permenperin 40/2025, PerBPJPH 3/2023, Kepkaban 221/2025, SE BPJPH 2/2026 (PP 40/2026 sudah diusulkan sebagai RG-ID-000003 di draf sebelumnya, `effective_date: "2026-10-14"`).
- **IN** — Perisa & pelarut etanol, pengemulsi (E471, E472, polisorbat, gliserol), enzim & media fermentasi (pepton, kasein, rennet). Masing-masing butuh EV kimia/regulasi primer sebelum dibuat.
- **FC** — Cold Storage (KBLI 52102) sebagai fasilitas; RPH/RPU sebagai fasilitas hulu. Butuh EV spesifik per fasilitas, bukan generalisasi dari KBLI.
- **OR** — BPJPH sebagai otoritas; IMANOR Maroko; LHLN; Yongma Logis dan PT Sreeya Sewu Indonesia sebagai pelaku usaha (Yongma sudah punya EV-ID-000010 untuk sertifikasinya; Sreeya belum punya EV).
- **CE** — tidak ada nomor sertifikat yang ditulis, ditebak, atau digeneralisasi di draf ini. Sertifikat Yongma (via GL Halal Certification Center) butuh nomor dan pemilik hukum yang dicek kurator sebelum jadi entri CE.
- **RL / EV** — relasi MRA/RA (BPJPH–IMANOR, BPJPH–31 LHLN) hanya boleh dibuat sebagai RL bila ada EV yang mendukungnya (EV-ID-000008, EV-ID-000009, EV-ID-000016–000023 sudah diusulkan di atas).

## 7. Checklist QC

- [x] YAML frontmatter ter-parse (divalidasi setelah penulisan — lihat catatan di bawah).
- [x] Status tetap `draft` / `unverified`, `verified_by: ""`.
- [x] Tidak ada penentuan halal/tidaknya produk apa pun.
- [x] Tidak ada nomor sertifikat yang ditulis atau ditebak.
- [x] Tidak ada relasi yang diasumsikan tanpa EV.
- [x] Tidak ada sumber Tingkat E sebagai dasar verifikasi.
- [x] Konflik sumber dicatat sebagai konflik, bukan dipilih diam-diam (risiko KBLI 52102, angka simulasi Rasul & Rinaldi, pencabutan LPPH).
- [x] File tujuan belum ada di repo (cek duplikasi 2026-12-08, head `77ad398`).
- [ ] Kurator memutuskan: nomor EV/RG definitif, nilai `entity_type` dan `evidence_quality` untuk artikel panduan, konflik risiko KBLI dan angka simulasi, status RSHLN/LPPH dari teks JDIH, dan apakah draf ini dipertahankan terpisah / digabung / menggantikan draf empat simpul — serta apakah draf ini lengkap untuk `review`.
