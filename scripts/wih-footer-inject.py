#!/usr/bin/env python3
"""Finalisasi halaman hasil build Quartz WIH sebelum deploy.

Dua tugas, keduanya idempoten:
1. Suntik strip logo jaringan + email ke footer (penanda wih-footer-logos).
2. Perkaya <head> untuk SEO on-page dan optimasi mesin AI (penanda
   wih-seo-inject): sufiks judul situs, og:image kustom, meta author dan
   robots, serta JSON-LD (WebSite, Organization, WebPage, Article,
   BreadcrumbList) yang dibangun dari data halaman itu sendiri.

Dijalankan setelah `npx quartz build`, sebelum rsync ke webroot.
Logo dan gambar OG harus sudah ada di quartz/static/img/ agar ikut
terbit ke public/static/.
"""
import html as htmlmod
import json
import pathlib
import re
import sys

PUBLIC = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "public")
SITE = "https://wiki.ruangraya.com"
SITE_NAME = "Wiki Industri Halal"
OG_IMAGE = f"{SITE}/static/img/og-image.png"
OG_ALT = "Wiki Industri Halal — basis pengetahuan berbasis bukti tentang industri halal"
ORG_ID = f"{SITE}/#organization"
WEBSITE_ID = f"{SITE}/#website"

STRIP = (
    '<div class="wih-footer-logos">'
    '<span class="wih-logo-card"><img src="/static/img/logo/gkjp-logo-web.png" alt="GKJP"></span>'
    '<span class="wih-logo-card"><img src="/static/img/logo/ruangraya-horizontal-hires.svg" alt="Ruangraya"></span>'
    '<span class="wih-logo-card"><img src="/static/img/logo/industrihalal-logo.svg" alt="IndustriHalal"></span>'
    '<span class="wih-logo-card"><img src="/static/img/logo/jadiprodusen-horizontal.svg" alt="JadiProdusen"></span>'
    '<a class="wih-logo-card" href="https://tikettawaf.com"><img src="/static/img/logo/tikettawaf-logo.png" alt="TiketTawaf — Umroh &amp; Haji Marketplace"></a>'
    "</div>"
    '<p class="wih-footer-email"><a href="mailto:info@ruangraya.com">info@ruangraya.com</a></p>'
)

ORGANIZATION = {
    "@type": "Organization",
    "@id": ORG_ID,
    "name": "IPPH Global",
    "alternateName": "Indonesia Pusat Produsen Halal",
    "url": "https://ruangraya.com/",
    "logo": f"{SITE}/static/img/logo/ruangraya-horizontal-hires.svg",
    "email": "info@ruangraya.com",
    "description": (
        "IPPH Global (Indonesia Pusat Produsen Halal) adalah inisiatif "
        "independen dari Gerakan Konsumen Jadi Produsen (GKJP) untuk "
        "memperkuat produsen halal Indonesia. IPPH Global bukan lembaga "
        "sertifikasi halal, bukan BPJPH/LPH, dan bukan otoritas fatwa."
    ),
    "sameAs": [
        "https://ruangraya.com/",
        "https://industrihalal.com",
        "https://blog.ruangraya.com/",
        "https://jadiprodusen.com",
    ],
}


def meta_content(text, attr, value):
    m = re.search(
        rf'<meta[^>]*{attr}="{re.escape(value)}"[^>]*content="([^"]*)"',
        text,
    )
    if not m:
        m = re.search(
            rf'<meta[^>]*content="([^"]*)"[^>]*{attr}="{re.escape(value)}"',
            text,
        )
    return htmlmod.unescape(m.group(1)) if m else ""


def set_meta(text, attr, value, content):
    """Ganti content meta yang ada, atau sisipkan meta baru sebelum </head>."""
    esc = htmlmod.escape(content, quote=True)
    pat = re.compile(rf'(<meta[^>]*{attr}="{re.escape(value)}"[^>]*content=")[^"]*(")')
    if pat.search(text):
        return pat.sub(rf"\g<1>{esc}\g<2>", text, count=1)
    pat2 = re.compile(rf'(<meta[^>]*content=")[^"]*("[^>]*{attr}="{re.escape(value)}")')
    if pat2.search(text):
        return pat2.sub(rf"\g<1>{esc}\g<2>", text, count=1)
    return text.replace("</head>", f'<meta {attr}="{value}" content="{esc}"/></head>', 1)


def humanize(segment):
    seg = re.sub(r"^\d+-", "", segment)
    seg = re.sub(r"^(kb|ev)-id-\d+-", "", seg)
    return seg.replace("-", " ").strip().title() or segment


