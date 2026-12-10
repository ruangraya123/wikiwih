# Laporan Serah Terima — Draf WIH Domain 1: Halal dan Regulasi

**Status: semua entri `draft`, `verification_status: unverified`, `verified_by: ""`. Bukan `verified`, bukan `published`, bukan live. Kurator: Ibrahim Aji. Tidak ada merge/publish oleh agen. Tidak ada yang di-push ke repo.**

Tanggal: 2026-12-07
Repo: `ruangraya123/wikiwih`, branch `main`, commit yang dicek `77ad398d7f4fa6a767b89f69f39be267fb6e1a15`
Sumber: Laporan Riset Knowledge Base WIH Domain 1 (sintesis — BUKAN satu entri; satu topik = satu entri)
Skill: Buat Wiki, versi diperbaiki 2026-12-07

## Entri yang dibuat (5 file, di `~/workspace/your_files/buat-wiki/domain-1/`)

| File | Entri | Lokasi yang diusulkan di repo | Template |
|---|---|---|---|
| `RG-ID-000001-uu-33-2014.md` | UU No. 33 Tahun 2014 tentang Jaminan Produk Halal (jo. UU No. 6 Tahun 2023) | `01-halal-dan-regulasi/regulasi/` | tpl-01 |
| `RG-ID-000002-pp-42-2024.md` | PP No. 42 Tahun 2024 tentang Penyelenggaraan Bidang Jaminan Produk Halal | `01-halal-dan-regulasi/regulasi/` | tpl-01 |
| `RG-ID-000003-pp-40-2026.md` | PP No. 40 Tahun 2026 tentang Perubahan atas PP 42/2024 | `01-halal-dan-regulasi/regulasi/` | tpl-01 |
| `RG-ID-000004-permenperin-40-2025.md` | Permenperin No. 40 Tahun 2025 tentang Peta Jalan Pengembangan Industri Halal 2025–2029 | `01-halal-dan-regulasi/regulasi/` | tpl-01 |
| `green-halal-youth.md` | Halalan Thayyiban dalam Pilar Green, Halal, and Youth (artikel konsep) | `01-halal-dan-regulasi/konsep/` | tpl-01 (SOP: tpl-01 dipakai juga untuk artikel konsep Halal–Green–Youth) |

**Tidak ada entri CE yang dibuat.** Tidak ada entri IN/CO/BR/PR/FC/OR yang dibuat.

## Cek repo (dilakukan ulang 2026-12-07 via GitHub terhubung, akun `ruangraya123`)

- `01-halal-dan-regulasi/konsep/` — hanya `.gitkeep`, kosong.
- `01-halal-dan-regulasi/regulasi/` — hanya `.gitkeep`, kosong.
- `05-relasi-dan-bukti/evidences/` — hanya `.gitkeep`, kosong.
- `_templates/tpl-01-halal-regulasi.md` dibaca langsung — terkonfirmasi
  BUKAN template kosong: sudah berisi contoh terisi PP 40/2026
  (`RG-ID-000003`, `effective_date: "2026-01-01"`, merujuk
  `EV-ID-000010`). Entri RG-ID-000003 di sini memakai nilai benar
  `"2026-10-14"` dari teks primer dan mencatat dukungan ID dari contoh
  tpl-01 — kurator wajib mengonfirmasi alokasi ID ini.
- README repo sudah kedaluwarsa (menulis 4 template, padahal
  `_templates/` berisi 10) — angka README tidak dipakai.

## 1. Daftar EV lengkap

Semua `accessed_at: 2026-12-07`. Tidak ada EV Tingkat E. Tidak ada EV yang dipakai untuk mengubah status verifikasi apa pun.

### EV lama yang dipakai ulang (dari draf pertama — ID sama untuk sumber yang sama)

