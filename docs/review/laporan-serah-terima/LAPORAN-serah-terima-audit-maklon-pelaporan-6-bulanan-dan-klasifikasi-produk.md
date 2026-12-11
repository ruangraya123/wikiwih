# Laporan Serah Terima — Audit Maklon, Pelaporan 6 Bulanan, dan Klasifikasi Produk Wajib Halal

**Tanggal:** 2026-12-11
**Sumber tugas:** `workspace/user/files/wih-domain-02-day3-audit-maklon-pelaporan-klasifikasi.md` — Panduan Riset Proses Halal Day 3 WIH
**Repo tujuan:** `ruangraya123/wikiwih`, branch `main`
**Lokasi file draf:** `02-proses-halal-dan-keterlacakan/panduan-keterlacakan/audit-maklon-pelaporan-6-bulanan-dan-klasifikasi-produk.md`
**Status:** `publication_status: draft`, `verification_status: unverified`, `verified_by: ""`
**Kurator:** Ibrahim Aji (satu-satunya yang menetapkan `verified` / `published` dan merge ke `main`)

## 1. Keputusan cakupan

Dokumen sumber adalah sintesis Day 3 Domain 2, bukan satu entri entitas:
audit maklon, pelaporan 6 bulanan dan sanksi, harmonisasi 382/2026 vs
PP 40/2026, klasifikasi 387/2026, penahapan B2B dan ketertelusuran
kimiawi, batas Pasal 157–158 dan pengujian produk campuran, perubahan
KMA 1360/2021 ke Keputusan 301/2026, pilar Green/Halal/Youth, plus tabel
ekstraksi 9 entitas.

Satu topik = satu entri. Yang dibuat adalah **satu artikel panduan
proses** — "Audit Maklon, Pelaporan 6 Bulanan, dan Klasifikasi Produk
Wajib Halal" — bukan 9 entri sekaligus. Entitas tabel ekstraksi dicatat
sebagai usulan entri berikutnya di §9 artikel dan §6 laporan ini, tanpa
ID permanen baru.

Hubungan dengan draf sebelumnya: melengkapi
`proses-sertifikasi-halal-reguler-bpjph.md`,
`keterlacakan-rantai-pasok-halal-empat-simpul.md`, dan
`proses-halal-dan-keterlacakan-digital-rantai-pasok.md`. Isinya tumpang
tindih sebagian dengan catatan riset yang sudah ada
(`riset-keputusan-382-2026-maklon.md`,
`riset-keputusan-387-2026-taksonomi-produk.md`,
`riset-Q33-penahapan-maklon-382-vs-pp40.md`); catatan riset itu tidak
diubah. Kurator memutuskan apakah draf-draf panduan digabung atau
dipertahankan terpisah.

Tidak ada duplikasi di repo: pencarian kode `maklon` di
`ruangraya123/wikiwih` mengembalikan 0 hasil dan file tujuan belum ada
(cek `get_file_contents` 2026-12-11). Head `main` terakhir:
`a8730d9583e97c45d044079b77cb9f93b3afc19e` (merge PR #6, deploy Quartz,
2026-12-10).

## 2. Pilihan template

Tidak ada template khusus artikel panduan proses di `_templates/` repo.
Dipakai `tpl-02-proses-halal-ingredient.md` sebagai template terdekat,
dibaca ulang dari repo 2026-12-11 (SHA
`30609a50dde2764fedd3da009c0aea383eb731bc`, sama dengan draf
sebelumnya). README repo juga dibaca ulang hari yang sama. Tidak dibuat
template baru.

Konsekuensi yang harus diputuskan kurator, sama seperti draf
sebelumnya:

- Artikel panduan **bukan entri entitas**, jadi **tidak diberi ID
  permanen** — frontmatter memakai `id: ""`.
- `entity_type: "process_guide"` adalah penanda artikel panduan, **bukan**
  nilai controlled vocabulary tpl-02 (yang hanya mengenal `ingredient`).
- `evidence_quality: primary_official` di frontmatter **tidak mewakili
  campuran bukti** artikel ini (A, B, C, dan D). Campuran itu dilaporkan
  di sini, bukan disembunyikan di balik satu nilai.
- `traceability_checkpoints` memakai empat nilai simpul dari draf
  sebelumnya; kurator memutuskan apakah itu controlled vocabulary baru
  atau cukup di isi artikel.

## 3. Sumber yang dibuka / dicek (2026-12-11)

