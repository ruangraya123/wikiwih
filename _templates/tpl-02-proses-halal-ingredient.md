---
# === BAGIAN A: IDENTITAS BAHAN / PROSES ===
id: "IN-ID-000001"
title: "Nama Bahan Baku atau Bahan Tambahan Kritis"
entity_type: ingredient
domain: proses_halal_dan_keterlacakan

ingredient_category: "emulsifier" # raw_agricultural | additive | emulsifier | flavor | enzyme | gelatin | packaging
critical_point_level: high        # high | medium | low
origin_sources:
  - "Nabati (Kelapa Sawit)"
  - "Hewani (Perlu Verifikasi Jenis & Penyembelihan)"
  - "Sintetis / Mikrobial"

# === BAGIAN B: KETERLACAKAN & RISIKO KEHALALAN ===
traceability_checkpoints:
  - origin_verification
  - ingredient_breakdown
  - toll_manufacturing_assurance
  - halal_cold_chain_integrity
related_certificate_ids:
  - "CE-ID-000001"
related_company_ids:
  - "CO-ID-000001"

# === BAGIAN C: BUKTI & VERIFIKASI ===
evidence_ids:
  - "EV-ID-000002"
evidence_quality: institutional   # primary_official | primary_entity | institutional | secondary_source
verification_status: unverified     # verified | self_declared | secondary_source | unverified | disputed | outdated
verified_by: ""
verification_date: ""

# === BAGIAN D: TATA KELOLA & AKSES ===
access_level: public                # Jangan tampilkan formula komersial rahasia (confidential) di laman publik
publication_status: draft
created_by: "muse.ai"
created_at: "2026-12-07T00:00:00Z"
updated_at: "2026-12-07T00:00:00Z"
---

# {{title}}

## Deskripsi Fungsi & Penggunaan di Industri F&B
<!-- Jelaskan fungsi teknis bahan/proses ini secara netral dan berbasis literatur/standar industri. -->

## Analisis Titik Kritis Kehalalan (*Critical Control Points*)
1. **Asal Bahan (*Origin Verification*):** ...
2. **Proses Pengolahan & Media Pertumbuhan (*Ingredient Breakdown*):** ...
3. **Risiko Kontaminasi Silang (*Maklon & Logistik Rantai Dingin*):** ...

## Aspek Keberlanjutan (*Green*) & Alternatif Ramah Lingkungan
<!-- Catat jika ada inovasi bahan pengganti nabati/ramah lingkungan dari riset universitas atau inovator muda. -->

## Dokumen Bukti & Referensi Laboratorium / Standar
* `[EV-ID-000002]` — Nama Publikasi/Uji Lab/LPH, Tanggal Akses, Tautan.

## Riwayat Perubahan
* `2026-12-07`: Draf awal disusun oleh `muse.ai`.