| ID | Judul / penerbit | source_url (persis) | document_date | Tingkat | Alasan tingkat |
|---|---|---|---|---|---|
| EV-ID-000001 | Kepkaban BPJPH 243/2025, Standar Pelayanan pada BPJPH | https://cmsbl.halal.go.id/uploads/Standar_Pelayanan_pada_Badan_Penyelenggara_Jaminan_Produk_Halal_74507134ae.pdf | unknown | A — `primary_official` | Keputusan resmi Kepala BPJPH |
| EV-ID-000002 | Kepkaban BPJPH 146/2025, Juknis Sertifikasi Halal bagi UMK atas Pernyataan Halal UMK | https://cmsbl.halal.go.id/uploads/146_2025_Kep_Ka_BPJPH_Petunjuk_Teknis_Layanan_Permohonan_Sertifikasi_Halal_atas_Produk_yang_Tidak_Wajib_546bcae1d3.pdf | unknown | A | Keputusan resmi Kepala BPJPH |
| EV-ID-000003 | Kepkaban BPJPH 1/2026, Juknis Fasilitasi Sertifikasi Halal Gratis bagi UMK 2026 (SEHATI 2026) | https://cmsbl.halal.go.id/uploads/1_Tahun_2026_Kepkaban_Juknis_Sehati_2026_601d2c803f.pdf | 2026-01-02 | A | Keputusan resmi Kepala BPJPH |
| EV-ID-000004 | UU No. 33 Tahun 2014 — peraturan.go.id | https://www.peraturan.go.id/files/uu33-2014bt.pdf | 2014-10-17 (LN 2014 No. 295, TLN 5604) | A | PDF resmi peraturan.go.id. **Teks asli 2014, bukan konsolidasi pasca-UU 6/2023** |
| EV-ID-000005 | PP No. 42 Tahun 2024 — metadata JDIH BPK + teks cerminan peraturan.info | Metadata: https://peraturan.bpk.go.id/Details/304896/pp-no-42-tahun-2024 — Teks: https://peraturan.info/pp/2024/42/isi | 2024-10-17 (LN 2024 No. 229, TLN 6998) | D untuk kutipan pasal; A hanya untuk metadata | Teks pasal dari cerminan non-pemerintah, OCR rusak. **Kutipan pasal TIDAK boleh dipakai sebagai primer sebelum diverifikasi terhadap PDF resmi.** PDF resmi JDIH BPK ada ("PP Nomor 42 Tahun 2024.pdf") tetapi teksnya tidak terbaca lewat pengambilan teks pada 2026-12-07 |
| EV-ID-000006 | Penyesuaian Penahapan Wajib Halal 2028 — BSPJI Pontianak, Kemenperin | https://bspjipontianak.kemenperin.go.id/penyesuaian-penahapan-wajib-halal-2028 | 2026-10-17, diperbarui 2026-10-20 | A | Artikel resmi instansi pemerintah. BUKAN teks PP 40/2026 |
| EV-ID-000007 | Penyesuaian Penahapan Kewajiban Sertifikasi Halal Diatur dalam PP 40 Tahun 2026 — BPJPH | https://bpjph.halal.go.id/read/penyesuaian-penahapan-kewajiban-sertifikasi-halal-diatur-dalam-pp-40-tahun-2026-begini-rinciannya | unknown | A | Artikel resmi BPJPH. BUKAN teks PP 40/2026 |
| EV-ID-000008 | Pemerintah Sesuaikan Masa Penahapan Kewajiban Bersertifikat Halal — Kemenko Perekonomian, Siaran Pers No. HM.02.04/361/SET.M.EKON.3/10/2026 | https://www.ekon.go.id/publikasi/detail/7161/pemerintah-sesuaikan-masa-penahapan-kewajiban-bersertifikat-halal-dengan-memperhatikan-kesiapan-ekosistem-dan-pemangku-kepentingan | 2026-10-16 | A | Siaran pers resmi Kemenko. BUKAN teks PP 40/2026 |
| EV-ID-000009 | Raker dengan DPR: Kepala BPJPH Pastikan Implementasi Wajib Halal Oktober 2026 — BPJPH | https://bpjph.halal.go.id/read/raker-dengan-dpr-kepala-bpjph-pastikan-implementasi-wajib-halal-oktober-2026-sesuai-tahapan | 2026-06-10 (tanggal raker dalam teks) | A | Berita resmi BPJPH. Pernyataan ini mendahului PP 40/2026 |
| EV-ID-000010 | Serahkan Sertifikat Akreditasi bagi 27 LPH — BPJPH | https://bpjph.halal.go.id/read/serahkan-sertifikat-akreditasi-bagi-27-lph-bpjph-untuk-percepat-sertifikasi-halal-dengan-skema-reguler | 2023-05-07 | A | Berita resmi BPJPH |
| EV-ID-000011 | PP No. 40 Tahun 2026 — salinan resmi JDIH BPJPH (PDF 7 halaman) | Halaman JDIH: https://jdih.halal.go.id/jdih/dokumen/ccbd84f4-14f5-47a6-8b91-7d6ae1333c75 — PDF: https://jdih.halal.go.id/api/jdih/pdf?path=jdih%2Fdokumen%2F1792485975522_pp_40_tahun_2026_tentang_perubahan_atas_pp_42_tahun_2024_tentang_penyelenggaraan_bidang_jaminan_produk_halal.pdf | 2026-10-14 (LN RI 2026 No. 156) | A | Salinan resmi JDIH BPJPH, dibaca penuh 7 halaman. **Nomor Tambahan LN 7202 tidak tertera pada salinan; asal-usulnya penjelasan resmi saja** |

