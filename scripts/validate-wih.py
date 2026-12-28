#!/usr/bin/env python3
"""Validator konten WIH (Wiki Industri Halal).

Dijalankan di job `validate` workflow GitHub Actions sebelum deploy.
Cakupan: file Markdown di folder 01-05 (entri WIH). TIDAK memvalidasi
_templates/, docs/, README.md, atau laporan serah terima.

Aturan (disepakati 2026-12-10, lihat docs/ci.md dan PR CI):

GAGAL (exit 1) — deploy dibatalkan:
  - frontmatter tidak ada / tidak tertutup `---`, atau YAML tidak valid
  - field `title` hilang atau kosong
  - field `id` hilang sama sekali
  - `publication_status` di luar {draft, review, published}
  - `verification_status` di luar
    {verified, self_declared, secondary_source, unverified, disputed, outdated}
  - ID bernomor duplikat (dua file dengan ID yang sama persis,
    mis. dua EV-ID-000028)
  - file evidence dengan ID bernomor (bukan placeholder) tanpa
    `source_url` yang terisi, kecuali materi `access_level: submitted`
    (serahan internal memang tidak punya URL publik; cukup peringatan)
  - entri `verified` dengan `verified_by` kosong (verified hanya
    untuk status halal perusahaan/UMKM pada tahap listing)
  - entri KB `published` dengan `curated_by` kosong (entri KB
    merged/live terkurasi tim GKJP, tanpa status verified)

PERINGATAN (tidak menggagalkan) — butuh keputusan kurator:
  - `id` kosong, "TBD", atau mengandung "XXXXXX" (ID belum ditetapkan)
  - `entity_type` di luar 10 kata entitas ERE dan 2 tipe knowledge
    base resmi (`concept`, `process_guide` — lihat tpl-11/tpl-12)
  - file evidence placeholder / `access_level: submitted` tanpa
    `source_url` (materi serahan internal memang tidak punya URL publik)
  - `evidence_ids` / `verification_sources` yang merujuk ke ID bukti
    yang belum ada di repo
    (mis. EV-ID-000004, EV-ID-000010, EV-ID-000011 — belum masuk repo)
  - `publication_status` / `verification_status` tidak ada
    (file evidence dikecualikan dari peringatan `verification_status`:
    bukti dinilai lewat `evidence_quality`, bukan status verifikasi)
  - `accessed_at` kosong pada file evidence
  - `evidence_quality` di luar kosakata yang dikenal

Penggunaan:
    python3 scripts/validate-wih.py [ROOT_REPO]
Default ROOT_REPO adalah direktori kerja saat ini.
Membutuhkan PyYAML (`pip install pyyaml`).
"""

import re
import sys
from pathlib import Path

try:
    import yaml
except ImportError:  # pragma: no cover - handled in CI by pip install
    print(
        "ERROR: PyYAML tidak ditemukan. Jalankan `pip install pyyaml` "
        "terlebih dahulu.",
        file=sys.stderr,
    )
    sys.exit(2)

PUB_STATUSES = {"draft", "review", "published"}
VER_STATUSES = {
    "verified",
    "self_declared",
    "secondary_source",
    "unverified",
    "disputed",
    "outdated",
}
ERE_CODES = {"CO", "BR", "PR", "FC", "IN", "CE", "OR", "RG", "RL", "EV"}
# KB = knowledge base (artikel konsep/panduan, bukan entitas ERE).
KB_CODES = {"KB"}
# Kata entity_type yang dipakai di frontmatter (lihat _templates/):
# evidence, organization, company, ... — BUKAN kode 2 huruf.
ENTITY_TYPES = {
    "company",
    "brand",
    "product",
    "facility",
    "ingredient",
    "certificate",
    "organization",
    "regulation",
    "relationship",
    "evidence",
}
# Tipe knowledge base resmi (tpl-11 konsep, tpl-12 panduan proses).
KB_ENTITY_TYPES = {"concept", "process_guide"}
NUMBERED_ID = re.compile(r"^(CO|BR|PR|FC|IN|CE|OR|RG|RL|EV|KB)-ID-\d{6}$")
CONTENT_DIRS = ("01-", "02-", "03-", "04-", "05-")
EVIDENCE_QUALITY = {
    "primary_official",
    "primary_entity",
    "institutional",
    "secondary_source",
    "informal",
}