Penomoran EV melanjutkan draf sebelumnya (terakhir EV-ID-000023). EV baru:
EV-ID-000024–EV-ID-000037. EV-ID-000002 (PP 42/2024) dan EV-ID-000003
(PP 40/2026) dipakai ulang.

Yang **benar-benar dibuka** dalam penyusunan draf ini hanya tiga
metadata resmi:

| ID | Sumber | Tingkat | Hasil cek |
|---|---|---|---|
| EV-ID-000024 | Kepkaban BPJPH 382/2026, JDIH BPJPH | A | Judul, ditetapkan/diundangkan 13 Okt 2026 di Jakarta, status "Masih Berlaku" terkonfirmasi. Isi Diktum/Lampiran tidak dibuka. |
| EV-ID-000026 | Perban BPJPH 2/2026, JDIH BPK | A | Ditetapkan 11 Mei 2026, diundangkan/berlaku 5 Jun 2026, BN 2026 (365), 19 hlm, status berlaku. Isi pasal tidak dibaca pasal demi pasal. |
| EV-ID-000002 | PP 42/2024, JDIH BPK | A | Ditetapkan/diundangkan/berlaku 17 Okt 2024, LN 2024 No. 229, TLN No. 6998. |

Sumber lain dalam daftar EV artikel (EV-ID-000003, 000025, 000027–000037)
dicantumkan dengan URL sebagaimana dirujuk dokumen sumber Day 3, tetapi
**belum dibuka penuh** dalam penyusunan draf ini. Artikel menandai
klaim yang bergantung padanya sebagai berasal dari dokumen sumber.
Kurator perlu membuka teks primernya — terutama Lampiran Keputusan
387/2026, PP 40/2026, Keputusan 20/2023, dan Template Manual SJPH —
sebelum artikel dinaikkan ke `review`.

Sumber **tanpa URL** dalam dokumen sumber tidak diberi EV karena
`source_url` + `accessed_at` wajib: SE BPJPH No. 2/2026, Kepkaban BPJPH
No. 170/2025, KMA No. 1360/2021, Kepkaban BPJPH No. 301/2026 jo.
378/2026. Klaim yang bergantung padanya (pengawasan berkala 6 bulanan,
prinsip fungsi/peruntukan SE 2/2026, seluruh rincian *positive list*
301/2026) ditandai belum terverifikasi di artikel.

Sumber Tingkat E dalam dokumen sumber — Rajawangi Indonesia (wajib halal
deterjen) dan cek-bahan.vercel.app (alat bantu klasifikasi) — **tidak
diberi EV dan tidak dipakai** sebagai dasar apa pun, sesuai aturan
hierarki bukti. Sumber Tingkat D lain dalam dokumen sumber (Easybiz,
SIPR Consultant, Paralegal.id, Amal Najib) juga tidak diberi EV dalam
draf ini agar tidak mengaburkan dasar primer; hanya GlobalCosing
(EV-ID-000037, D) yang dipertahankan sebagai konteks klasifikasi
kosmetik, dan itu pun belum dibuka.

## 4. Konflik dan ketidakpastian yang TIDAK diselesaikan diam-diam

1. **Ketegasan harmonisasi 382 vs PP 40.** Draf Q33 (2026-12-10)
   mencatat "jasa pengolahan" termasuk "jasa terkait" Pasal 160 ayat
   (1a) **belum terkonfirmasi** dan belum ada amandemen/klarifikasi
   382/2026. Dokumen Day 3 merumuskan pembacaan yang sama secara
   definitif (tenggat mengikuti 18 Okt 2028, Lampiran 382 tetap acuan
   operasional). Artikel mencatatnya sebagai pembacaan dokumen sumber,
   bukan fakta hukum final. Kurator menetapkan rumusan akhirnya dari
   teks primer.
2. **Angka-angka Lampiran 387/2026** (504 halaman, 1.404 rincian, 20
   subkategori/±130 entri kosmetik, nomor PKRT 11.2.5 dan 11.2.7) dan
   **angka *positive list* 301/2026** (4.574 entri dan rinciannya, 9
   kriteria, 20 pengolahan minimal, berlaku penuh 1 Mar 2027) berasal
   dari dokumen sumber dan belum dicek ke Lampiran/naskah primer dalam
   penyusunan ini.
3. **Sanksi dan pengawasan:** rincian Pasal 17 dan Pasal 38–41 Perban
   2/2026, plafon denda Rp2 miliar, harmonisasi Kemenkeu, larangan
   *rework/downgrade*, serta ritme pengawasan Kepkaban 170/2025 berasal
   dari dokumen sumber. Hanya metadata Perban 2/2026 yang dicek
   langsung.
