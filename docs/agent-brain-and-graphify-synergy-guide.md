---
title: "Sinergi agent-brain & graphify"
description: "SOP memori makro + AST mikro."
category: "⚡ 3. AI Tooling, Context Efficiency & Developer Workflow"
tags: [agent-brain, graphify, memori]
status: active
updated: 2026-12-02
---

# 🧠🕸️ Panduan Sinergi: agent-brain & graphify

Dokumen ini menjelaskan integrasi sinergi antara **`agent-brain`** (Penyimpanan Memori & Strategi Lintas Repositori) dan **`graphify`** (Knowledge Graph & Analisis AST Kode Lokal) untuk seluruh AI Agent di lingkungan kerja ini.

---

## 🎯 Mengapa Keduanya Diperlukan Bersama?

* **`agent-brain` (The Strategist & Long-Term Memory):**
  Menjawab pertanyaan tingkat makro / lintas sistem:
  - *"Apa saja proyek di komputer ini?"*
  - *"Mengapa kita memilih Cloudflare Workers daripada Telegram?"*
  - *"Port berapa saja yang sudah dipesan agar tidak bentrok?"*
  - *"Apa yang telah kita capai pada sesi sebelumnya?"*

* **`graphify` (The Code Cartographer & Deep Explorer):**
  Menjawab pertanyaan tingkat mikro / per-repositori:
  - *"Fungsi mana yang memanggil fungsi X?"*
  - *"Bagaimana alur dependency dari file index ke worker?"*
  - *"Tampilkan subgraph relasi antar modul tanpa membaca ribuan baris kode secara mentah."*

---

## 🔄 Siklus Alur Kerja Sinergis (The Synergy Lifecycle)

1. **Phase 1: Orientasi Konteks Makro (`agent-brain`)**
   Agent membuka `agent-brain/README.md` dan dokumen terkait di `agent-brain/docs/` untuk memahami batasan, aturan port (`docs/system-environment-and-ports.md`), dan riwayat pekerjaan. Jika terdapat item pekerjaan yang belum selesai (`- [ ]`), Agent wajib meminta konfirmasi ke user apakah ingin dilanjutkan atau diarsip.

2. **Phase 2: Eksplorasi Kode Mikro (`graphify`)**
   - **Auto-Init:** Jika `graphify-out/graph.json` belum ada di repositori target, jalankan `graphify .` (0 token API cost, AST engine).
   - Agent menanyakan arsitektur kode secara terfokus:
     ```bash
     graphify query "<pertanyaan arsitektur atau alur kode>"
     graphify explain "<nama fungsi / konsep>"
     graphify path "<modul_A>" "<modul_B>"
     ```
   - Membaca `graphify-out/wiki/index.md` untuk menjelajahi struktur kode dengan hemat token.

3. **Phase 3: Eksekusi & Pembaruan Kode**
   Agent memodifikasi atau membangun fitur pada repositori yang bersangkutan.

4. **Phase 4: Sinkronisasi Graph Lokal (`graphify`)**
   Setelah kode dimodifikasi, perbarui graf AST pada folder repositori proyek:
   ```bash
   graphify update . # pastikan Cwd berada di dalam folder proyek spesifik
   # ATAU
   graphify update /path/to/project
   ```
   ⚠️ **PANTANGAN MUTLAK:** DILARANG KERAS menjalankan `graphify .` atau `graphify update .` di root `$HOME` (`/home/cuker`). Menjalankan graphify di `$HOME` memicu memory leak gigabytes dan scan ribuan file non-kode/cache.

5. **Phase 5: Pencatatan Memori Permanen & Auto-Archival (`agent-brain`)**
   Agent menyajikan laporan format standar *"Ready for Review"* (What Changed, Proof of Work, One-liner verification) ke USER. Semua tugas baru/aktif tetap berstatus `- [ ]` sampai divalidasi langsung oleh USER. Setelah divalidasi dan diubah ke `[x]`, sistem (`brain`) secara otomatis mengarsipkan tugas selesai terdahulu ke `docs/history/completed-milestones-archive.md` dan HANYA menyisakan 2 catatan pekerjaan selesai terakhir di `README.md`. Gunakan utilitas CLI `brain` (`brain status`, `brain task`, `brain archive`, `brain session`, dan `brain push "<msg>"`) untuk sinkronisasi otomatis ke repositori `alwiihsan50-lgtm/agent-brain`.

---

## 🛡️ Best Practices & Git Management
- `graphify-out/` dan `.graphify_*` secara global telah di-ignore melalui `~/.gitignore_global` sehingga tidak akan mencemari commit kode aplikasi.
- **Root `$HOME` Guardrail:** Root home directory dilindungi permanen oleh `~/.graphifyignore` untuk membatasi ruang lingkup scan graphify hanya pada proyek-proyek spesifik.
- `agent-brain/README.md` dijaga ringkas (<100 baris) melalui kebijakan auto-archival (hanya menyimpan 2 riwayat task selesai terakhir) agar fase Booting AI Agent selalu cepat dan hemat token.
- ⚠️ **Jebakan nomor `brain task done`:** indeks pada `brain task done <id>` hanya menghitung tugas **belum dicentang** (`- [ ]`), berbeda dengan nomor tampilan `brain task list` (yang menghitung semua tugas). Auto-archival seusai `task done` juga menggeser nomor. Selalu jalankan `brain task list` segar, hitung ulang posisi di antara tugas `- [ ]` saja, dan **verifikasi judul tugas pada output** sebelum menganggap benar. (27 Nov 2026: dua kali salah centang tugas bot karena memakai nomor tampilan list.)
