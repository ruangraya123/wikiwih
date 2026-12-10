# Laporan Serah Terima — Keterlacakan Rantai Pasok Halal: Empat Simpul

**Tanggal:** 2026-12-07
**Sumber tugas:** `workspace/user/files/laporan-kb-wih-domain-2.md` — Laporan Riset Knowledge Base WIH: Domain Proses Halal dan Keterlacakan
**Repo tujuan:** `ruangraya123/wikiwih`, branch `main`
**Lokasi file draf:** `02-proses-halal-dan-keterlacakan/panduan-keterlacakan/keterlacakan-rantai-pasok-halal-empat-simpul.md`
**Status:** `publication_status: draft`, `verification_status: unverified`, `verified_by: ""`
**Kurator:** Ibrahim Aji (satu-satunya yang menetapkan `verified` / `published` dan merge ke `main`)

## 1. Keputusan cakupan

Laporan sumber bukan satu entri entitas, melainkan sintesis Domain 2: empat simpul keterlacakan, BTP kritis, tata kelola status, MRA/RA/RSHLN, implementasi nyata, dan pilar Green/Halal/Youth, plus tabel ekstraksi 9 entitas.

Satu topik = satu entri. Karena itu yang dibuat adalah **satu artikel panduan proses** — "Keterlacakan Rantai Pasok Halal: Empat Simpul" — bukan 9 entri sekaligus. Entitas-entitas di tabel ekstraksi (§4 laporan sumber) **tidak** dibuat sebagai entri terpisah dalam draf ini; mereka dicatat sebagai entri berikutnya di §6 di bawah, dengan celah datanya masing-masing.

Tidak ada duplikasi di repo: pencarian `keterlacakan` di `ruangraya123/wikiwih` mengembalikan 0 hasil, dan folder tujuan `02-proses-halal-dan-keterlacakan/panduan-keterlacakan/` hanya berisi `.gitkeep` pada head `main` `77ad398d7f4fa6a767b89f69f39be267fb6e1a15` (2026-12-07). File tujuan belum ada di repo.

## 2. Pilihan template

Tidak ada template khusus artikel panduan proses di `_templates/` repo. Dipakai tpl-02-proses-halal-ingredient.md sebagai template terdekat, dinyatakan eksplisit di frontmatter artikel. Tidak dibuat template baru.

Konsekuensi yang sama seperti entri proses sertifikasi halal reguler sebelumnya, dan harus diputuskan kurator:

- Artikel panduan **bukan entri entitas**, jadi **tidak diberi ID permanen** — frontmatter memakai `id: ""`.
- `entity_type: "process_guide"` adalah penanda artikel panduan, **bukan** nilai controlled vocabulary tpl-02 (yang hanya mengenal `ingredient`).
- `evidence_quality: primary_official` di frontmatter **tidak mewakili campuran bukti** artikel ini (A, B, dan C). Campuran itu dilaporkan di sini, bukan disembunyikan di balik satu nilai.
- `traceability_checkpoints` di frontmatter memakai empat nilai simpul dari laporan sumber; nilai-nilai itu bukan dari tpl-02 dan perlu diputuskan kurator apakah dipertahankan sebagai controlled vocabulary baru atau dipindah ke isi artikel saja.

## 3. Sumber yang dibuka penuh (2026-12-07)

