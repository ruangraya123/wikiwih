---
# === BAGIAN A: IDENTITAS PRODUK ===
id: "PR-ID-000001"
title: "Nama Produk Pangan"
entity_type: product
domain: industri_halal_dan_rantai_nilai

brand_id: "BR-ID-000001"
company_id: "CO-ID-000001"
product_category: "food_beverage"   # food_beverage | cosmetics | pharmaceutical | fashion | other
sub_category: "beverages_coffee"
country_of_origin: ID
market_availability:
  - ID
  - MY

# === BAGIAN B: BAHAN, FASILITAS & SERTIFIKAT (per produk, jangan digeneralisasi) ===
ingredient_records:
  - "IN-ID-000001"
facility_ids:
  - "FC-ID-000001"

halal_claim_status: unknown          # certified | self_declared | not_certified | unknown — isi 'certified' HANYA bila ada nomor CE di bawah
certificate_ids:
  - "CE-ID-000001"

# === BAGIAN C: BUKTI & VERIFIKASI ===
verification_status: unverified     # verified | self_declared | secondary_source | unverified | disputed | outdated
verification_sources:
  - "EV-ID-000001"
last_verified: ""
verified_by: ""                      # Diisi nama/inisial Kurator Manusia bila status menjadi 'verified'

# === BAGIAN D: TATA KELOLA & AKSES ===
data_origin: public_source           # public_source | self_registration | institutional_contribution
access_level: public                 # public | submitted | restricted | confidential
publication_status: draft            # draft | review | published
created_by: "muse.ai"
created_at: "2026-12-07T00:00:00Z"
updated_at: "2026-12-07T00:00:00Z"
---

# {{title}}

## Deskripsi Produk
<!-- Ringkasan faktual: jenis produk, merek, perusahaan, negara asal, pasar. Berdasarkan katalog/situs resmi. -->

## Bahan Kritis & Keterlacakan
* **Bahan Kritis:** ... (ID IN + titik kritisnya)
* **Fasilitas Produksi:** ... (ID FC)
* **Simpul Keterlacakan:** origin verification, ingredient breakdown, toll manufacturing assurance, halal cold chain.

## Status Halal Produk Ini
<!-- Peringatan (Aturan Disiplin 4): sertifikat di bawah HANYA berlaku untuk produk ini. Jangan menggeneralisasi ke produk lain dari perusahaan yang sama. -->
| Nomor Sertifikat | Penerbit | Berlaku Hingga | Status |
| :--- | :--- | :--- | :--- |
| `ID32110000123451024` | BPJPH | `2028-10-15` | `active` |

## Aspek Green & Youth
* **Green:** ...
* **Youth:** ...

## Bukti Rujukan
* `[EV-ID-000001]` — Katalog/Situs Resmi Perusahaan / Registri BPJPH, Tanggal Akses, Tautan.

## Riwayat Perubahan
* `2026-12-07`: Draf awal disusun oleh `muse.ai`, menunggu tinjauan kurator manusia.
