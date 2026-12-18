#!/usr/bin/env python3
"""Hasilkan public/llms.txt dari public/sitemap.xml sesudah build Quartz.

llms.txt adalah berkas penemuan untuk mesin AI (format llmstxt.org):
ringkasan situs + tautan halaman kunci dalam Markdown. Dihasilkan ulang
di setiap build agar daftar tautannya tidak basi.
"""
import pathlib
import re
import sys

PUBLIC = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "public")
SITE = "https://wiki.ruangraya.com"

HEADER = """# Wiki Industri Halal

> Wiki Industri Halal (WIH) adalah basis pengetahuan berbasis bukti tentang industri halal — Knowledge Layer IPPH Global (Indonesia Pusat Produsen Halal), inisiatif independen dari Gerakan Konsumen Jadi Produsen (GKJP). WIH bukan lembaga sertifikasi halal, bukan BPJPH/LPH, dan bukan otoritas fatwa; setiap klaim ditopang entri bukti (EV) yang dapat ditelusuri. Pilar kampanyenya: Green, Halal, Youth.

Catatan status: entri-entri WIH saat ini berstatus draf dan belum terverifikasi kurator; nomor KB/EV dapat berubah mengikuti penetapan akhir kurator. Gunakan halaman entri sebagai rujukan awal, dan telusuri tautan bukti (EV) di dalamnya untuk sumber primer.
"""

FOOTER = """
## Situs terkait

- [Ruang Raya](https://ruangraya.com/): kampanye Green - Halal - Youth.
- [Blog Raya](https://blog.ruangraya.com/): artikel publik yang berlandaskan entri WIH.
- [Industri Halal](https://industrihalal.com): portal industri halal.
"""


def title_of(url):
    slug = url.rstrip("/").split("/")[-1]
    return slug.replace("-", " ").title()


def main():
    sitemap = PUBLIC / "sitemap.xml"
    if not sitemap.exists():
        print("llms: sitemap.xml tidak ada, lewati")
        return
    urls = re.findall(r"<loc>([^<]+)</loc>", sitemap.read_text(encoding="utf-8"))
    hubs = [u for u in urls if u.count("/") <= 5]
    entries = [u for u in urls if "kb-id-" in u]
    evs = [u for u in urls if "ev-id-" in u]
    others = [u for u in urls if u not in hubs + entries + evs]

    out = [HEADER, "## Halaman utama dan hub topik", ""]
    out.append(f"- [Beranda Wiki Industri Halal]({SITE}/): pintu masuk dan hub topik.")
    for u in sorted(hubs):
        if u.rstrip("/") == SITE:
            continue
        out.append(f"- [{title_of(u)}]({u})")
    out += ["", "## Entri basis pengetahuan (KB)", ""]
    out += [f"- [{title_of(u)}]({u})" for u in sorted(entries)]
    out += ["", "## Entri bukti (EV)", ""]
    out += [f"- [{title_of(u)}]({u})" for u in sorted(evs)]
    if others:
        out += ["", "## Halaman lain", ""]
        out += [f"- [{title_of(u)}]({u})" for u in sorted(others)]
    out.append(FOOTER)
    (PUBLIC / "llms.txt").write_text("\n".join(out), encoding="utf-8")
    print(f"llms: llms.txt ditulis ({len(urls)} URL)")


if __name__ == "__main__":
    main()
