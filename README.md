# Agent Brain — Central Context & Workspace

Vault memori terpusat ala **Obsidian** untuk PC ini: markdown polos + link + metadata, mudah dibaca/ditulis oleh LLM & harness apa pun.

> 🔒 Aturan inti (kecil & permanen) ada di [`AGENTS.md`](AGENTS.md). Perubahan protokol hanya atas instruksi eksplisit USER.

## 📌 Status Sistem & Layanan (ringkas — detail ada di dokumen terkait)

| Layanan | Port / Endpoint | Status | Catatan |
| :--- | :--- | :--- | :--- |
| **Sistem Workstation** | `—` | 🟢 100% Linux | Windows dihapus 3 Des 2026; `/` 238G, free ±150G · [migrasi](docs/windows-removal-linux-only-migration.md) |
| **STB Web Remote Hub** | `8080` / `100.122.66.85:8080` | 🟢 Live | 3-Tab Hub Remote+Apps+Settings, filter ad 167k domain, HDMI 1080p |
| **MT5 Dual Container** | `3000` (Acc1) / `3006` (Acc2) | 🟢 Live | Acc1 Cent `443003218` bot STOPPED; Acc2 `463880423` 3 bot running (saldo Rp 74,1+ jt) |
| **Web Push Hub** | `mt5-push-backend.alwiihsan50.workers.dev` | 🟢 Live | Notifikasi push universal 24/7 (CF Workers + KV) |
| **Cloudflare Manager & DNS** | `abbas.my.id`, `lpkpmentari.id` | 🟢 Full Access | 2 zona aktif, Zero Trust OTP |
| **TailShare** | `40506` / `share.abbas.my.id` | 🟢 Running | Transfer multi-network + sync `Data/tailshare`; versi Clean `40507` |
| **Antigravity Direct Hub** | `40508` / `reply.abbas.my.id` | 🟢 Live | Webhook direct 0% quota |
| **Arsip IMO 2025** | `arsip.abbas.my.id` | 🟢 Live | Presensi 100% Cloudflare; PC hanya utk generate Excel |
| **Marketing Agents** | `/media/cuker/Data/marketing agent` | 🟢 Aktif | `fbagent/` (FB Marketplace) & `ttagent/` (TikTok Suite) |
| **MoneyPrinterTurbo & Kling** | `8095` / `8501` / CLI | 🟢 Running | Pabrik video AI + AGY Bridge `5050` |
| **Token-Efficiency Suite** | `~/.local/bin` & MCP | ⚡ Core | `web2md`, `tokcut`, `sqlite-utils`, `mcp-server-sqlite` |
| **Brain CLI & Memory** | `~/.local/bin/brain` | ⚡ Core | `status`, `health`, `task`, `session`, `review`, `push` |
| **Agent Notification** | `agent-notify` / Hook | 🔔 Always-On | Tugas selesai → notif iPhone + `notify-send` |
| **XAU Backtest Toolkit** | `xau-backtest` | ⚡ Engine | Backtest M5 <200ms, 50k bar, sweep + Plotly |
| **PNPM Global Store** | `~/.local/share/pnpm/store/v11` | 🟢 Aktif | Virtual store shared |
| **AI Browser Suite** | `~/.ai-browser-tools` & MCP | 🟢 Terpasang | `@playwright/mcp`, `crawl4ai`, `browser-use` |
| **SIMPKK Keep-Alive** | `simpkk-keepalive.alwiihsan50.workers.dev` | 🟢 Live | Cron 24/7 jaga Supabase tetap aktif |
| **9Router & Headroom** | `20128` & `8787` | 🟢 Live | AI routing gateway + AST compression |
| **AGY OpenAI Bridge** | `5050` | 🟢 Running | 16 model lokal (Gemini/Claude/Opus/GPT-OSS) |
| **Torrent PC Suite** | `6801` RPC / `6888` UI | 🟢 Live | Sentralisasi torrent PC-only (Tailscale) |
| **MT5 MCP Server** | `mcp-mt5` / `mcp_config.json` | 🟢 Terpasang | MT5 ↔ AI: cek akun, posisi, analisa, emergency close |
| **Vibe-Trading AI** | `8899` | 🟢 Live | Quant workspace HKUDS (306 funcs, React UI) |
| **Cafe Ruang Tunggu POS** | `cafe-ruang-tunggu.vercel.app` | 🟢 Live | Web 1.23.0 post-launch; PWA + APK + push · [doc](docs/cafe-ruang-tunggu-project.md) |

> Riwayat panjang tiap proyek sengaja TIDAK disimpan di sini — buka langsung dokumen terkait via `INDEX.md`.

## 📚 Navigasi Cepat
- 📑 [`INDEX.md`](INDEX.md) — indeks seluruh dokumen per kategori (MOC)
- 🧾 [`TASKS.md`](TASKS.md) — daftar tugas aktif & kriteria selesai
- 📝 [`ACTIVE_SESSION.md`](ACTIVE_SESSION.md) — sesi / handoff yang sedang berjalan
- 🅿️ [Tugas Disisihkan (Parked)](docs/parked-tasks.md) · 📜 [Arsip Milestone](docs/history/completed-milestones-archive.md)

---

**Last Updated By:** AI Agent
**Last Updated At:** 2026-12-03 00:21 WIB