### EV baru (Domain 1)

| ID | Judul / penerbit | source_url (persis) | document_date | Tingkat | Alasan tingkat |
|---|---|---|---|---|---|
| EV-ID-000012 | Permenperin No. 40 Tahun 2025 tentang Peta Jalan Pengembangan Industri Halal 2025–2029 — metadata peraturan.go.id + teks regulasi.id | Metadata: https://peraturan.go.id/id/permenperin-no-40-tahun-2025 — Teks: https://regulasi.id/p/permenperin-no-40-tahun-2025 | Ditetapkan 2025-11-18, diundangkan 2025-11-28 (BN 2025 No. 990), berlaku sejak diundangkan | D untuk teks peraturan; A hanya untuk metadata | Metadata dari peraturan.go.id resmi; batang tubuh + Lampiran dibaca penuh lewat `regulasi.id`, yang menyajikan kembali data JDIH pemerintah — republikasi, bukan PDF resmi. **PDF resmi belum dibuka; kutipan wajib diverifikasi kurator terhadap PDF resmi.** Bagian Program dan Kegiatan Lampiran tidak terbaca dalam salinan yang dibuka (salinan berhenti di tengah tabel sasaran) |
| EV-ID-000013 | Kemenperin: enam program utama Pusat Industri Halal — BBSPJI Tekstil, Kemenperin | https://bbt.kemenperin.go.id/en/tegaskan-komitmen-kemenperin-perkokoh-peran-indonesia-dalam-rantai-nilai-halal-global/ | unknown — tanggal artikel tidak tercantum dalam teks yang dibuka (konferensi pers Halal Indo 2025, 22 September) | A — `primary_official` | Situs resmi Kemenperin. Dipakai hanya untuk daftar enam program; bukan sumber bunyi Lampiran Permenperin |
| EV-ID-000014 | Penegasan BPJPH Di Sidang WTO: Dari Produk Nonhalal Dapat Diimpor hingga Skema Registrasi Halal Luar Negeri — BPJPH | https://bpjph.halal.go.id/read/penegasan-bpjph-di-sidang-wto-dari-produk-nonhalal-dapat-diimpor-hingga-skema-registrasi-halal-luar-negeri | 2025-06-25 (tanggal sidang TBT WTO; tanggal artikel tidak tercantum) | A | Berita resmi BPJPH. **Memverifikasi klaim laporan: produk nonhalal impor diizinkan bila mencantumkan "tidak halal"; produk halal luar negeri wajib registrasi via Sihalal; MRA 87 lembaga di 32 negara per Juni 2025.** Catatan waktu: pernyataan tenggat impor 18 Oktober 2026 dalam artikel ini mendahului PP 40/2026 |
| EV-ID-000015 | Beranda — Halal Center Universitas Indonesia (UIHC) | https://halalcenter.ui.ac.id/home/ | unknown — tanggal tidak tercantum | B — `primary_entity` | Situs resmi UIHC. Visi *Center of Halal Excellence for the World*, peran riset/edukasi/standarisasi. **Tidak memverifikasi UIHTC, LP3H, atau UI Halal Expo** |
| EV-ID-000016 | Pemerintah Tegaskan Kesiapan Ekosistem Jelang Implementasi Wajib Halal 2026 — Kemenko Perekonomian, Siaran Pers No. HM.02.04/340/SET.M.EKON.3/10/2026 | https://ekon.go.id/unduh/publikasi/7138/pemerintah-tegaskan-kesiapan-ekosistem-jelang-implementasi-wajib-halal-2026 | 2026-10-08 | A | Siaran pers resmi Kemenko. MRA 39 negara; ~4,4 juta sertifikat, 3,47 juta pelaku usaha, 14,68 juta produk; 587 verifikator, 2.036 auditor, 108.211 P3H, 5.561 Juleha, 5.745 RPH/RPU. **Pernyataan Wajib Halal 18 Oktober 2026 dalam siaran ini mendahului PP 40/2026 (14 Oktober 2026)** |
| EV-ID-000017 | Perubahan UU 33/2014 oleh UU No. 6 Tahun 2023 (Pasal 48) — sumber sekunder | Jurnal UMM: https://ejournal.umm.ac.id/index.php/jms/article/view/41596 — Skripsi UIN Raden Intan: https://repository.radenintan.ac.id/id/document/193858 | unknown | C — `institutional` | Jurnal akademik dan skripsi. Menyatakan Pasal 48 UU 6/2023 mengubah Pasal 42 (masa berlaku sertifikat), menambahkan Pasal 4A (self declare UMK), dan membuka jalan bagi Komite Fatwa. **BUKAN teks primer — teks primer UU No. 6 Tahun 2023 belum dibuka.** Permohonan MK (mkri.id) menguatkan bahwa Pasal 48 angka 19–20 mengubah Pasal 33 ayat (5) dan menambah Pasal 33A — tetapi itu pun bukan teks UU itu sendiri |

