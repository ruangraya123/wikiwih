---
# === BAGIAN A: IDENTITAS PERUSAHAAN (Standar Skema ERE WIH) ===
id: "CO-ID-000001"
title: "Nama Perusahaan atau Koperasi Klaster Desa"
entity_type: company
domain: industri_halal_dan_rantai_nilai

legal_name: "PT Industri Makanan Nusantara"
trade_names:
  - "Nusantara Food"
country_code: ID
province: "Jawa Barat"
city: "Bandung"
address_public: "Kawasan Industri Sentra Pangan, Blok B2"

# === BAGIAN B: PERAN RANTAI NILAI & KLASIFIKASI GREEN-HALAL-YOUTH ===
industry_sectors:
  - food_beverage
value_chain_stage: "manufaktur_dan_maklon" # bahan_baku_desa | bahan_tambahan | manufaktur_dan_maklon | pengemasan_logistik | distribusi_ekspor
business_roles:                             # Non-exclusive roles (boleh lebih dari satu)
  - manufacturer
  - exporter
business_scale: "medium"                    # micro | small | medium | large
year_established: 2018
website: "https://example.co.id"
public_contact: "contact@example.co.id"

green_attributes:
  - "agroforestri_bebas_deforestasi"
  - "kemasan_biodegradable"
youth_attributes:
  - "wirausaha_muda"
export_readiness: "ready_mra_bpjph"         # ready_mra_bpjph | developing | domestic_only | unknown

# === BAGIAN C: RELASI ENTITAS (Isi hanya jika ada bukti EV) ===
brands:
  - "BR-ID-000001"
facilities:
  - "FC-ID-000001"
products:
  - "PR-ID-000001"
certification_records:                      # WAJIB dicatat terpisah dari status verifikasi perusahaan
  - "CE-ID-000001"
organization_memberships:
  - "OR-ID-000001"

# === BAGIAN D: BUKTI & VERIFIKASI ===
data_origin: public_source                  # public_source | self_registration | institutional_contribution
verification_status: unverified             # verified | self_declared | secondary_source | unverified | disputed | outdated
verification_date: ""
verification_sources:
  - "EV-ID-000001"
verified_by: ""                             # Diisi nama/inisial Kurator Manusia

# === BAGIAN E: TATA KELOLA & AKSES ===
access_level: public                        # public | submitted | restricted | confidential
publication_status: draft
created_at: "2026-12-07T00:00:00Z"
updated_at: "2026-12-07T00:00:00Z"
---

# {{title}}

## Profil Operasional
<!-- Ringkasan aktivitas bisnis berdasarkan situs resmi atau dokumen pendaftaran mandiri. -->

## Posisi dalam Rantai Nilai F&B & Keterlacakan
* **Peran Utama:** ...
* **Keterhubungan Hulu/Desa:** ... (misal: bermitra dengan klaster petani desa mana, catat ID bukti)
* **Kapasitas Maklon / Ekspor:** ... (catat hanya data publik; data kapasitas sensitif tetap berstatus confidential)

## Catatan Sertifikasi Halal (Per Produk / Fasilitas)
<!-- Peringatan: Jangan menggeneralisasi satu sertifikat ke seluruh produk perusahaan. -->
| ID Sertifikat | Nomor Registrasi | Lingkup Produk/Fasilitas | Penerbit | Berlaku Hingga | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `CE-ID-000001` | `...` | `PR-ID-000001` | BPJPH | `YYYY-MM-DD` | `active` |

## Aspek Green, Halal, dan Youth
* **Green (*Sustainability*):** ...
* **Youth & Inovasi:** ...

## Bukti Rujukan
* `[EV-ID-000001]` — Sumber Resmi Perusahaan / Registri Publik, Tanggal Akses, Tautan.

## Riwayat Perubahan
* `2026-12-07`: Profil diinput oleh `muse.ai`, menunggu tinjauan kurator manusia.
