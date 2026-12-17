# Rekap Pengiriman Jalur E — Rantai Nilai F&B per Tahap (KB-ID-000025 s.d. 000029)

Disusun 14 Desember 2026, sesudah kelima tahap selesai didrafkan.
Rekap ini merangkum sepuluh berkas Jalur E untuk checkpoint manusia
dan unggah ke ANTRIAN ENTRI; isi rinci tiap tahap tetap di catatan
pengiriman masing-masing. Semua entri berstatus draft/unverified,
`verified_by` kosong, dan belum ada yang di-push ke repo.

## Berkas yang diunggah

Batch 1 (target intake 18.00 WIB, 14 Desember 2026):

1. `rantai-nilai-fb-tahap-hulu.md` — KB-ID-000025
2. `catatan-pengiriman-jalur-e-hulu.md`
3. `rantai-nilai-fb-tahap-pengolahan.md` — KB-ID-000026
4. `catatan-pengiriman-jalur-e-pengolahan.md`

Batch 2:

5. `rantai-nilai-fb-tahap-distribusi-dan-logistik.md` — KB-ID-000027
6. `catatan-pengiriman-jalur-e-distribusi.md`
7. `rantai-nilai-fb-tahap-ritel-dan-penyajian.md` — KB-ID-000028
8. `catatan-pengiriman-jalur-e-ritel.md`
9. `rantai-nilai-fb-tahap-konsumen-dan-pasca-konsumsi.md` — KB-ID-000029
10. `catatan-pengiriman-jalur-e-konsumen.md`

## Hasil cek konsistensi antar-entri (14 Desember 2026)

- Kelima entri: `version_status: draft`, `publication_status: draft`,
  `verification_status: unverified`, `verified_by: ""`,
  `related_regulation_ids: []` (menunggu entri RG dan rekonsiliasi
  Jalur A), `compliance_deadlines: []`.
- Sitasi bukti terdaftar hanya EV-ID-000030 dan EV-ID-000036 (Hulu),
  dan EV-ID-000036 saja (empat tahap lain). Tidak ada nomor EV baru
  yang dibuat Jalur E.
- Sembilan indikator Green–Halal–Youth skala 0–3 hadir lengkap di
  tiap tahap (45 kode): `E-HULU-*`, `E-OLAH-*`, `E-DIST-*`,
  `E-RITEL-*`, `E-KONS-*`.
- Awalan kode indikator Konsumen diselaraskan dari `E-KONSUMEN-*`
  menjadi `E-KONS-*` pada 14 Desember 2026 atas keputusan
  penanggung jawab Jalur E, mengikuti pola singkatan tahap lain.
- Rujukan internal antar-entri konsisten: KB-ID-000002 (empat
  simpul) di kelima tahap, KB-ID-000005 di Hulu, KB-ID-000006 di
  Pengolahan, dan rujukan berantai ke tahap sebelum/sesudahnya.

## Antrean pendaftaran bukti ke registrar Jalur A

Total 20 butir tercatat di lima catatan pengiriman, tetapi dua di
antaranya rujukan silang — jadi **18 sumber unik** yang perlu nomor
EV baru (mulai EV-ID-000052):

- Hulu (7): jasa penyembelihan sebagai sektor hulu; Nomor Kontrol
  Veteriner (NKV); pakan ternak dan unsur babi; rantai dingin dan
  ketertelusuran hasil perikanan; teks keputusan kriteria SJPH;
  petani milenial dan regenerasi; kehilangan pangan pascapanen.
- Pengolahan (3 baru): pedoman SJPH jasa pengolahan/maklon
  (Keputusan 382/2026); titik kritis bahan makanan olahan; industri
  hijau manufaktur. Teks kriteria SJPH di catatan Pengolahan adalah
  sumber yang sama dengan butir 5 Hulu — **jangan didaftarkan dua
  kali**.
- Distribusi (2): pedoman SJPH jasa penyimpanan, pengemasan,
  pendistribusian (Keputusan 406/2026, teks resmi JDIH sudah dibuka;
  isi Lampiran lebih dalam belum dibaca tuntas); rantai dingin
  pangan olahan beku (penjelasan BPOM, teks penuh belum terbuka,
  klaim masih berdasarkan cuplikan).
- Ritel (4): pedoman SJPH jasa penyajian (Keputusan 375/2026);
  pedoman SJPH jasa penjualan (Keputusan 376/2026); higiene
  sanitasi pangan siap saji (Permenkes 2/2023); label halal hanya
  sesudah bersertifikat (sosialisasi BPJPH — untuk klaim normatif
  perlu teks ketentuan label). Teks penuh 375/2026 dan 376/2026
  belum dibuka; URL di catatan masih halaman daftar JDIH.
- Konsumen (2 baru): pengelolaan sampah berbasis keluarga
  (sosialisasi KLHK); keamanan donasi/penyaluran pangan (infografis
  IndonesiaBaik mengutip BPOM). Kajian food loss and waste Bappenas
  di catatan Konsumen adalah kebutuhan yang sama dengan butir
  kehilangan pangan di catatan Hulu — **rujuk silang, jangan
  didaftarkan ulang**.

## Hal terbuka di luar draf

- Konflik Keputusan 382/2026 Bab II angka 5 (fasilitas jasa
  pengolahan bersertifikat tidak perlu diperiksa auditor untuk
  pengajuan produk) versus pembacaan "tidak ada jalan pintas"
  KB-ID-000006 — menunggu keputusan kurator; entri Pengolahan tidak
  memilih salah satu.
- Tenggat jasa pengolahan, penyimpanan/pengemasan/pendistribusian,
  penjualan, dan penyajian tidak ditetapkan di entri konsep; itu
  wilayah entri RG dan kurator.
- Tabel rekonsiliasi nomor EV lama dan entri RG dari Jalur A untuk
  melengkapi `related_regulation_ids` dan sitasi lama.
- ID panduan Jalur B dan ID entri masalah Jalur C untuk melengkapi
  rujukan praktik baik dan masalah khas.
- Penyelarasan kosakata `value_chain_stage` tpl-03 untuk tahap
  ritel dan konsumen oleh kurator/Raya.
- Definisi kelompok umur pemuda IPPH untuk indikator Youth.

## Checkpoint manusia sebelum unggah

- [ ] Buka setiap `source_url` di lima catatan pengiriman dan
      pastikan menopang klaimnya; perhatikan butir yang ditandai
      belum terbuka penuh (BPOM pangan beku, Keputusan 375/2026 dan
      376/2026, isi Lampiran Keputusan 406/2026).
- [ ] Periksa angka, tanggal, dan nama regulasi terhadap sumber.
- [ ] Pastikan frontmatter kelima entri draft/unverified dan
      `verified_by` kosong (sudah dicek di rekap ini, tetap
      konfirmasi visual).
- [ ] Pastikan tidak ada nama perusahaan dan tidak ada angka pasar
      tanpa bukti di entri.
- [ ] Unggah Batch 1 sebelum intake 18.00 WIB; Batch 2 menyusul
      sesudah pemeriksaan, atau bersamaan bila sudah lolos.
