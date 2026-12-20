#!/bin/bash
# Rebuild Quartz Wiki Industri Halal (WIH) di server raya DARI GitHub main.
#
# Dipanggil oleh GitHub Actions (.github/workflows/deploy.yml) lewat SSH
# sebagai user ubuntu, yang menjalankannya sebagai user muse:
#   sudo -u muse bash scripts/rebuild-quartz.sh
# Bisa juga dijalankan langsung sebagai user muse di server.
#
# Yang dilakukan skrip ini:
#   1. update checkout wikiwih-source ke origin/main terbaru
#   2. backup konten Quartz lama, lalu sinkron konten DARI GitHub main
#      ke /home/muse/quartz/content/antrian-entri/ (URL lama /antrian-entri/...
#      dipertahankan — TIDAK memakai path bare /01-.../)
#   3. build Quartz bersih + preview di port 8080 (curl check),
#      lalu inject strip logo footer (scripts/wih-footer-inject.py)
#      SESUDAH preview — build --serve membangun ulang public/.
# Yang TIDAK dilakukan skrip ini:
#   - TIDAK mengubah status apa pun (draft/unverified/verified_by dibiarkan
#     apa adanya — hanya kurator Ibrahim Aji yang mengubahnya)
#   - TIDAK deploy ke nginx (deploy = sudo rsync oleh ubuntu, di workflow)
#   - TIDAK menyentuh LiteLLM di port 4000
#
# Prasyarat di server: Node di /home/muse/.local/node-v22.22.0-linux-x64,
# Quartz di /home/muse/quartz, checkout repo di /home/muse/wikiwih-source.
set -euo pipefail

MUSE_HOME=/home/muse
QUARTZ_DIR="$MUSE_HOME/quartz"
WIKI_SOURCE="$MUSE_HOME/wikiwih-source"
NODE_BIN="$MUSE_HOME/.local/node-v22.22.0-linux-x64/bin"
export PATH="$NODE_BIN:$PATH"

echo "=== 0. Versi ==="
node --version
npm --version
whoami

echo "=== 1. Update wikiwih-source ke origin/main terbaru ==="
if [ -d "$WIKI_SOURCE/.git" ]; then
  cd "$WIKI_SOURCE"
  git fetch origin
  git checkout main
  git pull --ff-only origin main
else
  echo "wikiwih-source belum ada — clone baru"
  sudo -u muse git clone https://github.com/ruangraya123/wikiwih.git "$WIKI_SOURCE" 2>/dev/null \
    || git clone https://github.com/ruangraya123/wikiwih.git "$WIKI_SOURCE"
  cd "$WIKI_SOURCE"
fi
git log --oneline -3
git status --short | head -20 || true
MAIN_COMMIT="$(git rev-parse --short HEAD)"
echo "Main commit: $MAIN_COMMIT"

echo "=== 2. Hitung file Markdown di main ==="
CONTENT_COUNT="$(find 01-halal-dan-regulasi 02-proses-halal-dan-keterlacakan 03-industri-halal-dan-rantai-nilai 04-wakaf-produktif-dan-masjid 05-relasi-dan-bukti -name '*.md' 2>/dev/null | wc -l)"
echo "File di 01/02/03/04/05: $CONTENT_COUNT"
LAPORAN_COUNT="$(ls docs/review/laporan-serah-terima/*.md 2>/dev/null | wc -l)"
echo "File di docs/review/laporan-serah-terima/: $LAPORAN_COUNT (diharapkan 9: 8 laporan + README.md)"

echo "=== 3. Backup konten Quartz lama ==="
BACKUP_DIR="$QUARTZ_DIR/content.bak.$(date +%Y%m%d)"
cp -a "$QUARTZ_DIR/content" "$BACKUP_DIR"
echo "Backup: $BACKUP_DIR"

echo "=== 4. Sinkron konten DARI GitHub main, URL tetap /antrian-entri/... ==="
cd "$QUARTZ_DIR/content/antrian-entri"
rm -rf 01-halal-dan-regulasi 02-proses-halal-dan-keterlacakan 03-industri-halal-dan-rantai-nilai 04-wakaf-produktif-dan-masjid 05-relasi-dan-bukti laporan
cp -a "$WIKI_SOURCE/01-halal-dan-regulasi" .
cp -a "$WIKI_SOURCE/02-proses-halal-dan-keterlacakan" .
cp -a "$WIKI_SOURCE/03-industri-halal-dan-rantai-nilai" .
cp -a "$WIKI_SOURCE/04-wakaf-produktif-dan-masjid" .
cp -a "$WIKI_SOURCE/05-relasi-dan-bukti" .
mkdir -p laporan
cp -a "$WIKI_SOURCE/docs/review/laporan-serah-terima/"*.md laporan/
rm -f laporan/README.md   # README penjelasan, bukan halaman konten
find . -name '.gitkeep' -delete
SYNCED="$(find . -name '*.md' | wc -l)"
echo "File Markdown di antrian-entri setelah sinkron: $SYNCED"

