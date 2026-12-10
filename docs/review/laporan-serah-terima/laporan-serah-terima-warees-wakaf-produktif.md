# Laporan Serah Terima — Entri WIH: Benchmark Wakaf Produktif WAREES Singapura

Tanggal: 2026-12-07 · Penyusun: muse.ai · Kurator: Ibrahim Aji
Status akhir paket ini: `draft` (belum `review`, bukan `verified`, bukan `published`, tidak di-merge dan tidak di-PR-kan)

## 1. File yang diserahkan

1. Artikel utama: `artikel/OR-ID-XXXXXX-benchmark-wakaf-produktif-warees-singapura.md`
   - Kode OR (studi kasus wakaf produktif), template `tpl-04-wakaf-produktif-kasus.md` dari salinan yang dibundel di skill Buat Wiki.
   - Tujuan di repo: `04-wakaf-produktif-dan-masjid/studi-kasus-wakaf/`
   - Nama file final mengikuti penetapan ID oleh kurator: format `<KODE-ID>-<slug>.md`.
2. Lima file EV di folder `ev/` (lihat bagian 3).
3. Laporan ini.
4. RL: **tidak dibuat** — lihat bagian 4.

## 2. Sumber bahan

Materi awal adalah laporan yang diserahkan James (`laporan-kb-wih-wakaf-warees.md`).
Sesuai aturan skill v2, pengecekan duplikasi di repo adalah tugas kurator saat
review — agen tidak memeriksa repo untuk duplikasi dan hanya mengusulkan ID
(penanda XXXXXX) di paket ini.

## 3. Daftar EV yang dibuat

| ID usulan | Sumber | Tingkat | Alasan |
| :--- | :--- | :--- | :--- |
| EV-ID-XXXXXX-warees-about-us | WAREES Investments, halaman About resmi, dibuka penuh 2026-12-07 | B `primary_entity` | Situs resmi entitas yang menjadi subjek entri |
| EV-ID-XXXXXX-mccy-pengelolaan-aset-wakaf | MCCY Singapura, "Management of Wakaf Assets", dibuka penuh 2026-12-07 | A `primary_official` | Jawaban resmi pemerintah Singapura tentang tata kelola wakaf menurut AMLA |
| EV-ID-XXXXXX-sc-malaysia-waqf-assets-2014 | Securities Commission Malaysia, *Waqf Assets* (2014) | C `institutional` | Publikasi resmi regulator Malaysia; untuk fakta Singapura sifatnya studi banding, bukan primer MUIS |
| EV-ID-XXXXXX-ascott-lyf-chinatown-2026 | The Ascott Limited, siaran pers lyf Chinatown Singapore, 13 Mei 2026 | B `primary_entity` | Resmi Ascott; hanya menopang fakta lyf (90 unit, dibuka 3 Juli 2026, Jamae Chulia Heritage), bukan relasi Ascott–WAREES |
| EV-ID-XXXXXX-laporan-kb-wih-wakaf-warees | Laporan yang diserahkan James, 2026-12-07 | D `secondary_source` | Materi serahan tanpa URL; berkas pendukung yang dirujuknya tidak ikut diserahkan. Hanya menopang usulan transposisi, bukan fakta Singapura |

Tidak ada EV Tingkat E yang dipakai.

## 4. Entri pendukung yang diusulkan (belum dibuat)

- **OR praktik_indonesia (perlu, sebagai entri tersendiri):** Pesantren Gontor;
  SPBU Muhammadiyah Lumajang (lebih tepat FC/OR — kurator yang menetapkan);
  Sinergi Foundation. Ketiganya disebut di laporan serahan tanpa sumber primer,
  jadi belum dibuatkan entri dalam paket ini.
- **FC (usulan):** Wakaf Bencoolen; The Red House; 11 Beach Road; lyf Chinatown
  Singapore / Jamae Chulia Heritage — sebagai fasilitas tersendiri bila kurator
  menginginkan perincian per aset.
- **OR (usulan):** MUIS sebagai organisasi otoritas tersendiri, terpisah dari
  studi kasus WAREES ini.
- **RL:** belum dibuat. Relasi yang paling jelas (MUIS memiliki WAREES; WAREES
  mengelola aset wakaf) tidak mempunyai predikat yang pas di controlled
  vocabulary tpl-09 (`manufactures_product`, `owns_brand`, `operates_facility`,
  `supplies_ingredient`, `certified_under`, `member_of`, `located_in`,
  `supplies_to`). Memaksakan predikat akan melanggar aturan controlled
  vocabulary — diserahkan ke kurator.
