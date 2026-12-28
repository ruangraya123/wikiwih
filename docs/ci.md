# CI / Deploy Otomatis WIH

Workflow GitHub Actions di `.github/workflows/deploy.yml` ("Deploy WIH").
Diadaptasi dari `ibraji-cpu/irawiki` — bukan salinan mentah (lihat komentar
di atas file workflow untuk perbedaan lengkapnya).

## Apa yang dilakukan workflow

Pemicu: push ke `main` **dan** manual (`workflow_dispatch`). Tidak ada
penanganan `[skip ci]` — setiap push ke `main` memicu workflow, sama
seperti irawiki. Kurator boleh mengubah keputusan ini nanti.

Concurrency: `group: deploy`, `cancel-in-progress: false` (deploy yang
sedang jalan tidak dibatalkan oleh push berikutnya).

| Job | Isi |
| --- | --- |
| `validate` | Checkout, Python 3.12, `pip install pyyaml`, lalu `python3 scripts/validate-wih.py`. Gagal di sini = job `deploy` tidak jalan. Tidak butuh Secrets — jadi job ini hijau walau Secrets belum diisi. |
| `deploy` (butuh `validate`) | Setup SSH key dari Secrets, SSH ke server, rebuild Quartz dari GitHub `main` (`scripts/rebuild-quartz.sh` sebagai `muse`), `sudo rsync` ke `/var/www/wiki.ruangraya.com/html/`, lalu cek live `https://wiki.ruangraya.com/` + 2 URL artikel (harus 200). |

## Yang TIDAK dilakukan workflow

- Tidak ada auto-merge. Perubahan masuk lewat branch + PR; keputusan
  publikasi dan merge di Raya, kurasi oleh tim dari Gerakan Konsumen
  Jadi Produsen (GKJP).
- Tidak mengubah status apa pun oleh CI. Entri KB merged/live berstatus
  terkurasi GKJP tanpa verified; verified dicadangkan untuk status
  halal perusahaan/UMKM pada tahap listing.
- Tidak ada private key di dalam file mana pun di repo ini.

## Secrets — hanya pemilik repo yang mengisi

Diisi oleh **pemilik repo / akun `ruangraya123`** di GitHub repo
**Settings > Secrets and variables > Actions**. Nama sama seperti irawiki:

| Secret | Nilai yang diharapkan |
| --- | --- |
| `SSH_HOST` | `103.150.227.99` (server `raya`) |
| `SSH_PORT` | `22` |
| `SSH_USER` | `ubuntu` |
| `SSH_PRIVATE_KEY` | Private key SSH akun `ubuntu` di server (kunci deploy). **Bukan** private key `muse` dari VM Muse, dan **jangan pernah** ditempel di chat, file, atau workflow. |
| `SSH_PUBLIC_KEY` | Baris host key server untuk `known_hosts` (mis. hasil `ssh-keyscan -t ed25519 103.150.227.99`). |

Kenapa `SSH_USER` harus `ubuntu`, bukan `muse`?
Build Quartz jalan sebagai `muse` (`/home/muse/quartz`, Node di
`/home/muse/.local/...`), tapi deploy ke `/var/www/wiki.ruangraya.com/html/`
milik `www-data` dan `muse` tidak punya sudo — jadi deploy harus
`sudo rsync` sebagai `ubuntu`. Workflow mengecek ini di awal: kalau
`SSH_USER` diisi `muse`, job `deploy` gagal cepat dengan pesan jelas.

## Cara menguji

1. Merge PR CI ini (keputusan Raya).
2. Isi ke-5 Secrets di atas (hanya pemilik repo).
3. Buka repo **Actions > Deploy WIH > Run workflow** (`workflow_dispatch`).
4. Tunggu sampai log hijau, lalu buka tautan run-nya.
   - Kalau Secrets belum diisi: job `validate` hijau, job `deploy`
     gagal di langkah SSH — itu **diharapkan**, bukan bug. Isi Secrets
     lalu jalankan ulang.
   - Kalau `validate` merah: baca laporan per-file-nya, perbaiki
     konten di branch + PR (jangan edit langsung di `main`).

## Validasi — gagal vs peringatan

Lihat `scripts/validate-wih.py` (docstring di atas file). Ringkasnya:

**Gagal (deploy dibatalkan):** frontmatter hilang / YAML tidak valid;
`title` atau `id` hilang; `publication_status` / `verification_status`
di luar kosakata; ID bernomor duplikat; file evidence **bernomor**
tanpa `source_url` (kecuali materi `submitted`, yang cukup
diperingatkan); entri `verified` dengan `verified_by` kosong; entri
KB `published` dengan `curated_by` kosong.

**Peringatan (lulus, tapi butuh keputusan kurator):** `id` kosong /
`TBD` / `XXXXXX`; `entity_type` di luar 10 kata entitas ERE dan 2 tipe
knowledge base resmi (`concept` tpl-11, `process_guide` tpl-12, ID
berkode `KB`); file evidence placeholder / materi
`submitted` tanpa `source_url` (memang tidak punya URL publik);
referensi `evidence_ids` / `verification_sources` ke bukti yang belum ada di
repo (mis. EV-ID-000004, EV-ID-000010, EV-ID-000011); `accessed_at`
kosong pada evidence. File evidence tidak diperingatkan soal
`verification_status` yang absen: bukti dinilai lewat
`evidence_quality`, status verifikasi melekat pada klaim entitas.

Validasi ini lulus pada `main` saat PR CI dibuat (commit `15fd04ca`,
merge PR #1) — dengan peringatan, tanpa kegagalan.

## Stack live (untuk konteks agen CI berikutnya)

- Generator: Quartz 5.5.0, Node v22.22.0 / npm 10.9.4,
  `/home/muse/quartz`, config `pageTitle: Wiki Industri Halal`,
  `baseUrl: wiki.ruangraya.com`, `locale: id-ID`.
- Server: `raya`, `103.150.227.99`, Ubuntu 24.04. Domain wiki
  `wiki.ruangraya.com` (nginx vhost + SSL Certbot), nginx root
  `/var/www/wiki.ruangraya.com/html/`, `try_files $uri $uri.html $uri/ =404`.
  Catatan: `ruangraya.com` adalah landing page terpisah (tulisan besar
  "Cek Wiki Industri Halal" yang mengarah ke `wiki.ruangraya.com`), bukan
  wiki — deploy WIH hanya ke `/var/www/wiki.ruangraya.com/html/`, jangan
  pernah diarahkan ke root `ruangraya.com`.
- Konten Quartz di `/home/muse/quartz/content/antrian-entri/`
  (URL lama `/antrian-entri/...` dipertahankan). LiteLLM di port 4000
  tidak boleh diganggu; preview Quartz di port 8080.