| ID yang diusulkan | Sumber | Tingkat |
|---|---|---|
| EV-ID-000001 | UU No. 33 Tahun 2014, teks resmi peraturan.go.id | A |
| EV-ID-000002 | PP No. 42 Tahun 2024, JDIH BPK | A |
| EV-ID-000003 | PP No. 40 Tahun 2026, ringkasan BSPJI Pontianak (Kemenperin), diperbarui 20 Okt 2026 | C |
| EV-ID-000008 | BPJPH, "BPJPH Teken Kerja Sama dengan Lembaga Halal Maroko, China, Korea, Italia, dan Prancis", 20 Mei 2026 | A |
| EV-ID-000009 | BPJPH, "BPJPH Terbitkan Recognition Agreement untuk 31 Lembaga Halal Dunia pada H20 Summit 2025", 15–17 Nov 2025 | A |
| EV-ID-000010 | BPJPH, "Kepala BPJPH: Standar Halal Indonesia Perkuat Rantai Pasok Produk Halal Global", 1 Des 2026 | A |
| EV-ID-000011 | Kementerian Investasi/BKPM, OSS RBA, "Aktivitas Cold Storage (KBLI 52102)" | A |
| EV-ID-000012 | Mutmainah dkk., "Rekonstruksi Ekosistem Halal Cold Chain pada Rantai Pasok Salmon Impor di Indonesia", ANTHOR, DOI 10.31004/anthor.v5i6.1762 | C |
| EV-ID-000013 | Yelly dkk., "Traceability Rantai Pasok Halal pada Industri Makanan di Indonesia", EKONAM Vol. 08 No. 1 2024, hlm. 25–30 | C |
| EV-ID-000014 | Sumarlin dkk., "Identifikasi Titik Kritis Kehalalan Produk Turunan Hewani", Jurnal AKMEN Vol. 21 No. 1 Agt 2024 | C |
| EV-ID-000015 | LPPOM MUI, "Wajib Halal Oktober 2026: 7 Kelompok Produk Ini Wajib Bersertifikat", diterbitkan 31 Agt 2026, diperbarui 15 Okt 2026 | B |

EV-ID-000001 s.d. EV-ID-000003 dan EV-ID-000004 s.d. EV-ID-000007 sudah diusulkan di entri proses sertifikasi halal reguler sebelumnya. Nomor EV-ID-000008 s.d. EV-ID-000015 di draf ini melanjutkan penomoran itu agar tidak bertabrakan. Penomoran ini **diusulkan, belum dikonfirmasi** — kurator harus menetapkan nomor EV/RG definitif di repo.

Tiga sumber internal di daftar sumber laporan riset (Laporan Riset Jawaban Domain 2, Laporan Riset Lanjutan Pendalaman Domain 2, Daftar Pertanyaan Riset KB WIH) **tidak dipakai sebagai EV**: tidak ada URL dan dokumennya tidak dibuka.

Tidak ada sumber Tingkat E yang dipakai sebagai dasar verifikasi.

## 4. Konflik sumber yang TIDAK diselesaikan diam-diam

1. **Tenggat Wajib Halal Oktober 2026 vs PP 40/2026.** Laporan sumber dan artikel LPPOM MUI membingkai 18 Oktober 2026 sebagai tonggak kewajiban 7 kelompok produk. PP 40/2026 yang diundangkan 14 Oktober 2026 memperpanjang penahapan sejumlah kelompok itu hingga 17 Oktober 2028 (UMK makanan/minuman, kosmetik, produk kimiawi, produk rekayasa genetik). Artikel ini memakai tenggat PP 40/2026 dan hanya memakai artikel LPPOM untuk daftar titik kritis BTP, bukan tanggalnya. Kurator perlu menetapkan penahapan yang berlaku per kelompok produk.
2. **RSHLN / LPPH vs PP 40/2026.** Laporan sumber mencatat RSHLN via SIHALAL dengan LPPH. Ringkasan PP 40/2026 yang dipakai di entri sebelumnya menyatakan ketentuan pemastian kesesuaian produk halal luar negeri dalam Peraturan BPJPH No. 4 Tahun 2026 dicabut dan dinyatakan tidak berlaku. Artikel ini tidak menegaskan status RSHLN/LPPH saat ini. Kurator perlu memeriksa teks PP 40/2026 dan peraturan BPJPH yang berlaku.
3. **Daftar lengkap 31 LHLN penerima RA.** Laporan sumber mencatatnya sebagai celah data; artikel BPJPH yang dibuka tidak memuat daftar namanya. Jangan menulis daftar itu sebelum kurator membukanya dari sumber BPJPH.

## 5. Hal yang belum terverifikasi / tidak ditegaskan di artikel

