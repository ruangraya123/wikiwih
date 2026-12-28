---
# === BAGIAN A: IDENTITAS ARTIKEL PANDUAN PROSES (Knowledge Base) ===
# Artikel panduan adalah entri knowledge base, BUKAN entitas ERE.
# Jangan memberinya ID RG/CO/IN/CE/OR/EV. ID memakai kode KB
# (knowledge base); nomor diusulkan agen, kurator menetapkan final.
id: "KB-ID-000001"
title: "Nama Panduan Proses"
entity_type: process_guide
domain: proses_halal_dan_keterlacakan
related_domains: []

# === BAGIAN B: KETERLACAKAN & RISIKO KEHALALAN ===
traceability_checkpoints:
  - origin_verification
  - ingredient_breakdown
  - toll_manufacturing_assurance
  - halal_cold_chain_integrity
related_regulation_ids: []          # ID RG yang menjadi dasar panduan
related_certificate_ids: []         # ID CE yang relevan; jangan menggeneralisasi satu sertifikat ke produk lain
related_company_ids: []             # ID CO yang relevan; isi hanya bila ada bukti EV
related_ingredient_ids: []          # ID IN bahan kritis yang dibahas panduan

# === BAGIAN C: BUKTI & VERIFIKASI ===
evidence_ids:
  - "EV-ID-000001"
evidence_quality: primary_official  # primary_official | primary_entity | institutional | secondary_source | informal
curation_status: draft               # draft | curated (KB terkurasi tim GKJP; verified hanya untuk listing perusahaan/UMKM)
curated_by: ""                      # diisi "Tim Gerakan Konsumen Jadi Produsen (GKJP)" saat merged/live

# === BAGIAN D: TATA KELOLA & AKSES ===
access_level: public                # public | submitted | restricted | confidential
publication_status: draft           # draft | review | published
created_by: "muse.ai"
created_at: "2026-12-14T00:00:00Z"
updated_at: "2026-12-14T00:00:00Z"
---

# {{title}}

## Ringkasan Netral
<!-- 1-2 paragraf faktual: proses apa yang dipandu, untuk siapa, dan hasil akhirnya. -->

## Ruang Lingkup dan Prasyarat
<!-- Siapa yang memakai panduan ini, skala usaha apa, dan dokumen/izin apa yang harus ada sebelum mulai. -->

## Langkah-langkah
<!-- Urutan langkah yang bisa diaudit. Setiap langkah yang mengklaim kewajiban hukum harus merujuk ID RG/EV-nya. -->

## Titik Kritis dan Risiko Kehalalan
<!-- Petakan ke empat simpul keterlacakan: origin verification, ingredient breakdown, toll manufacturing assurance, halal cold chain integrity. -->

## Bukti & Rujukan Primer
* `[EV-ID-000001]` — Nama Dokumen, Penerbit, Tanggal Akses, Tautan.

## Batasan dan Hal yang Belum Diketahui
<!-- Pisahkan fakta terverifikasi, klaim mandiri, analisis, dan yang belum diketahui (Aturan Disiplin 6). Panduan ini bukan fatwa dan bukan penentu kehalalan. -->

## Riwayat Perubahan
* `2026-12-14`: Draf awal disusun oleh `muse.ai`, menunggu tinjauan kurator manusia.
