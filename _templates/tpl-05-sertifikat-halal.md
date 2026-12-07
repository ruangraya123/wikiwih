---
# === BAGIAN A: IDENTITAS SERTIFIKAT (WAJIB Human-in-the-Loop) ===
id: "CE-ID-000001"
title: "Ketetapan Halal Produk Kopi Olahan"
entity_type: certificate
domain: proses_halal_dan_keterlacakan

certificate_number: "ID32110000123451024" # Nomor registrasi resmi BPJPH — wajib ada, jangan ditebak
issuer: "BPJPH"                            # BPJPH menerbitkan; LPH hanya mengaudit
holder_entity_id: "CO-ID-000001"           # Pemilik sertifikat: perusahaan / fasilitas
holder_entity_type: "company"              # company | facility
scope_type: "product"                      # product | facility | service
scope_entity_ids:                          # Lingkup PERSIS yang disertifikasi — jangan diperluas
  - "PR-ID-000001"

issue_date: "2024-10-15"
expiry_date: "2028-10-15"
certificate_status: active                 # active | expired | revoked | suspended | not_found | unknown
jurisdiction: ID

# === BAGIAN B: SUMBER & PEMERIKSAAN BERKALA ===
source_url: "https://bpjph.halal.go.id"
source_document: "Daftar Registri Sertifikasi Halal Resmi"
last_checked: "2026-11-20"                 # Tanggal terakhir nomor ini dicocokkan ke registri

# === BAGIAN C: BUKTI & VERIFIKASI (CE WAJIB dicek kurator manusia) ===
evidence_ids:
  - "EV-ID-000001"
evidence_quality: primary_official         # primary_official | primary_entity | institutional | secondary_source
verification_status: unverified            # Ubah ke 'verified' HANYA oleh Kurator Manusia — CE adalah klaim bernilai hukum
verified_by: ""
verification_date: ""

# === BAGIAN D: TATA KELOLA & AKSES ===
access_level: public                        # public | submitted | restricted | confidential
publication_status: draft                  # draft | review | published
created_by: "muse.ai"
created_at: "2026-12-07T00:00:00Z"
updated_at: "2026-12-07T00:00:00Z"
---

# {{title}}

## Ringkasan Netral
<!-- muse.ai: 1-2 paragraf faktual: siapa pemegang, lingkup apa, diterbitkan kapan, berlaku sampai kapan. Tanpa opini. -->

## Detail Sertifikat
| Kolom | Isi |
| :--- | :--- |
| Nomor Registrasi | `ID32110000123451024` |
| Penerbit | BPJPH |
| Pemegang | `CO-ID-000001` |
| Lingkup | `PR-ID-000001` |
| Berlaku Hingga | `2028-10-15` |
| Status | `active` |

## Peringatan Lingkup (Aturan Disiplin 4)
<!-- Sertifikat ini HANYA berlaku untuk entitas pada scope_entity_ids di atas. DILARANG menggeneralisasi ke produk lain dari perusahaan yang sama, dan DILARANG menyimpulkan produk halal hanya dari merek/kemasan tanpa nomor sertifikat resmi. -->

## Pemeriksaan Berkala
<!-- Tandai di sini bila expiry_date mendekati (< 90 hari) atau bila registri BPJPH mengubah statusnya. Langkah 9 SOP: pemantauan berkala wajib. -->

## Daftar Bukti & Rujukan Primer
* `[EV-ID-000001]` — Registri BPJPH, Tanggal Akses, Tautan.

## Riwayat Perubahan
* `2026-12-07`: Draf awal disusun oleh `muse.ai`, menunggu tinjauan kurator manusia.
