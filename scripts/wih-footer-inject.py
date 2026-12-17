#!/usr/bin/env python3
"""Suntik strip logo jaringan + email ke footer setiap halaman hasil build Quartz WIH.

Dijalankan setelah `npx quartz build`, sebelum rsync ke webroot.
Idempoten: halaman yang sudah memuat penanda wih-footer-logos dilewati.
Logo harus sudah ada di quartz/static/img/logo/ agar ikut terbit ke public/static/.
"""
import pathlib
import sys

PUBLIC = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "public")

STRIP = (
    '<div class="wih-footer-logos">'
    '<span class="wih-logo-card"><img src="/static/img/logo/gkjp-logo-web.png" alt="GKJP"></span>'
    '<span class="wih-logo-card"><img src="/static/img/logo/ruangraya-horizontal-hires.svg" alt="Ruangraya"></span>'
    '<span class="wih-logo-card"><img src="/static/img/logo/industrihalal-logo.svg" alt="IndustriHalal"></span>'
    '<span class="wih-logo-card"><img src="/static/img/logo/jadiprodusen-horizontal.svg" alt="JadiProdusen"></span>'
    "</div>"
    '<p class="wih-footer-email"><a href="mailto:info@ruangraya.com">info@ruangraya.com</a></p>'
)

changed = 0
skipped = 0
for html in PUBLIC.rglob("*.html"):
    text = html.read_text(encoding="utf-8")
    if "wih-footer-logos" in text:
        skipped += 1
        continue
    if "</footer>" not in text:
        skipped += 1
        continue
    html.write_text(text.replace("</footer>", STRIP + "</footer>", 1), encoding="utf-8")
    changed += 1

print(f"footer inject: {changed} halaman diubah, {skipped} dilewati")
