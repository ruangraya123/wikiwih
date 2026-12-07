# Wiki Industri Halal (WIH)

Knowledge Base untuk inisiatif **Indonesia Pusat Produsen Halal (IPPH) Global** — *"Halal Lifestyle for a Better World"*.

Repo ini adalah sumber kebenaran (source of truth) untuk WIH. Drive hanya jalur masuk (`submitted`) bila dipakai, bukan sumber utama.

## Batasan mutlak

- WIH **BUKAN** penentu status kehalalan, **BUKAN** lembaga sertifikasi, **BUKAN** LPH/auditor, dan **BUKAN** bagian dari BPJPH.
- WIH adalah asisten kurasi bagi **Tim Kurator Manusia** (*human-in-the-loop*).
- Keputusan akhir atas status `verified`, klaim bernilai hukum (nomor sertifikat resmi `CE` dan kepemilikan legal `CO`), serta resolusi konflik data (`disputed`) **WAJIB** diserahkan kepada kurator manusia.
- Kurator saat ini: **Ibrahim Aji** — hanya dia yang mengisi `verified_by` dan mengubah `verification_status` menjadi `verified` atau `publication_status` menjadi `published`.
- Tidak ada auto-merge untuk repo ini. Semua perubahan masuk lewat branch + pull request, dan hanya Ibrahim yang merge ke `main`.

## Struktur folder

```text
_templates/                         # Master templat (jangan diedit langsung saat mengisi data)
01-halal-dan-regulasi/              # Konsep Green, Halal, Youth & entitas regulasi (RG)
  konsep/
  regulasi/
02-proses-halal-dan-keterlacakan/   # Bahan kritis (IN), sertifikat (CE) & keterlacakan 4 simpul
  bahan-kritis/
  sertifikat/
  panduan-keterlacakan/
03-industri-halal-dan-rantai-nilai/ # Perusahaan (CO), merek (BR), produk (PR), fasilitas (FC) & klaster desa
  perusahaan/
  merek-dan-produk/
  fasilitas/
  klaster-desa/
04-wakaf-produktif-dan-masjid/      # Studi kasus wakaf produktif & simpul masjid (OR, FC)
  studi-kasus-wakaf/
  simpul-masjid/
05-relasi-dan-bukti/                # Relasi berarah (RL) & arsip bukti primer (EV)
  relationships/
  evidences/
```

Penamaan file: `<KODE-ID>-<slug-nama-singkat>.md`, huruf kecil kebab-case.
Contoh: `CO-ID-000001-pt-kopi-agroforestri-jabar.md`, `RG-ID-000003-pp-40-2026.md`.

## 10 kode ID permanen

`CO` (Company), `BR` (Brand), `PR` (Product), `FC` (Facility), `IN` (Ingredient),
`CE` (Certificate), `OR` (Organization/Masjid), `RG` (Regulation),
`RL` (Relationship), `EV` (Evidence).

## Hierarki bukti

- **Tingkat A (Primary Official):** dokumen resmi pemerintah, BPJPH, regulasi, database Kemenag.
- **Tingkat B (Primary Entity):** situs resmi, laporan tahunan, katalog resmi perusahaan.
- **Tingkat C (Institutional):** direktori asosiasi terdaftar, riset universitas, uji lab independen.
- **Tingkat D (Secondary Source):** media massa kredibel / riset pihak ketiga (konteks tambahan).
- **Tingkat E (Informal):** media sosial / forum umum — HANYA petunjuk awal, DILARANG jadi dasar verifikasi.

Status verifikasi entitas (`verification_status`) terpisah dari status sertifikat halal (`certificate_status`):
- Entitas: `verified` | `self_declared` | `secondary_source` | `unverified` | `disputed` | `outdated`
- Sertifikat: `active` | `expired` | `revoked` | `suspended` | `not_found` | `unknown`

## Alur status

`draft` → `review` → `published`

Agen `muse.ai` hanya menyusun draf dan menandai entri lengkap sebagai `review`.
Kurator manusia memeriksa, lalu mengubah menjadi `verified` / `published` bila memenuhi checklist serah terima di panduan.

Catatan regulasi: catat kepatuhan secara spesifik menurut skala usaha dan kategori produk
(misal: penyesuaian masa penahapan UMK makanan dan minuman hingga 17 Oktober 2028
berdasarkan PP No. 40 Tahun 2026), jangan pernah memakai tenggat waktu seragam.
Tanggal pengundangan resmi PP No. 40 Tahun 2026 wajib diverifikasi dari naskah EV
sebelum dipakai sebagai fakta — nilai di templat masih placeholder.

## Sepuluh aturan disiplin AI

1. Dilarang mengarang perusahaan, produk, fasilitas, merek, atau sertifikat tanpa sumber primer nyata.
2. Dilarang menyamakan klaim promosi sepihak perusahaan dengan fakta terverifikasi.
3. Dilarang menyimpulkan produk halal hanya dari nama merek, logo, atau kemasan tanpa nomor sertifikat resmi.
4. Dilarang menggeneralisasi sertifikat satu produk ke produk lain dari perusahaan yang sama.
5. Dilarang mengasumsikan hubungan pasokan atau kepemilikan hanya karena dua entitas disebut dalam dokumen yang sama.
6. Wajib memisahkan secara eksplisit antara fakta terverifikasi, klaim mandiri (`self_declared`), analisis editorial, dan informasi yang belum diketahui.
7. Wajib menyimpan tautan sumber (`source_url`) dan tanggal pemeriksaan pada setiap relasi dan bukti.
8. Wajib menyematkan status `disputed` dan menjelaskan kontradiksinya bila ada dua bukti resmi yang bertentangan.
9. Dilarang menghapus atau menimpa riwayat data historis; selalu catat di bagian Riwayat Perubahan.
10. Wajib membiarkan kolom bernilai kosong atau `unknown` jika bukti tidak ditemukan — dilarang menebak.

## Dokumen acuan

- Panduan struktur & templat: `Panduan Struktur Folder & Templat Artikel Knowledge Base — Wiki Industri Halal (WIH)`
- Laporan arsitektur strategis IPPH Global (14 bab, termasuk Bab 9 Model ERE dan Bab 11 Tata Kelola muse.ai)

## Status repo

- Dibuat 2026-12-07, akun `ruangraya123`, repo `ruangraya123/wikiwih`.
- Inisialisasi pertama ini hanya berisi struktur folder + 4 templat dari panduan.
- Templat untuk `CE`, `BR`, `PR`, `FC`, `RL`, dan `EV` belum ada di panduan — masih terbuka untuk diputuskan dan ditambahkan sebagai templat berikutnya.
