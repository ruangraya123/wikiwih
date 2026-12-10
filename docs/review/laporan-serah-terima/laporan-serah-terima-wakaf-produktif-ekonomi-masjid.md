# Laporan Serah Terima — Entri WIH: Model Wakaf Produktif dan Ekonomi Masjid

Tanggal: 2026-12-09 · Penyusun: muse.ai · Kurator: Ibrahim Aji
Status akhir paket ini: `draft` (belum `review`, bukan `verified`, bukan `published`, tidak di-merge dan tidak di-PR-kan)

## 1. File yang diserahkan

1. Artikel utama: `artikel/OR-ID-XXXXXX-model-wakaf-produktif-dan-ekonomi-masjid.md`
   - Kode OR (entri sintesis model wakaf produktif, domain `04-wakaf-produktif-dan-masjid`), template `tpl-04-wakaf-produktif-kasus.md` dari salinan yang dibundel di skill Buat Wiki.
   - Tujuan di repo (usulan): `04-wakaf-produktif-dan-masjid/`
   - Nama file final mengikuti penetapan ID oleh kurator: format `<KODE-ID>-<slug>.md`.
2. Delapan file EV di folder `ev/` (lihat bagian 3).
3. Laporan ini.
4. RL: **tidak dibuat** — lihat bagian 4.

## 2. Sumber bahan

Materi awal adalah laporan yang diserahkan James (`laporan-wakaf-produktif-ekonomi-masjid.md`, 9 Desember 2026).
Sesuai aturan skill v2, pengecekan duplikasi di repo adalah tugas kurator saat
review — agen tidak memeriksa repo untuk duplikasi dan hanya mengusulkan ID
(penanda XXXXXX) di paket ini. Satu tumpang tindih yang sudah diketahui agen
dari paket sebelumnya dinyatakan terbuka di artikel dan di bagian 6 laporan ini.

## 3. Daftar EV yang dibuat

| ID usulan | Sumber | Tingkat | Alasan |
| :--- | :--- | :--- | :--- |
| EV-ID-XXXXXX-bwi-cwls | BWI, halaman resmi CWLS, dibuka penuh 2026-12-09 | B `primary_entity` | Situs resmi regulator/nazhir CWLS; menopang struktur CWLS dan seri SW |
| EV-ID-XXXXXX-djppr-kemenkeu-swr007 | DJPPR Kemenkeu, rilis SWR007 via BWI + materi CWLS Ritel Kemenkeu, dibaca 2026-12-09 | A `primary_official` | Rilis dan materi resmi pemerintah; menopang syarat CWLS Ritel dan imbalan SWR007 6,70% |
| EV-ID-XXXXXX-muis-strengthening-wakaf | MUIS, "Strengthening Wakaf", diperbarui 27 Okt 2026, dibuka penuh 2026-12-09 | B `primary_entity` | Situs resmi otoritas wakaf Singapura; menopang WRS dan istibdal |
| EV-ID-XXXXXX-warees-beranda-linimasa | WAREES Investments, beranda/linimasa resmi, dibuka penuh 2026-12-09 | B `primary_entity` | Situs resmi entitas; menopang profil WAREES dan angka apresiasi Bencoolen |
| EV-ID-XXXXXX-warees-bencoolen | WAREES Investments, halaman proyek Bencoolen, dibuka penuh 2026-12-09 | B `primary_entity` | Situs resmi pengelola proyek; menopang struktur Musharakah–Ijarah dan revitalisasi 2018 |
| EV-ID-XXXXXX-warees-the-red-house | WAREES Investments, halaman proyek The Red House, dibuka penuh 2026-12-09 | B `primary_entity` | Situs resmi pengelola proyek; menopang komposisi proyek dan angka skema 3I |
| EV-ID-XXXXXX-glow-bwi-jogokariyan | GLOW BWI (Tobroni, 2025), artikel Jogokariyan, dibuka penuh 2026-12-09 | C `institutional` | Publikasi konferensi/regulator yang merangkum kajian dan pemberitaan; menopang model Jogokariyan |
| EV-ID-XXXXXX-laporan-wakaf-produktif-ekonomi-masjid | Laporan yang diserahkan James, 2026-12-09 | D `secondary_source` | Materi serahan tanpa URL; hanya menopang rumusan sintesis dan penanda hal yang belum terverifikasi |

