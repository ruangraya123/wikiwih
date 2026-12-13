---
# === BAGIAN A: RELASI BERARAH ===
id: "RL-ID-000001"
title: "CO-ID-000001 manufactures_product PR-ID-000001"
entity_type: relationship
domain: relasi_dan_bukti

subject_id: "CO-ID-000001"
predicate: manufactures_product   # manufactures_product | owns_brand | operates_facility | supplies_ingredient | certified_under | member_of | located_in | supplies_to
object_id: "PR-ID-000001"

valid_from: "2024-01-01"
valid_until: null

# === BAGIAN B: BUKTI (Wajib — tanpa EV, relasi tidak boleh dibuat) ===
evidence_ids:
  - "EV-ID-000001"
relationship_status: supported     # supported | contested | outdated

# === BAGIAN C: VERIFIKASI ===
verification_status: unverified    # verified | self_declared | secondary_source | unverified | disputed | outdated
last_verified: ""
verified_by: ""                     # Diisi nama/inisial Kurator Manusia bila status menjadi 'verified'

# === BAGIAN D: TATA KELOLA & AKSES ===
access_level: public                # public | submitted | restricted | confidential
publication_status: draft           # draft | review | published
created_by: "muse.ai"
created_at: "2026-12-07T00:00:00Z"
updated_at: "2026-12-07T00:00:00Z"
---

# Relasi: `CO-ID-000001` — manufactures_product → `PR-ID-000001`

## Pernyataan Relasi
<!-- Satu kalimat faktual: subjek — predikat → objek. Contoh: "PT Industri Makanan Nusantara memproduksi Kopi Olahan X." -->

## Bukti Pendukung
* `[EV-ID-000001]` — Dokumen/sumber yang membuktikan relasi ini, Tanggal Akses, Tautan.
<!-- Aturan Disiplin 5: DILARANG mengasumsikan hubungan pasokan/kepemilikan hanya karena dua entitas disebut dalam dokumen yang sama. Relasi HANYA bila bukti EV secara eksplisit mendukungnya. -->

## Kontradiksi (bila ada)
<!-- Bila ada bukti resmi yang bertentangan, sematkan status 'disputed' di frontmatter dan jelaskan kontradiksinya di sini (Aturan Disiplin 8). -->

## Riwayat Perubahan
* `2026-12-07`: Draf awal disusun oleh `muse.ai`, menunggu tinjauan kurator manusia.