**Klaim yang didukung tiap EV baru (ringkas):**
- EV-ID-000012: Permenperin 40/2025 — Pasal 1–10, visi/misi/tujuan/sasaran Lampiran (perusahaan 3.081.461 → 3.964.626 unit; output Rp4.667,81 T → Rp5.959,49 T; nilai tambah Rp2.055,65 T → Rp3.186,11 T; PDB 8,61% → 9,01%; pertumbuhan 6,18% → 9,07%), permasalahan hulu (gelatin, enzim, dst.), 80 LPH / 278 LP3H akhir 2024.
- EV-ID-000013: enam program utama Pusat Industri Halal Kemenperin.
- EV-ID-000014: sidang TBT WTO 25 Juni 2025, produk nonhalal, registrasi Sihalal, MRA 87/32 per Juni 2025, notifikasi G/TBT/N/IDN/175/Add.1 dan 174/Add.1.
- EV-ID-000015: visi dan peran UIHC.
- EV-ID-000016: MRA 39 negara dan angka ekosistem per 8 Oktober 2026.
- EV-ID-000017: perubahan UU 33/2014 oleh UU 6/2023 — sekunder, belum terverifikasi primer.

### Sumber laporan yang TIDAK dijadikan EV

- Laporan sumber no. 5 (laporan riset itu sendiri) — sintesis, bukan sumber primer.
- Laporan sumber no. 9 (`daftar_pertanyaan_riset_kb_wih.md`) — daftar pertanyaan internal, bukan sumber.
- Laporan sumber no. 8 (HalalBeres, media) — sekunder; tidak dipakai sebagai dasar verifikasi dan tidak dibuka sebagai EV. Klaim PP 40/2026 yang relevan sudah tercakup EV-ID-000011 (primer).

## 2. Daftar entri pendukung / RL yang diusulkan (belum dibuat — untuk kurator)

**Tidak ada entri RL yang dibuat.** Relasi di bawah ini hanya diusulkan sebagai kandidat, karena EV mendukungnya secara eksplisit:

- RL (diusulkan): RG-ID-000003 — `mengubah` → RG-ID-000002 (Pasal 160–161). Bukti: EV-ID-000011.
- RL (diusulkan): RG-ID-000002 — `melaksanakan` → RG-ID-000001. Bukti: EV-ID-000005 (metadata).
- RL (diusulkan): RG-ID-000004 — `merujuk` → RG-ID-000001 dan RG-ID-000002 (Permenperin Mengingat menyebut UU 33/2014 dan PP 42/2024). Bukti: EV-ID-000012.
- RL (diusulkan): artikel konsep `green-halal-youth` — `berdasar_pada` → RG-ID-000001, RG-ID-000002, RG-ID-000003, RG-ID-000004. Bukti: EV-ID-000004, EV-ID-000011, EV-ID-000012.
- RL (diusulkan): RG-ID-000001 — `diubah_oleh` → UU No. 6 Tahun 2023. **Entri RG untuk UU 6/2023 belum dibuat** (teks primer belum dibuka) — usulkan sebagai entri berikutnya bila teks primer diperoleh. Bukti saat ini hanya EV-ID-000017 (Tingkat C).
- RL (diusulkan): artikel konsep — `konteks_internasional` → EV-ID-000014, EV-ID-000016 (MRA/WTO; bukan entitas, hanya bukti).

