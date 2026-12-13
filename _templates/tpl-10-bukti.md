---
# === BAGIAN A: IDENTITAS BUKTI ===
id: "EV-ID-000001"
entity_type: evidence
domain: relasi_dan_bukti

title: "Katalog Produk dan Sertifikat Resmi Perusahaan"
source_type: official_registry   # official_registry | official_document | company_website | annual_report | association_directory | university_research | lab_test | credible_media | market_research | social_media
publisher: "BPJPH"
source_url: "https://bpjph.halal.go.id/search"
document_date: "2024-10-15"
accessed_at: "2026-11-20T10:15:00Z"

# === BAGIAN B: KLAIM YANG DIDUKUNG ===
supports_claims:
  - "CO-ID-000001 manufactures PR-ID-000001"
  - "PR-ID-000001 certified_under CE-ID-000001"

# === BAGIAN C: KUALITAS BUKTI (Hierarki Tingkat A–E) ===
evidence_quality: primary_official  # Tingkat A: primary_official | Tingkat B: primary_entity | Tingkat C: institutional | Tingkat D: secondary_source
reuse_permission: public_open        # public_open | restricted | unknown
notes: "Tervalidasi melalui pencocokan nomor pendaftaran resmi."

# === BAGIAN D: TATA KELOLA & AKSES ===
# Bukti tidak memakai verification_status (dinilai lewat evidence_quality);
# verified_by diisi kurator bila bukti diterbitkan (publication_status: published).
verified_by: ""
access_level: public                 # public | submitted | restricted | confidential
publication_status: draft            # draft | review | published
created_by: "muse.ai"
created_at: "2026-12-07T00:00:00Z"
updated_at: "2026-12-07T00:00:00Z"
---

# Bukti: {{title}}

## Ringkasan Isi Dokumen
<!-- Apa yang dokumen ini buktikan, dalam 1-2 kalimat faktual. Kutip klaim spesifiknya, bukan kesan umum. -->

## Klaim yang Didukung
* `CO-ID-000001 manufactures PR-ID-000001`
* `PR-ID-000001 certified_under CE-ID-000001`

## Tautan & Akses
* **Penerbit:** BPJPH
* **URL:** https://bpjph.halal.go.id/search
* **Tanggal Dokumen:** `2024-10-15`
* **Diakses:** `2026-11-20T10:15:00Z`

## Catatan Kualitas (Hierarki Bukti)
<!-- Tingkat A–D boleh jadi dasar verifikasi. Tingkat E (media sosial/forum — source_type social_media) HANYA petunjuk awal dan DILARANG jadi dasar verifikasi. Bila sumber ini Tingkat E, tulis di sini dan jangan pakai untuk mengubah verification_status entitas mana pun. -->

## Riwayat Perubahan
* `2026-12-07`: Draf awal disusun oleh `muse.ai`.