- **CE / RG:** tidak ada. Entri ini tidak memuat sertifikat halal dan tidak
  membuat entri regulasi; AMLA hanya dirujuk sebagai konteks tata kelola.

## 5. Checklist serah terima (diisi apa adanya)

- [ ] ID unik & penamaan file: **belum terpenuhi** — ID artikel dan EV masih usulan berpenanda XXXXXX, menunggu penetapan kurator (cek duplikasi juga wewenang kurator saat review, sesuai skill v2).
- [x] Bukti tersedia: 5 EV dengan `source_url` dan `accessed_at` tercatat (satu EV materi serahan memang tanpa URL dan itu dinyatakan eksplisit).
- [ ] Verifikasi manusia selesai: belum — `verified_by` kosong, `verification_status: unverified`, memang hanya kurator yang boleh mengisinya.
- [x] Kepatuhan nilai netral: fakta, usulan transposisi, dan hal yang belum diketahui dipisahkan secara eksplisit di artikel.
- [x] Klasifikasi akses aman: artikel `public`; EV laporan serahan `submitted`.
- [ ] Siap diterjemahkan Raya: belum dinilai — entri masih `draft`, dan Raya hanya boleh memakai entri `verified`/`review`.

## 6. Hal yang belum terverifikasi

1. **Perbedaan angka 11 Beach Road:** situs resmi WAREES menyebut migrasi **43** wakaf berpenghasilan rendah; literatur akademik menyebut **20** tanah/properti wakaf yang di-istibdal dengan sukuk musyarakah S$25 juta untuk gedung seharga S$31,5 juta. Keduanya dicatat di artikel; kurator yang memutuskan angka/pencatatan final (atau menandainya `disputed`).
2. Rincian sukuk Bencoolen (S$35 juta) berasal dari publikasi SC Malaysia (Tingkat C), bukan dokumen primer MUIS/WAREES yang dibuka dalam penyusunan ini.
3. Relasi pengembangan Jamae Chulia Heritage oleh anak perusahaan WAREES dan kemitraan operasionalnya dengan Ascott untuk lyf Chinatown: dinyatakan di laporan serahan dan media, tetapi belum didukung sumber primer yang dibuka di paket ini. Siaran pers Ascott sendiri tidak menyebut WAREES.
4. Laporan keuangan tahunan WAREES, porsi modal, imbal hasil historis sukuk, rincian bagi hasil skema 3I, kontrak Ascott, dan nilai transaksi istibdal: tidak dibuka, tidak dicatat sebagai fakta.
5. Studi kasus Indonesia (Gontor, SPBU Muhammadiyah Lumajang, Sinergi Foundation): belum diperiksa ke sumber primer apa pun.
6. Usulan transposisi (Knowledge Istibdal, Guest House Masjid Wisata), skema hukum unit komersial pendukung di Indonesia, daftar masjid percontohan, dan angka basis data sekitar 800 ribu masjid Kemenag: rumusan laporan serahan, belum terverifikasi.
7. Klaim landasan historis di laporan serahan (antara lain rujukan hadis wakaf Umar bin Khattab) tidak dimasukkan ke artikel karena di luar lingkup entri OR ini dan belum diperiksa.

## 7. Pertanyaan untuk kurator (Ibrahim Aji)

1. ID final apa untuk studi kasus benchmark ini, dan apakah slug/folder tujuannya `04-wakaf-produktif-dan-masjid/studi-kasus-wakaf/` sudah tepat?
2. Bagaimana pencatatan resmi perbedaan angka 11 Beach Road (43 versi WAREES vs 20 versi literatur) — dicatat ganda dengan catatan, atau ditandai `disputed`?
3. Apakah predikat relasi baru (mis. `owns_subsidiary` / `manages_asset`) akan ditambahkan ke controlled vocabulary tpl-09 supaya relasi MUIS–WAREES dapat dibuat sebagai RL?
4. Apakah studi kasus Indonesia (Gontor, SPBU Muhammadiyah Lumajang, Sinergi Foundation) dibuat sebagai entri OR terpisah berikutnya?

## 8. Pilihan template (dinyatakan eksplisit)

Template yang dipakai: **tpl-04-wakaf-produktif-kasus.md**, salinan yang dibundel
di skill Buat Wiki (sama isinya dengan `_templates/` di repo). Bidang khas masjid
wisata di template (`kemenag_masjid_ref_id`, province/city Indonesia) dikosongkan
atau disesuaikan untuk benchmark Singapura, dan dinyatakan di sini. Tidak ada
template baru yang dikarang.