echo "=== 4b. Cek status (HANYA LAPOR, JANGAN UBAH) ==="
grep -h -m1 'publication_status:' 01-halal-dan-regulasi/konsep/green-halal-youth.md || true
grep -h -m1 'verification_status:' 01-halal-dan-regulasi/konsep/green-halal-youth.md || true
grep -h -m1 'verified_by:' 01-halal-dan-regulasi/konsep/green-halal-youth.md || true
echo "Status di atas dibiarkan apa adanya. Kalau ada yang verified/published, itu keputusan kurator."

echo "=== 5. Beranda dari repo: salin index.md GitHub main, lalu stempel commit ==="
# Beranda (index.md) kini hidup di repo GitHub dan melewati review kurator
# seperti entri lain. Salin versi repo menimpa salinan server (backup konten
# lama sudah dibuat di langkah 3), lalu perbarui stempel commit-nya.
cp -a "$WIKI_SOURCE/index.md" "$QUARTZ_DIR/content/index.md"
echo "index.md: disalin dari GitHub main"
python3 - <<PY
import re
p = "$QUARTZ_DIR/content/index.md"
t = open(p).read()
old = "Konten di situs ini disalin dari Drive dan GitHub untuk keperluan pratinjau, dan tidak ada satu pun yang didorong kembali ke GitHub dari sini tanpa persetujuan kurator."
new = (
    "Konten di situs ini disalin dari GitHub main (commit $MAIN_COMMIT); "
    "Google Drive hanya jalur masuk draf. Tidak ada satu pun yang didorong "
    "kembali ke GitHub dari sini tanpa persetujuan kurator."
)
if old in t:
    t = t.replace(old, new)
    print("index.md: kalimat sumber diperbarui")
elif re.search(r"GitHub main \(commit [0-9a-f]+\)", t):
    # Kalimat GitHub sudah ada dari run sebelumnya — perbarui nomor commit-nya
    # ke main terbaru, jangan biarkan label lama (mis. c02dbca) tertinggal.
    t = re.sub(r"GitHub main \(commit [0-9a-f]+\)", f"GitHub main (commit $MAIN_COMMIT)", t)
    print(f"index.md: nomor commit diperbarui ke $MAIN_COMMIT")
else:
    print("index.md: kalimat lama tidak ditemukan, TIDAK diubah — cek manual")
open(p, "w").write(t)
PY

echo "=== 6. Build Quartz (clean) ==="
cd "$QUARTZ_DIR"
rm -rf public
npx quartz build
echo "--- hasil build ---"
du -sh public
cat public/CNAME
grep -o '<url>' public/sitemap.xml | wc -l
ls -d public/antrian-entri 2>/dev/null || true

# Finalisasi public/ sebelum deploy: inject footer, normalkan izin
# baca umum (aset salinan Quartz bisa membawa izin sumber yang
# tidak terbaca nginx -> 403 pada logo + hero, run #26), lalu
# gerbang: gagalkan run bila strip footer/email/hero tidak ada,
# supaya regresi senyap tidak lolos lagi. Dipanggil di SEMUA
# jalur keluar yang menganggap public/ siap deploy.
finalisasi_public() {
  echo "--- inject strip logo footer + email + SEO/AEO ---"
  python3 "$WIKI_SOURCE/scripts/wih-footer-inject.py" public || echo "PERINGATAN: inject footer gagal — footer tanpa strip logo, cek manual"
  cp "$WIKI_SOURCE/seo/robots.txt" public/robots.txt
  cp "$WIKI_SOURCE/seo/aeadb767b62746e7b3707987e127c843.txt" public/aeadb767b62746e7b3707987e127c843.txt
  python3 "$WIKI_SOURCE/scripts/wih-make-llms.py" public || echo "PERINGATAN: pembuatan llms.txt gagal"
  chmod -R a+rX public
  grep -q 'wih-footer-logos' public/index.html || { echo "GAGAL: strip footer tidak ada di public/index.html"; exit 1; }
  grep -q 'info@ruangraya.com' public/index.html || { echo "GAGAL: email footer tidak ada di public/index.html"; exit 1; }
  grep -q 'tikettawaf-logo.png' public/index.html || { echo "GAGAL: logo TiketTawaf tidak ada di strip footer public/index.html"; exit 1; }
  test -f public/static/img/logo/tikettawaf-logo.png || { echo "GAGAL: berkas logo TiketTawaf tidak ada di public/static/img/logo/"; exit 1; }
  test -f public/raya-hero-landscape.webp || { echo "GAGAL: hero tidak ada di public/"; exit 1; }
  grep -q 'application/ld+json' public/index.html || { echo "GAGAL: JSON-LD tidak ada di public/index.html"; exit 1; }
  grep -q 'static/img/og-image.png' public/index.html || { echo "GAGAL: og:image kustom tidak ada di public/index.html"; exit 1; }
  test -f public/robots.txt || { echo "GAGAL: robots.txt tidak ada di public/"; exit 1; }
  test -f public/aeadb767b62746e7b3707987e127c843.txt || { echo "GAGAL: berkas kunci IndexNow tidak ada di public/"; exit 1; }
  test -f public/llms.txt || { echo "GAGAL: llms.txt tidak ada di public/"; exit 1; }
  echo "finalisasi public/ ok: strip footer + email + hero + SEO/AEO ada, izin baca umum"
}