**Entri EV yang diusulkan:** EV-ID-000001 s.d. EV-ID-000017, masing-masing sebagai file di `05-relasi-dan-bukti/evidences/` mengikuti tpl-10-bukti.md. Belum ada di repo.

## 3. Checklist serah terima dari panduan (SOP Bagian 4)

Diisi apa adanya — kelima draf ini **belum siap naik ke `review`**, apalagi `published`.

- [~] **ID Unik & Penamaan:** SEBAGIAN TERPENUHI. RG-ID-000001 s.d. RG-ID-000004 tidak bentrok dengan apa pun di repo (folder tujuan kosong, hanya `.gitkeep`). Tetapi: (a) RG-ID-000003 didukung contoh tpl-01, namun kurator wajib mengonfirmasi alokasinya; (b) artikel konsep tidak punya kode ID (`id: "TBD"`, `entity_type: "concept"` bukan controlled vocabulary) — nama file `green-halal-youth.md` mengikuti contoh SOP, nama final harus diputuskan kurator.
- [~] **Bukti Tersedia:** SEBAGIAN TERPENUHI. 17 EV dengan `source_url` dan `accessed_at` 2026-12-07. Tetapi: (a) teks pasal PP 42/2024 masih cerminan (EV-ID-000005, Tingkat D); (b) teks Permenperin 40/2025 masih republikasi JDIH (EV-ID-000012, Tingkat D); (c) teks primer UU 6/2023 belum dibuka (EV-ID-000017 hanya Tingkat C); (d) `document_date` EV-ID-000001, EV-ID-000002, EV-ID-000007, EV-ID-000013, EV-ID-000015 adalah `unknown`; (e) nomor Tambahan LN 7202 untuk PP 40/2026 masih dari penjelasan resmi, bukan dari salinan.
- [ ] **Verifikasi Manusia Selesai:** BELUM TERPENUHI. `verified_by` kosong, `verification_status: unverified` di semua entri. Kurator manusia (Ibrahim Aji) wajib memeriksa: klaim regulasi (RG), perubahan Pasal 42/Pasal 4A oleh UU 6/2023, kutipan pasal PP 42/2024 dan Permenperin 40/2025, konflik jangka waktu dan masa berlaku, serta angka MRA.
- [x] **Kepatuhan Nilai Netral:** TERPENUHI, dengan penyimpangan yang dinyatakan: bahasa artikel netral, tidak ada promosi, tidak ada penilaian jalur mana "lebih baik", dan tidak ada kesimpulan halal untuk produk apa pun. Penyimpangan: `entity_type: "concept"` dan `id: "TBD"` pada artikel konsep — dinyatakan eksplisit di frontmatter dan laporan ini, untuk diputuskan kurator. Sikap WIH dan rekomendasi laporan diberi label jelas sebagai posisi/rekomendasi laporan, bukan fakta.
- [x] **Klasifikasi Akses Aman:** TERPENUHI. Semua `access_level: public`, tidak ada formula bisnis, data sensitif pelaku usaha, atau data `confidential`.
- [ ] **Siap Diterjemahkan Raya:** BELUM TERPENUHI. Status masih `draft`, bukan `verified`/`review`. Seri Raya hanya boleh memakai entri `verified`/`review`, tidak pernah `draft`.

## 4. Laporan ringkas

**Template yang dipakai dan mengapa:** `tpl-01-halal-regulasi.md` untuk keempat entri RG dan untuk artikel konsep (SOP Bagian 3 menyatakan tpl-01 dipakai untuk entitas RG maupun artikel konsep dasar Halal–Green–Youth). Salinan tpl-01 di repo dibaca langsung; isinya contoh terisi PP 40/2026 (lihat di atas) — nilai contohnya tidak disalin mentah-mentah: `effective_date` diperbaiki menjadi `"2026-10-14"`, dan referensi `EV-ID-000010` dari template tidak dipakai sebagai bukti PP 40/2026 (bukti yang dipakai adalah EV-ID-000011 primer). Tidak ada template baru yang dikarang.

