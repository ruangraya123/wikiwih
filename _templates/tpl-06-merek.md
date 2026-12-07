---
# === BAGIAN A: IDENTITAS MEREK ===
id: "BR-ID-000001"
title: "Nama Merek Dagang"
entity_type: brand
domain: industri_halal_dan_rantai_nilai

company_id: "CO-ID-000001"   # Perusahaan pemilik merek
brand_category: "food_beverage" # food_beverage | cosmetics | pharmaceutical | fashion | other
markets:
  - ID
website: "https://example.co.id/brand"

# === BAGIAN B: PRODUK DI BAWAH MEREK INI ===
product_ids:
  - "PR-ID-000001"

# === BAGIAN C: BUKTI & VERIFIKASI ===
evidence_ids:
  - "EV-ID-000001"
evidence_quality: primary_entity   # primary_official | primary_entity | institutional | secondary_source
verification_status: unverified     # verified | self_declared | secondary_source | unverified | disputed | outdated
verified_by: ""
verification_date: ""

# === BAGIAN D: TATA KELOLA & AKSES ===
access_level: public                # public | submitted | restricted | confidential
publication_status: draft           # draft | review | published
created_by: "muse.ai"
created_at: "2026-12-07T00:00:00Z"
updated_at: "2026-12-07T00:00:00Z"
---

# {{title}}

## Profil Merek
<!-- Ringkasan faktual: pemilik merek, kategori, pasar tempat dipasarkan. Berdasarkan situs resmi atau katalog perusahaan. -->

## Produk di Bawah Merek Ini
| ID Produk | Nama Produk | Status Halal (per produk) |
| :--- | :--- | :--- |
| `PR-ID-000001` | `...` | Lihat entri PR + nomor CE masing-masing |

## Peringatan (Aturan Disiplin 3)
<!-- DILARANG menyimpulkan produk halal hanya dari nama merek, logo, atau kemasan tanpa nomor sertifikat resmi. Status halal SELALU per produk (PR) dengan nomor CE-nya sendiri, bukan per merek. -->

## Bukti Rujukan
* `[EV-ID-000001]` — Situs/Katalog Resmi Perusahaan, Tanggal Akses, Tautan.

## Riwayat Perubahan
* `2026-12-07`: Draf awal disusun oleh `muse.ai`, menunggu tinjauan kurator manusia.