failures = []
warnings = []


def fail(path, msg):
    failures.append(f"FAIL {path}: {msg}")


def warn(path, msg):
    warnings.append(f"WARN {path}: {msg}")


def parse_frontmatter(path, display):
    """Kembalikan dict frontmatter YAML, atau None + catat failure."""
    text = path.read_text(encoding="utf-8", errors="replace")
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        fail(display, "tidak ada frontmatter YAML (baris pertama bukan '---')")
        return None
    end = None
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            end = i
            break
    if end is None:
        fail(display, "frontmatter tidak tertutup '---'")
        return None
    try:
        data = yaml.safe_load("\n".join(lines[1:end]))
    except yaml.YAMLError as exc:
        fail(display, f"YAML tidak valid: {exc}")
        return None
    if data is None:
        fail(display, "frontmatter kosong")
        return None
    if not isinstance(data, dict):
        fail(display, "frontmatter bukan mapping YAML")
        return None
    return data


def is_evidence(path, fm):
    return fm.get("entity_type") == "evidence" or "evidences" in path.parts


def main():
    root = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
    files = sorted(
        p
        for p in root.rglob("*.md")
        if any(
            str(p.relative_to(root)).startswith(d) for d in CONTENT_DIRS
        )
    )
    if not files:
        print("ERROR: tidak ada file Markdown di folder 01-05.")
        return 1

    numbered_ids = {}  # id bernomor -> [path, ...]
    evidence_ids_in_repo = set()
    referenced_evidence = []  # (path, ref)
    checked = 0

    for path in files:
        rel = str(path.relative_to(root))
        fm = parse_frontmatter(path, rel)
        if fm is None:
            continue
        checked += 1

        # --- title ---
        title = fm.get("title")
        if title is None or str(title).strip() == "":
            fail(rel, "field `title` hilang atau kosong")

        # --- id ---
        if "id" not in fm:
            fail(rel, "field `id` hilang sama sekali")
            entry_id = None
        else:
            entry_id = fm.get("id")
            entry_id = "" if entry_id is None else str(entry_id).strip()
            if entry_id == "" or entry_id == "TBD" or "XXXXXX" in entry_id:
                warn(
                    rel,
                    f"`id` belum ditetapkan ({entry_id!r}) — "
                    "butuh keputusan kurator sebelum final",
                )
            elif NUMBERED_ID.match(entry_id):
                numbered_ids.setdefault(entry_id, []).append(rel)
                if fm.get("entity_type") == "evidence":
                    evidence_ids_in_repo.add(entry_id)
            else:
                warn(rel, f"`id` bentuk tidak biasa ({entry_id!r})")

        # entity_type di luar 10 kata entitas ERE dan 2 tipe knowledge
        # base resmi (concept/process_guide, tpl-11/tpl-12) -> peringatan.
        # Kata yang dipakai di frontmatter adalah kata seperti
        # evidence/organization, bukan kode 2 huruf.
        etype = fm.get("entity_type")
        if etype is not None and str(etype) not in ENTITY_TYPES | KB_ENTITY_TYPES:
            warn(
                rel,
                f"`entity_type` {str(etype)!r} bukan salah satu dari "
                "10 kata entitas ERE atau tipe knowledge base resmi "
                "(concept/process_guide) — butuh keputusan kurator",
            )

        # --- kosakata status ---
        pub = fm.get("publication_status")
        if pub is None:
            warn(rel, "`publication_status` tidak ada")
        elif str(pub) not in PUB_STATUSES:
            fail(rel, f"`publication_status` {str(pub)!r} di luar kosakata")
        ver = fm.get("verification_status")
        if ver is None:
            # File evidence dinilai lewat evidence_quality; status
            # verifikasi melekat pada klaim entitas, bukan pada bukti.
            is_kb = str(entry_id or "").startswith("KB-") or str(etype) in KB_ENTITY_TYPES
            if not is_evidence(path, fm) and not is_kb:
                warn(rel, "`verification_status` tidak ada")
        elif str(ver) not in VER_STATUSES:
            fail(rel, f"`verification_status` {str(ver)!r} di luar kosakata")

        # verified tanpa verified_by -> gagal; KB published tanpa
        # curated_by -> gagal (KB tidak memakai status verified)
        verified_by = fm.get("verified_by")
        verified_by = "" if verified_by is None else str(verified_by).strip()
        if str(ver) == "verified" and not verified_by:
            fail(rel, "status verified tetapi `verified_by` kosong")
        is_kb = str(entry_id or "").startswith("KB-") or str(etype) in KB_ENTITY_TYPES
        curated_by = fm.get("curated_by")
        curated_by = "" if curated_by is None else str(curated_by).strip()
        if is_kb and str(pub) == "published" and not curated_by:
            fail(rel, "entri KB published tetapi `curated_by` kosong")

        # --- evidence ---
        # source_url wajib untuk evidence bernomor. Evidence placeholder
        # (XXXXXX) / materi serahan (access_level submitted) memang
        # tidak punya URL publik — itu peringatan, bukan kegagalan.
        if is_evidence(path, fm):
            src = fm.get("source_url")
            src_missing = src is None or str(src).strip() == ""
            numbered = bool(entry_id) and bool(NUMBERED_ID.match(entry_id))
            if src_missing and numbered and str(fm.get("access_level")) != "submitted":
                fail(rel, "file evidence bernomor tanpa `source_url` yang terisi")
            elif src_missing:
                warn(
                    rel,
                    "file evidence placeholder/submitted tanpa `source_url` "
                    "(materi serahan internal memang tidak punya URL publik)",
                )
            if not fm.get("accessed_at"):
                warn(rel, "`accessed_at` kosong pada file evidence")

        # evidence_quality di luar kosakata -> peringatan
        eq = fm.get("evidence_quality")
        if eq is not None and str(eq) not in EVIDENCE_QUALITY:
            warn(rel, f"`evidence_quality` {str(eq)!r} di luar kosakata")

        # referensi bukti -> kumpulkan untuk dicek di akhir.
        # Dua nama field dipakai: evidence_ids (kebanyakan templat) dan
        # verification_sources (tpl-03 company, tpl-07 product). Keduanya
        # diperiksa agar tidak ada rujukan EV yang lolos tanpa pemeriksaan.
        for field in ("evidence_ids", "verification_sources"):
            refs = fm.get(field) or []
            if isinstance(refs, str):
                refs = [refs]
            for ref in refs:
                referenced_evidence.append((rel, str(ref).strip()))

    # --- duplikat ID bernomor ---
    for entry_id, paths in sorted(numbered_ids.items()):
        if len(paths) > 1:
            fail(
                ", ".join(paths),
                f"ID bernomor duplikat `{entry_id}` dipakai {len(paths)} file",
            )

    # --- referensi bukti yang belum ada di repo -> peringatan ---
    for rel, ref in referenced_evidence:
        if not ref:
            continue
        if "XXXXXX" in ref or ref in ("TBD", ""):
            warn(rel, f"merujuk bukti placeholder {ref!r} (belum ada di repo)")
        elif NUMBERED_ID.match(ref) and ref not in evidence_ids_in_repo:
            # Hanya periksa referensi EV bernomor; referensi RG/CO dsb.
            # tidak dicek di sini karena entitasnya memang belum masuk.
            if ref.startswith("EV-ID-"):
                warn(
                    rel,
                    f"merujuk bukti {ref} yang belum ada di repo "
                    "(bukti belum masuk / PR terpisah)",
                )

    print(f"Diperiksa: {checked} file entri di folder 01-05")
    print(f"Peringatan: {len(warnings)}")
    for w in warnings:
        print(f"  {w}")
    print(f"Kegagalan: {len(failures)}")
    for f in failures:
        print(f"  {f}")

    if failures:
        print("\nVALIDASI GAGAL — deploy dibatalkan.")
        return 1
    if warnings:
        print("\nVALIDASI LULUS dengan peringatan (butuh keputusan kurator).")
    else:
        print("\nVALIDASI LULUS.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