**Hal yang belum terverifikasi / unknown:**
- Teks primer UU No. 6 Tahun 2023 (Pasal 48) — belum dibuka. Akibatnya bunyi Pasal 42 hasil perubahan (masa berlaku sertifikat), Pasal 4A (self declare UMK), dan Komite Fatwa Produk Halal berstatus **belum terverifikasi dari teks primer** (hanya EV-ID-000017, Tingkat C).
- Teks pasal PP 42/2024 dari sumber resmi — masih cerminan `peraturan.info` (EV-ID-000005, Tingkat D). PDF resmi JDIH BPK ada tetapi teksnya tidak terbaca lewat pengambilan teks pada 2026-12-07.
- Teks resmi (PDF) Permenperin 40/2025 dari peraturan.go.id — belum dibuka; yang dibaca adalah republikasi JDIH di `regulasi.id` (EV-ID-000012, Tingkat D untuk teks).
- Bagian Arah Kebijakan, Strategi dan Tahapan, serta Program dan Kegiatan dalam Lampiran Permenperin 40/2025 — tidak terbaca dalam salinan yang dibuka. Daftar enam program di entri RG-ID-000004 berasal dari situs resmi Kemenperin (EV-ID-000013), bukan dari Lampiran.
- Angka target ekspor spesifik Permenperin 40/2025 — tidak ditemukan dalam batang tubuh dan Lampiran yang dibaca.
- Rincian Kawasan Industri Halal (KIH) — nama dan lokasi kawasan tidak terbaca dalam salinan Permenperin yang dibuka.
- Peran UIHC sebagai penyelenggara pelatihan penyelia halal (UIHTC) dan pendampingan UMK (LP3H), serta penyelenggaraan UI Halal Expo — disebut Laporan Domain 1, tidak tercantum dalam beranda UIHC yang dibuka (EV-ID-000015).
- Teks konsolidasi UU 33/2014 pasca-UU No. 6 Tahun 2023 — yang dibuka adalah teks asli 2014 (EV-ID-000004).
- Isi Pasal 160 ayat (4) PP 42/2024 yang lama (kini "Dihapus" menurut PP 40/2026) — belum dicek dari teks asli PP 42/2024.
- Total jangka waktu proses reguler — tidak ada angka total yang tertulis di Kepkaban 243/2025; jangan menjumlahkan jangka waktu per tahap.

**Sumber yang tidak bisa dibuka / tidak terbaca penuh:**
- PDF resmi PP 42/2024 di JDIH BPK — halaman file terbuka tetapi teksnya kosong (0 baris) lewat pengambilan teks.
- PDF resmi Permenperin 40/2025 di peraturan.go.id — halaman metadata terbuka (status Berlaku, BN 990), tetapi dokumen PDF-nya tidak dibuka.
- Teks primer UU No. 6 Tahun 2023 — pencarian hanya mengembalikan teks UU 33/2014 asli (JDIH Kemenkeu), skripsi, jurnal, dan permohonan MK; naskah UU 6/2023 sendiri tidak terbuka.
- Peraturan BPJPH Nomor 5 Tahun 2025 — hanya muncul sebagai rujukan; naskah lengkapnya tidak dibuka (warisan draf pertama).