Tidak ada EV Tingkat E yang dipakai.

Catatan pengambilan: halaman tujuan `kemenkeu.go.id/cwls` yang dirujuk laporan
tidak terjangkau saat pengambilan teks pada 2026-12-09. Sebagai gantinya dipakai
rilis resmi DJPPR yang diterbitkan BWI dan materi CWLS Ritel resmi Kemenkeu
(media.kemenkeu.go.id) yang ditemukan lewat penelusuran pada tanggal yang sama —
keduanya dicatat di EV terkait.

## 4. RL: tidak dibuat

Relasi yang paling jelas dari materi ini — BWI mengelola CWLS, Kementerian
Keuangan menerbitkan SBSN untuk CWLS, MUIS memiliki WAREES, WAREES mengelola/
mengembangkan Wakaf Bencoolen dan The Red House, Ascott mengoperasikan apartemen
layanan Bencoolen — tidak mempunyai predikat yang pas di controlled vocabulary
tpl-09 (`manufactures_product`, `owns_brand`, `operates_facility`,
`supplies_ingredient`, `certified_under`, `member_of`, `located_in`,
`supplies_to`). Satu-satunya kandidat, `operates_facility` untuk
WAREES/Ascott → Bencoolen, mensyaratkan entri FC untuk Bencoolen yang belum ada
ID-nya. Memaksakan predikat akan melanggar aturan controlled vocabulary —
diserahkan ke kurator, sama seperti pada paket WAREES sebelumnya.

## 5. Entri pendukung yang diusulkan (belum dibuat)

- **OR praktik_indonesia (tersendiri):** Wakaf Salman ITB — agrowisata kebun
  anggur Ciburial dan inisiasi RS Salman Hospital hanya bersumber dari laporan
  serahan, belum diperiksa ke sumber primer YPM Salman ITB.
- **FC (usulan):** Masjid Jogokariyan (penginapan/BUMM), Wakaf Bencoolen,
  The Red House, RS Mata Achmad Wardi — sebagai fasilitas tersendiri bila kurator
  menginginkan perincian per aset.
- **RG (usulan):** UU No. 41 Tahun 2004 tentang Wakaf dan Fatwa DSN-MUI
  No. 73/DSN-MUI/XI/2008 tentang Musyarakah Mutanaqisah — keduanya dirujuk
  laporan serahan tetapi teksnya belum dibuka dalam paket ini.
- **OR/FC CWLS sebagai produk keuangan:** CWLS untuk sementara dicatat di dalam
  entri sintesis ini; bila kurator ingin entri instrumen tersendiri, kode dan
  templatenya perlu penetapan kurator (tidak ada template produk keuangan wakaf
  di 10 template yang dibundel).

## 6. Checklist serah terima (diisi apa adanya)

- [ ] ID unik & penamaan file: **belum terpenuhi** — ID artikel dan EV masih usulan berpenanda XXXXXX, menunggu penetapan kurator (cek duplikasi juga wewenang kurator saat review, sesuai skill v2).
- [x] Bukti tersedia: 8 EV dengan `source_url` dan `accessed_at` tercatat (satu EV materi serahan memang tanpa URL dan itu dinyatakan eksplisit).
- [ ] Verifikasi manusia selesai: belum — `verified_by` kosong, `verification_status: unverified`, memang hanya kurator yang boleh mengisinya.
- [x] Kepatuhan nilai netral: fakta terverifikasi, rumusan laporan serahan, dan hal yang belum diketahui dipisahkan secara eksplisit di artikel.
- [x] Klasifikasi akses aman: artikel `public`; EV laporan serahan `submitted`.
- [ ] Siap diterjemahkan Raya: belum dinilai — entri masih `draft`, dan Raya hanya boleh memakai entri `verified`/`review`.
- [ ] Tumpang tindih dengan draf OR WAREES 2026-12-07: **sudah dinyatakan terbuka** di artikel — materi Bencoolen/The Red House/WAREES muncul di kedua draf; penggabungan atau saling-rujuknya keputusan kurator.

## 7. Hal yang belum terverifikasi

