---
# === BAGIAN A: IDENTITAS FASILITAS ===
id: "FC-ID-000001"
title: "Nama Pabrik / Rumah Potong Hewan / Gudang"
entity_type: facility
domain: industri_halal_dan_rantai_nilai

company_id: "CO-ID-000001"   # Perusahaan operator fasilitas
facility_type: "factory"      # factory | slaughterhouse | warehouse | kitchen | cold_storage | packaging_plant
country_code: ID
province: "Jawa Barat"
city: "Bandung"
address_public: "Kawasan Industri Sentra Pangan, Blok B2"

# === BAGIAN B: OPERASI & KETERLACAKAN ===
product_ids:                  # Produk yang dibuat/disimpan di fasilitas ini
  - "PR-ID-000001"
traceability_checkpoints:
  - halal_cold_chain_integrity  # origin_verification | ingredient_breakdown | toll_manufacturing_assurance | halal_cold_chain_integrity
certificate_ids:                # Sertifikat yang mencakup fasilitas INI (bukan produknya saja)
  - "CE-ID-000001"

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

## Profil Fasilitas
<!-- Ringkasan faktual: jenis fasilitas, operator, lokasi, kapasitas publik bila tersedia. Berdasarkan situs resmi atau dokumen pendaftaran. -->

## Operasi & Rantai Dingin Halal
* **Produk yang Diproses/Disimpan:** ... (ID PR)
* **Simpul Keterlacakan:** ... (asal bahan, pemisahan jalur halal/non-halal, rantai dingin)
* **Risiko Kontaminasi Silang:** ... (catat hanya bila ada bukti EV)

## Sertifikat yang Mencakup Fasilitas Ini
<!-- Peringatan: sertifikat produk TIDAK otomatis mencakup fasilitasnya, dan sebaliknya. Catat nomor CE yang lingkupnya (scope) memang fasilitas ini. -->
| Nomor Sertifikat | Lingkup | Penerbit | Berlaku Hingga | Status |
| :--- | :--- | :--- | :--- | :--- |
| `...` | `FC-ID-000001` | BPJPH | `YYYY-MM-DD` | `active` |

## Bukti Rujukan
* `[EV-ID-000001]` — Situs Resmi Perusahaan / Dokumen Pendaftaran, Tanggal Akses, Tautan.

## Riwayat Perubahan
* `2026-12-07`: Draf awal disusun oleh `muse.ai`, menunggu tinjauan kurator manusia.
