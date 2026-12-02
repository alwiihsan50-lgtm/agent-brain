---
title: "LPKP Mentari Ecosystem"
description: "Portal lpkpmentari.id, kursus online, Supabase."
category: "🏢 4. Ekosistem Platform Web Lembaga & Database"
tags: [lpkp, supabase, portal]
status: active
updated: 2026-12-02
---

# 🏢 Ekosistem Digital LPKP Mentari

Dokumen ini memuat arsitektur lengkap, pemetaan repositori, basis data, alur bisnis, dan integrasi Dual-Engine Protocol untuk seluruh platform digital **LPKP Mentari** (`github.com/lpkpmentaribussiness`).

---

## 🏛️ 1. Profil & Legalitas Lembaga

- **Nama Resmi:** Lembaga Kursus dan Pelatihan Kerja LPKP Mentari
- **Tahun Berdiri:** 2001
- **Legalitas & Akreditasi:**
  - **NPSN:** `K5666768`
  - **VIN (Kemnaker):** `1911127401` ([Kemnaker Skillhub](https://skillhub.kemnaker.go.id/mitra/temukan-mitra/lpk-profesional-mentari-3e4fe682-88cd-420a-8189-42c79b624e51/program?catalogue=99b95362-da3e-4cd5-894c-a91354d25e57))
  - **Akreditasi:** Terakreditasi B (BAN-PNF 2017) ([BAN-PDM](https://ban-pdm.id/satuanpendidikan/K5666768))
- **Alamat Lembaga:** Jl. Kutilang No. 5, Lingkungan 06, Kelurahan Bulian, Kecamatan Bajenis, Kota Tebing Tinggi, Sumatera Utara
- **Kontak & CS:** `0813-7000-7002` (`https://wa.me/6281370007002`) / `lpkp.mentari@gmail.com`

---

## 🌐 2. Repositori Utama & Peran Platform

| Nama Proyek | Direktori Lokal | Remote GitHub | Tech Stack & DNS | Keterangan / Peran |
| :--- | :--- | :--- | :--- | :--- |
| **Web 1: LPKPMentariWebsite** | `/media/cuker/Data/Projects/LPKPMentariWebsite` | `lpkpmentaribussiness/LPKPMentariWebsite` (Private) | Astro 7 + TS + Vercel (DNS: Cloudflare `76.76.21.21`) | Website profil resmi (`lpkpmentari.id`), legalitas, galeri prestasi, tab Pendidikan Kursus (Program 1 Tahun & Asrama), & tab Pelatihan Vokasi (11 program kejuruan). |
| **Web 2: MentariOnlineCourse** | `/media/cuker/Data/Projects/MentariOnlineCourse` | `lpkpmentaribussiness/MentariOnlineCourse` (Private) | Next.js 16 + React 19 + Tailwind 4 + Supabase | Platform LMS daring, pemutar video, upload 6 ujian, grading instruktur, & verifikasi sertifikat digital. |
| **CompAcc** | `/media/cuker/Data/Projects/CompAcc` | `lpkpmentaribussiness/CompAcc` (Private) | Vite + React + TypeScript + Supabase | Platform aplikasi komputer akuntansi Mentari. |
| **MentariAcc** | `/media/cuker/Data/Projects/MentariAcc` | `lpkpmentaribussiness/MentariAcc` (Private) | Vite + React + Supabase | Aplikasi manajemen keuangan & akuntansi internal. |
| **LMS & Shop Legacy** | Hostinger hPanel | - | PHP 8.4 / LiteSpeed (`153.92.9.143`) | Subdomain `lms.lpkpmentari.id` & `marketplace.lpkpmentari.id` (routed via Cloudflare DNS-Only). |

---

## 📚 3. Katalog Program Pelatihan

### A. Program Unggulan: Profesional 1 Tahun Komputer (Luring Terpadu)
* **Fasilitas Spesial:** Disediakan **Tempat Tinggal (Asrama)** dan **Makan 3x Sehari** secara gratis untuk peserta pelatihan.
* **Target Output:** Tenaga ahli vokasi siap kerja industri dan kemandirian wirausaha digital dengan portofolio teruji.
* **5 Klaster Kompetensi Vokasi:**
  1. **Dasar Komputer dan Sistem Operasi:** Hardware & Software (CPU, RAM, Storage), Sistem Operasi GUI & Text/CLI (Manajemen File), Sistem Jaringan Dasar (LAN/WAN).
  2. **Aplikasi Perkantoran:** Microsoft Word, Microsoft Excel, Microsoft PowerPoint.
  3. **Desain Grafis & Multimedia:** CorelDraw, Adobe Photoshop, Multimedia & Konten Kreator.
  4. **Pemrograman dan Pengembangan Web:** Logika Program Dasar, Pemrograman Web & Mobile (HTML, CSS, JavaScript).
  5. **Keahlian Wirausaha & Portofolio:** Digital Marketing (Pemasaran Online & Media Sosial), Komputer Akuntansi (MYOB / Accurate), Praktek Kerja Lapangan (PKL di dunia usaha & portofolio karya).

### B. Program Pelatihan Vokasi Lembaga (11 Program Kejuruan Resmi)
1. **Komputer Office:** Keterampilan aplikasi perkantoran (Word, Excel, PowerPoint) untuk administrasi kerja.
2. **Teknisi Akuntansi:** Pencatatan dan pembukuan terkomputerisasi sistem MYOB & Accurate untuk laporan keuangan.
3. **Tata Boga:** Pengolahan kuliner komersial dan wirausaha makanan mandiri.
4. **Menjahit:** Pembuatan pola pakaian, teknik menjahit busana, dan produksi garmen siap pakai.
5. **Salon Rias Kecantikan:** Tata rias wajah, perawatan kecantikan kulit, dan penataan rambut profesional.
6. **Pengelasan:** Teknik las listrik/SMAW, keselamatan kerja bengkel, dan fabrikasi logam.
7. **Teknisi Komputer:** Perawatan, perakitan perangkat keras (hardware), instalasi sistem operasi, dan troubleshooting.
8. **Teknisi Hand Phone:** Perbaikan hardware smartphone, penggantian komponen, flashing firmware, dan servis hp.
9. **Teknisi Jaringan:** Instalasi, konfigurasi jaringan komputer LAN/WLAN, routing, dan infrastruktur konektivitas.
10. **Web Desain:** Perancangan tampilan website responsif, antarmuka UX/UI modern, dan dasar web coding.
11. **Desain Grafis:** Komunikasi visual, manipulasi grafis vektor dan bitmap (CorelDraw & Photoshop) untuk promosi digital.

### C. Paket Kursus Online Bersertifikat (Web 2 - Daring / LMS)
1. **Microsoft Office Dasar (Rp 500.000):** 18 materi video fondasi + 6 ujian praktik Word, Excel, PowerPoint + sertifikat resmi.
2. **Microsoft Office Lanjutan (Rp 500.000):** 18 materi video tingkat lanjut + 6 ujian praktik Word, Excel, PowerPoint + sertifikat resmi.
3. **Paket Photoshop dan Corel Draw (Rp 900.000):** 24x pertemuan @ 2 jam (120 menit), desain grafis profesional, manipulasi foto & vektor, sertifikat resmi.
4. **Paket RPL / Web Desain Dasar (Rp 900.000):** 24x pertemuan @ 2 jam (120 menit), dasar web coding, HTML, CSS, JavaScript, layout responsif, sertifikat resmi.
5. **Paket RPL / Web Desain Terampil (Rp 900.000):** 24x pertemuan @ 2 jam (120 menit), pengembangan web lanjutan, logika interaktif, pembuatan website siap publikasi, sertifikat resmi.
6. **Paket Komputer Akuntansi MYOB & Accurate (Rp 750.000):** 24x pertemuan @ 2 jam (120 menit), pembukuan digital, siklus akuntansi perusahaan dagang/jasa, laporan keuangan otomatis, sertifikat resmi.
7. **Paket TKJ / Teknik Komputer Jaringan (Rp 900.000):** 24x pertemuan @ 2 jam (120 menit), perakitan hardware PC, instalasi sistem operasi & troubleshooting, crimping kabel LAN, konfigurasi router MikroTik, sertifikat resmi.

---

## 🗄️ 4. Infrastruktur Database & Layanan Terhubung

- **Supabase Project:** `MentariOnlineCourse` (`zzfkzlvjqskyffmmierh`)
- **Tabel Utama:**
  - `profiles`: Akun pengguna dan pemisahan role (`participant`, `instructor`, `admin`).
  - `courses`: Master kursus online (`office-dasar`, `office-lanjutan`).
  - `lessons`: Modul video materi dan ujian per aplikasi.
  - `enrollments`: Pendaftaran kursus dan status verifikasi pembayaran.
  - `submissions`: File tugas & ujian praktik yang diupload siswa beserta nilai & catatan pengajar.
  - `certificates`: Metadata nomor sertifikat dan link dokumen verifikasi resmi.
- **Storage Buckets:** `materials`, `submissions`, `certificates`
- **Video Delivery:** Bunny Stream / Tus upload client.
- **Domain & DNS Routing (`lpkpmentari.id`):**
  - **Registrar:** Niagahoster / Hostinger (Valid s/d 11 Juni 2027)
  - **DNS Manager:** Cloudflare (`love.ns.cloudflare.com`, `ricardo.ns.cloudflare.com`)
  - **Apex (`@`) & `www`:** Vercel Edge (`76.76.21.21` & `cname.vercel-dns.com`, DNS-Only)
  - **Subdomain `lms` & `marketplace`:** Hostinger Shared Hosting (`153.92.9.143`, DNS-Only)

---

## 🔄 5. Standar Alur Kerja (Dual-Engine Protocol)

1. **AST Code Navigation:** Setiap repositori dilengkapi `graphify-out/` untuk penelusuran arsitektur kode instan tanpa membebani context token.
2. **Auto-Sync Git Hook:** File `.git/hooks/post-commit` terpasang di setiap repo untuk memicu `graphify update .` otomatis saat ada commit baru.
3. **Project Memory:** Setiap repo memiliki `AGENTS.md` yang memuat batasan teknis, routing, dan skrip validasi.