1. **Perbedaan kupon CWLS:** laporan serahan menulis rentang indikatif 5,0%–6,5% p.a.; seri ritel terbaru yang ditemukan (SWR007, penawaran Sep–Okt 2026) berimbalan 6,70% floating with floor. Keduanya dicatat di artikel; kurator memutuskan pencatatan final rentang historis per seri.
2. Tata kelola Indonesia versi laporan: hak nazhir maksimal 10% hanya dari imbal hasil bersih, pemisahan pencatatan PSAK ziswaf, kewajiban registrasi nazhir dan rekening LKS-PWU, serta larangan memotong pokok untuk operasional — belum diperiksa ke teks UU 41/2004, peraturan BWI, atau PSAK dalam paket ini.
3. *Hudud al-masjid*: status/redaksi hadis larangan jual beli di masjid (diklaim riwayat At-Tirmidzi, An-Nasa'i, Abu Dawud) dan rumusan pengecualian area penunjang belum diperiksa.
4. Skema MMq pembebasan lahan dan Fatwa DSN-MUI 73/2008: teks fatwa tidak dibuka; rekomendasi penguncian harga nominal adalah rekomendasi laporan, bukan ketentuan yang terverifikasi.
5. Klaim alokasi sosial laporan: RS Mata Achmad Wardi dari imbalan SW001, Green Klinik BSI Maslahat, beasiswa/Quran Learning Center Baitulmaal Muamalat, subsidi guru MPW PP Muhammadiyah, program pangan/benih padi BWI, dan klaim alokasi minimal 90% ke mauquf 'alaih — belum dibuka dari sumber primernya. Pengecualian parsial: situs resmi Dompet Dhuafa (hasil penelusuran, belum dibuka penuh) menyebut imbal hasil SWR007 untuk Pesantren Tahfiz Green Lido dan panel surya masjid pesantren.
6. Wakaf Salman ITB: luas 901 m², hasil panen, dan status RS Salman Hospital tidak diperiksa.
7. Angka-angka yang memang dinyatakan `unknown` di laporan serahan sendiri (omzet BUMM Jogokariyan, dividen bersih Bencoolen berjalan, penyewa aktif The Red House, volume transaksi e-wakaf harian LKS-PWU, jadwal seri CWLS berikutnya) tidak diisi dan tidak dikarang.
8. Mata uang angka 3I The Red House ($8,95 juta dan $5 juta) tidak ditulis eksplisit di halaman WAREES; dibaca sebagai dolar Singapura dari konteks — kurator dapat menegaskan.

## 8. Pertanyaan untuk kurator (Ibrahim Aji)

1. ID final apa untuk entri sintesis ini, dan apakah satu entri sintesis model dapat diterima di domain 04, atau harus dipecah (CWLS tersendiri, Jogokariyan tersendiri, Singapura merujuk entri WAREES)?
2. Bagaimana hubungan entri ini dengan draf OR WAREES 2026-12-07 — digabung, saling merujuk, atau bagian Singapura di entri ini dipangkas menjadi ringkasan rujukan?
3. `case_category` diisi `praktik_indonesia` karena fokus materi baru ada di Indonesia, padahal entri memuat benchmark internasional — apakah kategori campuran perlu nilai/ketentuan baru dari kurator?
4. Apakah predikat relasi baru (mis. `issues_instrument`, `manages_wakaf`, `owns_subsidiary`) akan ditambahkan ke controlled vocabulary tpl-09 agar relasi CWLS dan MUIS–WAREES dapat dibuat sebagai RL?
5. Apakah entri RG untuk UU 41/2004 dan Fatwa DSN-MUI 73/2008 dibuat berikutnya agar rumusan tata kelola dan MMq di entri ini bisa dirujuk, bukan diulang?

## 9. Pilihan template (dinyatakan eksplisit)

Template yang dipakai: **tpl-04-wakaf-produktif-kasus.md**, salinan yang dibundel
di skill Buat Wiki (sama isinya dengan `_templates/` di repo). Entri ini adalah
sintesis multi-model, bukan satu studi kasus tunggal, jadi bidang khas satu kasus
di template (`kemenag_masjid_ref_id`, province/city) dikosongkan dan pilihan
sintesisnya dinyatakan di sini serta di catatan penyusun artikel. Nilai
`productive_asset_model` dibatasi pada nilai contoh template yang relevan
(`sukuk_istibdal`, `guest_house_halal`); model lain (mixed-use, agrowisata)
dijelaskan di badan artikel tanpa mengarang nilai enumerasi baru. Tidak ada
template baru yang dikarang.