4. **Tidak ada *tie-breaker*** eksplisit untuk produk multi-kriteria di
   Keputusan 387/2026 menurut dokumen sumber; artikel tidak mengarang
   aturan prioritas pengganti.
5. **Etanol <0,5%** ditulis eksplisit sebagai batas produk akhir
   **minuman**, bukan generalisasi semua produk, dan ketiadaan ambang
   toleransi bahan haram/najis dicatat apa adanya dari dokumen sumber.

## 5. Hal yang belum terverifikasi / `unknown`

- Naskah penyesuaian formal Diktum KEDUA Kepkaban 382/2026 pasca-PP
  40/2026.
- Kuota pengurangan *mandays* numerik bagi mitra maklon bersertifikat
  jasa pengolahan.
- Nama menu SIHALAL dan tanggal batas unggah seragam laporan 6 bulanan.
- Aturan turunan Kemenkeu tentang tarif/mekanisme bayar denda
  administratif.
- Naskah primer KMA 1360/2021 dan Kepkaban 301/2026 jo. 378/2026;
  perubahan item per item; alasan biji kacang merah keluar dari daftar
  pengecualian; daftar produk yang berbalik bebas → wajib.
- *Limit of detection* tiap laboratorium LPH per parameter uji.
- Naskah akademik di balik Pasal 157–158 PP 42/2024.
- Isi pasal demi pasal PP 40/2026, Kepkaban 387/2026, Kepkaban 20/2023,
  78/2023, 80/2024, 22/2024, Template Manual SJPH, FM-8.6.12, dan
  panduan Istana UMKM BPOM dalam penyusunan draf ini.

## 6. Entri berikutnya yang diusulkan (belum dibuat)

- **RG** — Kepkaban BPJPH 382/2026, Kepkaban BPJPH 387/2026, Kepkaban
  BPJPH 170/2025, Perban BPJPH 2/2026, KMA 1360/2021, Kepkaban BPJPH
  301/2026 jo. 378/2026, SE BPJPH 2/2026 (PP 40/2026 sudah diusulkan
  sebagai RG-ID-000003 di draf sebelumnya, `effective_date: "2026-10-14"`).
  Masing-masing butuh teks primer dengan URL resmi sebelum dibuat.
- **IN** — bahan kimiawi proses, perisa, pengemulsi, enzim/pepton,
  produk campuran. Butuh EV primer per bahan.
- **FC** — fasilitas maklon/jasa pengolahan sebagai tipe fasilitas;
  entri FC konkret butuh fasilitas spesifik, bukan generalisasi.
- **OR** — BPJPH, LPH, BPOM sebagai organisasi/otoritas.
- **CE** — tidak ada nomor sertifikat yang ditulis, ditebak, atau
  digeneralisasi di draf ini.
- **RL / EV** — relasi antar regulasi (382 tunduk penyesuaian PP 40,
  301 menggantikan kerangka KMA 1360) hanya boleh dibuat sebagai RL bila
  EV primernya sudah dibuka dan mendukungnya.

## 7. Checklist QC

- [x] YAML frontmatter ter-parse (divalidasi setelah penulisan).
- [x] Status tetap `draft` / `unverified`, `verified_by: ""`.
- [x] Tidak ada penentuan halal/tidaknya produk apa pun.
- [x] Tidak ada nomor sertifikat yang ditulis atau ditebak.
- [x] Tidak ada relasi yang diasumsikan tanpa EV; entitas usulan tanpa ID baru.
- [x] Tidak ada sumber Tingkat E sebagai dasar verifikasi; sumber E tidak diberi EV.
- [x] Konflik/ketidakpastian dicatat, bukan dipilih diam-diam (harmonisasi 382/PP 40, angka Lampiran 387 dan *positive list* 301).
- [x] Duplikasi repo dicek: file tujuan belum ada, pencarian `maklon` 0 hasil, head `main` dicatat.
- [ ] Teks primer Lampiran 387/2026, 301/2026, 170/2025, SE 2/2026 dibuka kurator sebelum `review`.

## 8. Pengiriman

Draf ini **belum dikirim** ke repo `ruangraya123/wikiwih`. Pengiriman
hanya atas persetujuan user, sebagai branch `konten/audit-maklon-pelaporan-6-bulanan-dan-klasifikasi-produk`
+ draft PR ke `main` berisi artikel + laporan ini (2 file), tanpa merge.
Merge dan penetapan `verified`/`published` hanya oleh kurator Ibrahim Aji.