**Konflik antar sumber (tidak direkonsiliasi — diserahkan ke kurator):**
1. **Masa berlaku sertifikat:** UU 33/2014 asli Pasal 42 — 4 tahun [EV-ID-000004]. PP 42/2024 Pasal 88 (teks cerminan) — tetap berlaku sepanjang tidak ada perubahan Bahan/PPH [EV-ID-000005]. Sumber sekunder menyatakan UU 6/2023 Pasal 48 mengubah Pasal 42 menjadi rumusan "tetap berlaku" [EV-ID-000017]. **Draf ini tidak menyatakan satu angka sebagai fakta berjalan;** ketiga sisi dicatat dan kurator wajib mengonfirmasi dari teks UU 6/2023. (Catatan: bila teks primer UU 6/2023 mengonfirmasi perubahan Pasal 42, konflik ini terjawab dan Pasal 88 PP 42/2024 menjadi konsisten — tetapi konfirmasi itu belum ada.)
2. **Jangka waktu proses:** UU 33/2014 asli — LPH ditetapkan max 5 hari kerja, MUI max 30 hari kerja, BPJPH terbit max 7 hari kerja. PP 42/2024 / Kepkaban 243/2025 — BPJPH 2 hari kerja, LPH 15 hari kerja, MUI 3 hari, BPJPH terbit 1 hari kerja. Draf ini memakai rezim kedua sebagai alur utama (di draf proses) dan mencatat rezim pertama secara terpisah.
3. **Total waktu self declare:** Kepkaban 243/2025 menyatakan total 12 hari kerja, tetapi rincian yang tercantum berjumlah 20 hari kerja. Kedua angka dicatat tanpa direkonsiliasi.
4. **Angka MRA:** 87 lembaga di 32 negara per Juni 2025 [EV-ID-000014] vs pengakuan MRA dengan 39 negara per 8 Oktober 2026 [EV-ID-000016]. Satuan berbeda (lembaga vs negara) dan tanggal berbeda — keduanya dicatat sebagai cuplikan pada tanggalnya, bukan sebagai satu angka.
5. **Angka ekosistem:** Lampiran Permenperin 40/2025 (akhir 2024): 80 LPH, 278 LP3H, 1.318 auditor, 79.238 P3H, 4.146 penyelia [EV-ID-000012] vs Kemenko 8 Oktober 2026: 587 verifikator, 2.036 auditor, 108.211 P3H, 5.561 Juleha, 5.745 RPH/RPU [EV-ID-000016]. Cuplikan pada tanggal berbeda — jangan dicampur.
6. **Tenggat produk impor / Wajib Halal Oktober 2026:** pernyataan BPJPH di sidang WTO Juni 2025 dan Kemenko 8 Oktober 2026 menyebut kewajiban mulai 18 Oktober 2026 [EV-ID-000014] [EV-ID-000016] — keduanya mendahului PP 40/2026 (14 Oktober 2026) yang memindahkan kewajiban produk luar negeri dan UMK ke 17/18 Oktober 2028 [EV-ID-000011]. Pernyataan lama tidak dipakai sebagai tenggat berjalan.
7. **README vs isi repo:** README menyatakan inisialisasi pertama "hanya berisi struktur folder + 4 templat" dan templat CE/BR/PR/FC/RL/EV "belum ada" — tetapi `_templates/` saat ini berisi 10 template (commit `77ad398d7f4fa6a767b89f69f39be267fb6e1a15`).

**Pertanyaan untuk kurator Ibrahim Aji:**
1. Konfirmasi alokasi ID RG-ID-000001 s.d. RG-ID-000004, dan tetapkan ID/nama file final artikel konsep (apakah dibuat kode baru, atau artikel konsep tidak memakai `<KODE-ID>-`?).
2. Buka teks primer UU No. 6 Tahun 2023 (Pasal 48) dan konfirmasi: (a) bunyi Pasal 42 hasil perubahan (masa berlaku sertifikat), (b) bunyi Pasal 4A (self declare UMK), (c) keberadaan dan kewenangan Komite Fatwa Produk Halal. Bila terkonfirmasi, konflik masa berlaku (poin 1 di atas) dapat ditutup.
3. Buka PDF resmi PP 42/2024 dan Permenperin 40/2025, lalu konfirmasi kutipan pasal di RG-ID-000002 dan RG-ID-000004, termasuk isi Pasal 160 ayat (4) PP 42/2024 yang lama.
4. Putuskan rezim jangka waktu mana yang berlaku saat ini (UU 2014 asli vs PP 42/2024 + Kepkaban 243/2025) dan konflik total waktu self declare (12 vs 20 hari kerja).
5. Putuskan angka MRA mana yang dipakai sebagai angka berjalan (87 lembaga/32 negara per Juni 2025 vs 39 negara per Oktober 2026), dan apakah angka ekosistem Kemenko Oktober 2026 boleh dipakai sebagai angka berjalan.
6. Putuskan apakah kelima draf ini boleh naik ke `review` setelah poin 1–5 dijawab, atau tetap `draft` sampai ada sumber primer tambahan (teks UU 6/2023, PDF resmi PP 42/2024 dan Permenperin 40/2025, sumber primer UIHC tentang UIHTC/LP3H/Expo).
7. Putuskan apakah entri RG tersendiri untuk UU No. 6 Tahun 2023 perlu dibuat sebagai entri berikutnya, dan konfirmasi alokasi ID EV-ID-000012 s.d. EV-ID-000017.

**Tidak ada klaim bahwa entri-entri ini `verified`, `published`, atau sudah live. Tidak ada merge/publish.**