echo "=== 7. Preview port 8080 (jangan ganggu LiteLLM port 4000) ==="
# Port bisa saja masih dipegang sisa serve Quartz dari run sebelumnya
# (run #4: skrip lama exit 1 tanpa mematikan proses anak serve-nya, jadi
# run #5 gagal di cek ini). Jangan gagalkan run karena itu: coba bersihkan
# sisa serve Quartz lama, dan kalau port tetap sibuk, lewati preview saja —
# build public/ sudah selesai dan deploy tidak butuh preview.
if ss -ltn 2>/dev/null | grep -q ':8080'; then
  echo "PERINGATAN: port 8080 sudah dipakai — coba bersihkan sisa serve Quartz lama"
  pkill -f "quartz build --serve --port 8080" || true
  for i in 1 2 3 4 5 6 7 8 9 10; do
    ss -ltn 2>/dev/null | grep -q ':8080' || break
    sleep 1
  done
  if ss -ltn 2>/dev/null | grep -q ':8080'; then
    echo "PERINGATAN: port 8080 masih dipakai (bukan serve Quartz kita) — lewati preview, lanjut deploy"
    # Inject WAJIB sesudah preview: build --serve membangun ulang
# public/ dari nol (terbukti run 50128382819). Di titik ini final.
finalisasi_public

echo "=== SELESAI — public/ siap. Deploy (di workflow, sebagai ubuntu): sudo rsync -av --delete $QUARTZ_DIR/public/ /var/www/wiki.ruangraya.com/html/ ==="
    exit 0
  fi
fi
echo "port 8080 bebas"
npx quartz build --serve --port 8080 > /tmp/quartz-serve.log 2>&1 &
SERVE_PID=$!
# Tunggu port 8080 benar-benar melayani, maksimal ~90 detik.
# build --serve membangun ulang dari nol; build dingin bisa
# memakan >25 detik (teramati 46 detik pada run 50120105485
# attempt 5), sehingga sleep tetap 25 membuat curl check di
# bawah gagal padahal build-nya sehat.
for i in $(seq 1 45); do
  curl -s -o /dev/null http://127.0.0.1:8080/ && break
  kill -0 "$SERVE_PID" 2>/dev/null || break
  sleep 2
done
check() { # check <url> <label>
  code="$(curl -sL -o /dev/null -w '%{http_code}' "$1")"
  echo "$2: HTTP $code ($1)"
  [ "$code" = "200" ] || { echo "GAGAL: $2 bukan 200"; kill $SERVE_PID || true; exit 1; }
}
check "http://127.0.0.1:8080/" "beranda"
curl -s http://127.0.0.1:8080/ | grep -o '<title>[^<]*</title>' | head -1
check "http://127.0.0.1:8080/antrian-entri/01-halal-dan-regulasi/konsep/green-halal-youth" "green-halal-youth"
check "http://127.0.0.1:8080/antrian-entri/05-relasi-dan-bukti/evidences/EV-ID-000028-uu-33-2014-jaminan-produk-halal" "EV-ID-000028"
kill $SERVE_PID || true
# Quartz serve memunculkan proses anak (esbuild, dsb.) yang bisa menahan
# port 8080 beberapa detik setelah induknya mati — tunggu port benar-benar
# bebas, bersihkan sisa proses serve kita sendiri, dan jangan gagalkan run
# hanya karena port belum lepas tepat waktu. Ini memperbaiki run #4
# (14:42 WIB): semua curl check 200, tapi skrip lama exit 1 setelah
# sleep 2 detik karena port masih terpegang proses anaknya sendiri.
for i in 1 2 3 4 5 6 7 8 9 10; do
  ss -ltn 2>/dev/null | grep -q ':8080' || { echo "port 8080 bebas lagi"; break; }
  if [ "$i" = 5 ]; then
    pkill -f "quartz build --serve --port 8080" || true
  fi
  sleep 1
done
if ss -ltn 2>/dev/null | grep -q ':8080'; then
  echo "PERINGATAN: port 8080 masih dipakai setelah preview dimatikan — lanjut deploy, cek manual nanti"
fi
# Inject WAJIB sesudah preview: build --serve membangun ulang
# public/ dari nol (terbukti run 50128382819). Di titik ini final.
finalisasi_public

echo "=== SELESAI — public/ siap. Deploy (di workflow, sebagai ubuntu): sudo rsync -av --delete $QUARTZ_DIR/public/ /var/www/wiki.ruangraya.com/html/ ==="
