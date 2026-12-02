# 🧠 Agent Brain — Protocol Ringkas (Rev 2, Obsidian-style Vault)

> Vault memori terpusat untuk PC ini, ala **Obsidian**: markdown polos + link + metadata (frontmatter).
> Dapat dibaca & ditulis oleh **LLM/harness apa pun** (Claude, Gemini, GPT, DeepSeek, OpenCode, Cursor, Aider, dll.)
> tanpa tooling khusus.

## ⚠️ Aturan Inti (Immutable — hanya USER yang boleh mengubah)
1. **No Auto-Completion** — DILARANG menandai tugas `[ ]` → `[x]` / `done` tanpa konfirmasi eksplisit USER.
2. **Freshness** — saat fakta sistem berubah, perbarui dokumen relevan + frontmatter `status`/`updated`.
3. **Boot Ringkas** — baca file ini + [`INDEX.md`](INDEX.md). Dokumen lain dimuat **on-demand sesuai topik tugas**.
4. **Secret** — token/API key produksi → Infisical (env dev+prod). Non-produksi cukup dicatat di satu tempat.

## 📂 Struktur Vault
- [`README.md`](README.md) — landing: status sistem ringkas (1 baris/layanan) + navigasi cepat.
- [`INDEX.md`](INDEX.md) — daftar seluruh dokumen per kategori (MOC), **auto-generated** oleh `brain index` dari frontmatter.
- [`TASKS.md`](TASKS.md) — daftar tugas aktif (checklist + kriteria selesai).
- [`ACTIVE_SESSION.md`](ACTIVE_SESSION.md) — handoff sesi antar agent; reset ke IDLE setelah validasi USER.
- `docs/*.md` — knowledge teknis (dekati via indeks, **jangan** baca semua sekaligus). Setiap dokumen memakai **frontmatter YAML** (`title`, `description`, `category`, `tags`, `status` `active|stale|archived`, `updated`).

## 🚀 Alur Kerja
1. **Mulai sesi:** baca `README.md` → `INDEX.md` → muat dokumen yang relevan dengan tugas (2 file, bukan 12).
2. **Ada tugas `- [ ]` di TASKS.md?** Tanyakan USER: mau dilanjutkan sekarang, atau sudah divalidasi tuntas (baru boleh `[x]`).
3. **Selesai bekerja:** laporkan sesuai tier di bawah → tunggu konfirmasi USER sebelum `brain task done --confirm-user`.

## 📋 Laporan Hasil (2 Tier)
- **Penuh** (mengubah kode/produksi/data): What Changed · Proof of Work · One-liner Verification · Call-to-Action.
- **Ringkas** (tugas administratif / cek status / update doc): 1–3 baris + lokasi perubahan.

## 🛠️ Tooling (Opsional — bukan syarat protokol)
- `brain` CLI — `status`, `health`, `task`, `session`, `review`, `index`, `push` (membaca/menulis dokumen markdown polos). `brain index` meregenerasi `INDEX.md` dari frontmatter — jalankan setiap kali metadata dokumen berubah.
- `graphify` — navigasi AST & sinkronisasi knowledge graph (kode).
- `web2md` / `tokcut` — hemat token saat browsing/eksekusi.

> Markdown polos + tool standar (grep, git, editor apa pun) tetap sah tanpa alat di atas.

## 🔒 Kebijakan Operasional Inti
- **Torrent:** HANYA di PC Workstation → `/media/cuker/Data/Downloads/` (dilarang di STB / server). Detail: [`docs/torrent-download-centralization-policy.md`](docs/torrent-download-centralization-policy.md).
- **Browser automation suite:** env terpusat `/home/cuker/.ai-browser-tools`. Detail: [`docs/ai-browser-automation-tools.md`](docs/ai-browser-automation-tools.md).

## 📜 Riwayat
- **Rev 3 (3 Des 2026):** Fase A metadata — seluruh `docs/*.md` diberi frontmatter YAML; `brain index` meregenerasi `INDEX.md`; `docs/README.md` pensiun jadi pointer.
- **Rev 2 (3 Des 2026):** penyederhanaan atas instruksi USER — boot 2 file, tugas → `TASKS.md`, laporan 2 tier, tooling opsional.
- **Rev 1:** protokol lengkap sebelumnya (immutability ganda, wajib baca 12 docs, report 4 bagian untuk semua) — tersimpan di git history.