def build_jsonld(canonical, title, description, og_type, modified):
    path = canonical[len(SITE):] if canonical.startswith(SITE) else "/"
    segments = [s for s in path.split("/") if s]
    graph = []
    if not segments:
        graph.append({
            "@type": "WebSite",
            "@id": WEBSITE_ID,
            "name": SITE_NAME,
            "url": f"{SITE}/",
            "inLanguage": "id-ID",
            "description": description,
            "publisher": {"@id": ORG_ID},
        })
        graph.append(ORGANIZATION)
    webpage = {
        "@type": "WebPage",
        "@id": f"{canonical}#webpage",
        "url": canonical,
        "name": title,
        "inLanguage": "id-ID",
        "isPartOf": {"@id": WEBSITE_ID},
    }
    if description:
        webpage["description"] = description
    if modified:
        webpage["dateModified"] = modified
    if segments:
        crumbs = [{"@type": "ListItem", "position": 1, "name": SITE_NAME, "item": f"{SITE}/"}]
        acc = ""
        for i, seg in enumerate(segments):
            acc += f"/{seg}"
            name = title if i == len(segments) - 1 else humanize(seg)
            crumbs.append({
                "@type": "ListItem",
                "position": i + 2,
                "name": name,
                "item": f"{SITE}{acc}",
            })
        webpage["breadcrumb"] = {"@id": f"{canonical}#breadcrumb"}
        graph.append(webpage)
        graph.append({
            "@type": "BreadcrumbList",
            "@id": f"{canonical}#breadcrumb",
            "itemListElement": crumbs,
        })
    else:
        graph.append(webpage)
    if og_type == "article":
        article = {
            "@type": "Article",
            "@id": f"{canonical}#article",
            "headline": title,
            "inLanguage": "id-ID",
            "author": {"@id": ORG_ID},
            "publisher": {"@id": ORG_ID},
            "mainEntityOfPage": {"@id": f"{canonical}#webpage"},
            "image": OG_IMAGE,
            "isPartOf": {"@id": WEBSITE_ID},
        }
        if description:
            article["description"] = description
        if modified:
            article["dateModified"] = modified
        section_seg = segments[1] if len(segments) > 1 and segments[0] == "antrian-entri" else (segments[0] if segments else "")
        if section_seg:
            article["articleSection"] = humanize(section_seg)
        graph.append(article)
    return {"@context": "https://schema.org", "@graph": graph}


def enrich_head(text):
    if "wih-seo-inject" in text or "</head>" not in text:
        return text, False
    m = re.search(r"<title>(.*?)</title>", text, re.S)
    title = htmlmod.unescape(m.group(1)).strip() if m else SITE_NAME
    canonical_m = re.search(r'<link[^>]*rel="canonical"[^>]*href="([^"]*)"', text)
    canonical = canonical_m.group(1) if canonical_m else f"{SITE}/"
    description = meta_content(text, "name", "description")
    og_type = meta_content(text, "property", "og:type") or "website"
    time_m = re.search(r'<time[^>]*datetime="([^"]*)"', text)
    modified = time_m.group(1) if time_m else ""
    path = canonical[len(SITE):] if canonical.startswith(SITE) else "/"
    is_home = path in ("", "/")

    # Sufiks nama situs pada judul halaman selain beranda
    if not is_home and not title.endswith(SITE_NAME):
        new_title = f"{title} | {SITE_NAME}"
        text = text.replace(f"<title>{m.group(1)}</title>", f"<title>{htmlmod.escape(new_title)}</title>", 1)
        text = set_meta(text, "property", "og:title", new_title)
        text = set_meta(text, "name", "twitter:title", new_title)

    # Gambar OG kustom (satu gambar untuk seluruh situs)
    text = set_meta(text, "property", "og:image", OG_IMAGE)
    text = set_meta(text, "name", "twitter:image", OG_IMAGE)
    text = set_meta(text, "property", "og:image:width", "1200")
    text = set_meta(text, "property", "og:image:height", "630")
    text = set_meta(text, "property", "og:image:alt", OG_ALT)
    text = set_meta(text, "name", "twitter:image:alt", OG_ALT)

    # Meta penulis dan arahan perayap
    text = set_meta(text, "name", "author", "IPPH Global — Wiki Industri Halal")
    text = set_meta(
        text, "name", "robots",
        "index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1",
    )

    # JSON-LD
    jsonld = build_jsonld(canonical, title, description, og_type, modified)
    block = (
        "<!-- wih-seo-inject -->"
        '<script type="application/ld+json">'
        + json.dumps(jsonld, ensure_ascii=False)
        + "</script>"
    )
    text = text.replace("</head>", block + "</head>", 1)
    return text, True


footer_changed = 0
seo_changed = 0
skipped = 0
for html_file in PUBLIC.rglob("*.html"):
    text = html_file.read_text(encoding="utf-8")
    original = text
    if "</footer>" in text and "wih-footer-logos" not in text:
        text = text.replace("</footer>", STRIP + "</footer>", 1)
        footer_changed += 1
    text, did_seo = enrich_head(text)
    if did_seo:
        seo_changed += 1
    if text != original:
        html_file.write_text(text, encoding="utf-8")
    else:
        skipped += 1

print(f"footer inject: {footer_changed} halaman diubah")
print(f"seo inject: {seo_changed} halaman diperkaya, {skipped} dilewati")