- Rincian kriteria SJPH simpul maklon (rujukan HAS 23000, PB UMKU, Izin Edar) — dari laporan sumber saja, belum dicek ke dokumen SJPH/BPJPH.
- Kode E dan contoh senyawa BTP (E471, E470–E495, E422) serta rincian enzim (renin/rennet, pepsin, tripsin, amilase) — dari laporan sumber saja, perlu cek sumber kimia/regulasi primer.
- Daftar dokumen penelusuran kimia (nama kimia, Kode E, Nomor CAS, MSDS, flowchart) — dari laporan sumber saja.
- Klaim PT Sreeya Sewu Indonesia (Halal Blockchain dengan HARA) dan audit RPH oleh BPJPH bersama Kemenko Perekonomian dan Kementerian Agama — tidak dimasukkan sebagai fakta karena tidak ada sumber primer dengan URL yang dibuka.
- Contoh program pilar Youth (akademik farmasi UNIDA Gontor, Majelis Subuh GenZi / MSG-Z) — belum diverifikasi dari sumber primer.
- Teks resmi penuh PP 40/2026 dari JDIH — masih memakai ringkasan BSPJI Pontianak (Tingkat C).
- Kuota fasilitas sertifikasi gratis UMK, nilai ambang otomatisasi kriteria kurasi, kapasitas nasional cold storage terakreditasi halal, persentase RPH halal, masa berlaku akreditasi tiap LHLN, dan besaran efisiensi biaya blockchain — semuanya tercatat `unknown` di tabel ekstraksi laporan sumber dan tetap `unknown` di sini.

## 6. Entri berikutnya yang diusulkan (belum dibuat)

Dari tabel ekstraksi §4 laporan sumber, dengan celah data yang sama seperti di laporan itu:

- **RG** — UU 33/2014, PP 42/2024, PP 40/2026 (sudah diusulkan sebagai RG-ID-000001 s.d. RG-ID-000003 di entri sebelumnya; PP 40/2026 dengan `effective_date: "2026-10-14"`).
- **IN** — BTP kritis: perisa, pengemulsi E471, gelatin, enzim. Masing-masing butuh EV kimia/regulasi primer sebelum dibuat.
- **FC** — Cold Storage (KBLI 52102) sebagai fasilitas; RPH/RPU sebagai fasilitas hulu. Butuh EV spesifik per fasilitas, bukan generalisasi dari KBLI.
- **OR** — BPJPH sebagai otoritas; LHLN sebagai organisasi; Yongma Logis dan PT Sreeya Sewu Indonesia sebagai pelaku usaha (keduanya butuh EV sendiri; Yongma sudah punya EV-ID-000010 untuk sertifikasinya, Sreeya belum punya EV).
- **CE** — tidak ada nomor sertifikat yang ditulis, ditebak, atau digeneralisasi di draf ini. Sertifikat Yongma (via GL Halal Certification Center) butuh nomor dan pemilik hukum yang dicek kurator sebelum jadi entri CE.
- **RL / EV** — relasi MRA/RA (BPJPH–IMANOR, BPJPH–31 LHLN) hanya boleh dibuat sebagai RL bila ada EV yang mendukungnya (EV-ID-000008 dan EV-ID-000009 sudah diusulkan di atas).

## 7. Checklist QC

- [x] YAML frontmatter ter-parse (divalidasi setelah penulisan — lihat catatan di bawah).
- [x] Status tetap `draft` / `unverified`, `verified_by: ""`.
- [x] Tidak ada penentuan halal/tidaknya produk apa pun.
- [x] Tidak ada nomor sertifikat yang ditulis atau ditebak.
- [x] Tidak ada relasi yang diasumsikan tanpa EV.
- [x] Tidak ada sumber Tingkat E sebagai dasar verifikasi.
- [x] Konflik sumber dicatat sebagai konflik, bukan dipilih diam-diam.
- [x] File tujuan belum ada di repo (cek duplikasi 2026-12-07).
- [ ] Kurator memutuskan: nomor EV/RG definitif, nilai `entity_type` dan `evidence_quality` untuk artikel panduan, konflik tenggat dan RSHLN, dan apakah draf ini lengkap untuk `review`.
