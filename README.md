# Agent Brain - Central Context & Workspace

Repositori ini adalah sistem memori terpusat (*Shared Memory System*) dan tempat penyimpanan dokumentasi bersama untuk seluruh AI Agent lintas platform.

> 🔒 **ATURAN KEKEBALAN PROTOKOL (IMMUTABILITY CONSTRAINT):**
> Seluruh aturan arsitektur, batasan port (`40506`, `3000`, `8080`), dan sinergi `agent-brain` + `graphify` bersifat **PERMANEN**.
> Model AI Agent apa pun (Gemini, Claude, GPT, DeepSeek, Antigravity, dll.) **DILARANG KERAS** mengubah atau merusak protokol ini kecuali diminta secara spesifik oleh USER.
> ⚠️ **ATURAN MUTLAK PENYELESAIAN TUGAS & AUTO-ARCHIVAL:** Pekerjaan baru maupun lama yang belum selesai **DILARANG KERAS** dianggap selesai atau dicentang (`[x]`) sebelum mendapatkan konfirmasi langsung dan validasi dari USER. Tugas yang telah divalidasi selesai (`[x]`) secara otomatis diarsipkan ke `docs/history/completed-milestones-archive.md` dengan HANYA menyisakan 2 catatan pekerjaan terakhir yang telah selesai di `README.md`.

---

## 📌 Status Sistem & Lingkungan Aktif

| Layanan / Komponen | Port / Endpoint | Status | Deskripsi |
| :--- | :--- | :--- | :--- |
| **STB Web Remote Hub** | `Port 8080` / `100.122.66.85:8080` | 🟢 Live | Streamlined 3-Tab Hub: Remote, Apps (Official YouTube TV, TV Bro, Tailscale), Settings, Ad & Adult Filter 167k+ domains, HDMI 1080p. |
| **MT5 Dual Container & Autonomous Sentinel** | `Port 3000` (Acc 1) / `Port 3006` (Acc 2) | 🟢 Acc 1 & 2 Live | **Acc 1 (Port 3000):** Cent `443003218` (`Exness-MT5Real44`, Saldo `27.550.277 IDC` / `Rp 275.503 IDR`): **Terminal MT5 Online di Port 3000, Bot Dinonaktifkan (STOPPED) & Autostart Disabled sesuai instruksi User**. **Acc 2 (Port 3006):** IDR `463880423`: **3 Bot Running Paralel** (`bot.py`, `bot_dual_track.py`, `bot_reverse_martingale_crypto.py`). Saldo bersih: Rp 74,10+ Juta IDR. |
| **Web Push Hub** | `mt5-push-backend.alwiihsan50.workers.dev` | 🟢 Live | Hub notifikasi push universal 24/7 (Cloudflare Workers + KV). |
| **Cloudflare Manager & DNS** | `abbas.my.id` & `lpkpmentari.id` | 🟢 Full Access | Manajemen DNS terpusat 2 zona aktif (`abbas.my.id` & `lpkpmentari.id` Vercel/Hostinger), Zero Trust OTP `alwiihsan50@gmail.com`. |
| **TailShare (original)** | `Port 40506` / `share.abbas.my.id` | 🟢 Running | Multi-network high speed transfer (Wi-Fi Direct `192.168.100.67`, LAN Gigabit `192.168.10.239`, Tailscale, & Cloudflare) + Live sync Drive D (`/media/cuker/Data/tailshare`). |
| **TailShare Clean** | `Port 40507` | 🟢 Running | Minimal file-transfer-only version, same storage `/media/cuker/Data/tailshare`, no clipboard/WS/QR/electron. |
| **Antigravity Direct Hub** | `Port 40508` / `reply.abbas.my.id` | 🟢 Live (Tunnel) | Direct HTTP Webhook & Quick Reply Server (0% Quota, Zero Polling Loop). |
| **Arsip IMO 2025** | `arsip.abbas.my.id` | 🟢 Live (Cloudflare) | Web mandiri arsip presensi IMO 2025 (Bulan 1-4) 100% Cloudflare (Pages + D1 + KV), 24/7 uptime tanpa PC. PC workstation hanya digunakan saat generate file Excel resmi. |
| **Marketing Agents** | `/media/cuker/Data/marketing agent` | 🟢 Aktif | `fbagent/` (FB Marketplace, `mkt`) & `ttagent/` (TikTok Suite, `tt`). |
| **MoneyPrinterTurbo & Kling AI** | Port 8095 / 8501 / CLI | 🟢 Running | Pabrik video AI otomatis + AGY Bridge Port 5050 + CLI `kling-video` (Playwright Chromium 720p). |
| **Token-Efficiency Suite** | `~/.local/bin/` & MCP | ⚡ **Primary Workflow** | Standardisasi hemat token: `web2md` (Jina reader), `tokcut` (smart output truncator), `sqlite-utils`, & `mcp-server-sqlite`. |
| **Brain CLI & Memory Suite** | `brain` (`~/.local/bin/brain`) | ⚡ **Core Workflow** | CLI Helper terpusat: `brain status`, `brain health`, `brain task`, `brain session`, `brain review`, & `brain push`. |
| **Agent Notification Suite** | `agent-notify` / Hook | 🔔 **Always-On** | Notifikasi otomatis setiap tugas/prompt selesai: Push Web Cloudflare ke iPhone + Linux Desktop `notify-send`. |
| **XAU Backtest Toolkit** | `xau-backtest` / `backtest-gold` | ⚡ **Lightning Engine** | Toolkit backtest XAUUSD M5 super cepat (<200ms) berbasis binary cache 50k bar YTD 2026. Mendukung comparative sweeps, monthly breakdown, Plotly chart HTML, & 1:1 live bot simulation. |
| **PNPM Global Store** | `~/.local/share/pnpm/store/v11` | 🟢 Aktif | Standardisasi Node.js Package Manager: Shared disk space & hard-linked virtual store. |
| **AI Browser Suite** | `~/.ai-browser-tools` & MCP | 🟢 Terpasang | `@playwright/mcp` Server, `crawl4ai` Async Extractor, dan `browser-use` Agent. |
| **SIMPKK Keep-Alive** | `simpkk-keepalive.alwiihsan50.workers.dev` | 🟢 Live | Cloudflare Worker Cron 24/7 (09:00 WIB daily) menjaga Supabase SIMPKK-DIGITAL tetap aktif. |
| **9Router & Headroom** | `Port 20128` & `8787` | 🟢 Live | AI Routing Gateway + Headroom v0.37.0 Context Optimizer (Code-Aware AST Compression). |
| **AGY OpenAI Bridge** | `Port 5050` / `localhost:5050` | 🟢 Running | Local OpenAI-Compatible Bridge bertenaga `agy -p` (16 models: Gemini 3.8 Flash, Claude Sonnet 4.6, Opus, GPT-OSS) + integrasi 9Router prefix `agy/`. |
| **Torrent PC Suite** | `Port 6801` (RPC) & `6888` (Web UI) | 🟢 Live | Sentralisasi torrent eksklusif PC (`cari-film` / `pc-torrent` / Web App). Akses via Tailscale. |
| **MT5 MCP Server** | `mcp-mt5` / `mcp_config.json` | 🟢 Terpasang | Integrasi native MetaTrader 5 dengan Antigravity AI (`agy`): cek akun, posisi, analisa SMC M5, dan emergency close. |
| **Vibe-Trading AI Workspace** | `Port 8899` / `localhost:8899` | 🟢 Live (Systemd) | Quantitative financial research & multi-agent trading workspace (HKUDS): 306 QuantLib math functions, 478 Alpha Zoo, 29 data loaders, React 19 UI, terintegrasi AGY Bridge Port 5050. |
| **Cafe Ruang Tunggu POS** | `cafe-ruang-tunggu.vercel.app` | 🟢 Live | POS kafe + antrean + kelola menu owner; PWA + APK Android Capacitor (`com.ruangtunggu.cafe`) + push FCM/Web Push. Web live **1.22.5** (kelola menu 2 box: tandai-habis owner dihapus, Nonaktifkan+Hapus digabung jadi sheet pemilih; Stok dapur tetap, commit e33b501, SIAP REVIEW USER 29 Nov; chip tanggal konsisten semua tab, commit 1887d3d; chip Pesanan, commit 08536ee; fix tanggal terpotong + hapus teks omzet sheet batal, commit cb0ae27; anti-fraud: fitur edit order DIHAPUS atas keputusan USER + guard transisi status per peran tanpa GUC + kunci-struk batal + SOP kasir + cleanup jejak uji, commit e598c49, migrasi 20261129020000/030000, SIAP REVIEW USER 29 Nov; edit order 1.22.0 sempat live lalu di-rollback, commit eafd940; riwayat pesanan per tanggal semua peran + tab Pesanan read-only dapur + order aktif lampau tampil hari ini + label status eksplisit + nav bawah HP rapi, commit ac7c9a8/f416c7e/137b297/ffd172c; hardening pra-launch 2 pass: CSP+header, CORS, watchdog job yatim, token relay terenkripsi, snapshot skema; anti CSV/injection UUID, orders dikunci per-kolom anti-fraud, print_jobs dibatasi, menu constraint, sandi lama — commit 6b0bc6a/a73e5b2, SIAP REVIEW USER 29 Nov). APK utama 1.1.0; **RT Print Helper 1.2.0** (3) di tablet kasir (Bluetooth SPP ESC/POS 58/80mm + relay cloud print_jobs; 34/34 uji JVM; uji fisik menunggu printer dibeli). Lokal: `D:\Projects\cafe-ruang-tunggu`. |

---

## 🚀 Status Tugas Aktif (Work in Progress)

- [ ] **Cafe: kelola menu 2 box (foto USER IMG_6760) — 'Tandai habis' owner dihapus (Stok dapur tetap), box Nonaktifkan+Hapus digabung jadi sheet pemilih opsi; web 1.22.5 commit e33b501; 14/14 uji end-to-end sentuh (dummy dibuat->nonaktif->aktif->hapus via sheet), 0 CSP. SIAP REVIEW USER**

- [ ] **Cafe: chip tanggal kompak konsisten di Closing + Evaluasi/Jejak (Dari/Sampai) via helper dateChipHtml; CSS field-inline/date-input usang dihapus; web 1.22.4 commit 1887d3d; 40/40 uji sentuh + 0 CSP. SIAP REVIEW USER**

- [ ] **Cafe: pemilih tanggal Pesanan jadi chip kompak 140px + picker native (overlay input date transparan; umpan balik USER 'terlalu memanjang, buat kecil/dropdown'); web 1.22.3 commit 08536ee; 27/27 uji sentuh 390/414/430px + 0 CSP. SIAP REVIEW USER**

- [ ] **Cafe: fix tampilan pemilih tanggal Pesanan terpotong di HP (foto USER IMG_6758; akar: style kolom angka .field-inline input bocor ke date-input + spesifisitas media HP) + hapus kalimat 'tidak masuk omzet & dapur diberi tahu' di sheet batal; web 1.22.2 commit cb0ae27; 18/18 uji sentuh 390/414/430px + 0 CSP. SIAP REVIEW USER**

- [ ] **Cafe: paket anti-fraud (keputusan USER 29 Nov) — hapus fitur edit order + guard_order_status v2 tanpa GUC (pelajaran: marker GUC bocor lintas sesi pooler) + kunci-struk batal_order + SOP-KASIR.md + cleanup jejak uji 588-604; web 1.22.1 commit e598c49 migrasi 020000/030000; 19/19 RPC (2 run stabil) + 9/9 UI + 0 CSP; data USER utuh. SIAP REVIEW USER (task edit-order 1.22.0 superseded oleh keputusan hapus ini)**

- [ ] **Cafe: fitur edit order waiter/kasir selama kategori belum diproses dapur (permintaan USER 29 Nov) — RPC edit_order + sheet edit UI + audit order.edit + struk lama batal; web 1.22.0 commit eafd940 migrasi 20261129010000; 16/16 RPC + 11/11 UI + 0 CSP; dummy uji dibersihkan. SIAP REVIEW USER**

- [ ] **Cafe: nav bawah owner terpotong di HP 414-430px (screenshot USER) — breakpoint bagi-rata tombol 400→480px + ellipsis label; 6 tab owner muat, sentuh 50px; web 1.21.3 commit ffd172c; 17/17 cek emulasi sentuh + 0 CSP. SIAP REVIEW USER**

- [ ] **Cafe: label status eksplisit (permintaan USER 29 Nov) — Baru→Belum diproses, Diproses→Sedang diproses, Siap→Siap diantar, Diantar→Sudah diantar, Batal→Dibatalkan; subtab dapur 'Siap & diantar'; CSV Closing ikut label; murni tampilan, DB tetap; web 1.21.2 commit 137b297; 8/8 UI + 0 CSP. SIAP REVIEW USER**

- [ ] **Cafe: riwayat pesanan per tanggal (Opsi A+, permintaan USER 29 Nov) — pemilih tanggal di tab Pesanan (semua peran) + tab Pesanan read-only utk dapur; susulan 1.21.1: order aktif lampau (mis. #586 Sumanto) tetap tampil di Pesanan/Antrean hari ini + badge semua hari; web 1.21.1 live commit ac7c9a8/f416c7e; 11/11 query produksi + 17/17 UI Playwright + 0 CSP. SIAP REVIEW USER**

- [ ] **Cafe hardening pra-launch 2 PASS selesai & live (konfirmasi USER 28–29 Nov, kecuali #3 mode review ditunda ke launch): pass-1 watchdog job yatim + token relay terenkripsi + snapshot skema + CSP/header + CORS; pass-2 anti CSV/injection UUID + esc src, orders dikunci per-kolom (anti-fraud HIGH), print_jobs #4 dibatasi (guard+diklaim_oleh), menu constraint, MIME bucket, ganti sandi wajib sandi lama. Web 1.20.2, migrasi 20261129000000, helper 1.2.0. SIAP REVIEW USER**

- [x] **Cafe: fix banner versi PWA loop (config.js appVersion tertinggal 1.18.1 sejak rilis 1.19/1.20) — sinkron 1.20.0 + script bump-web-version.mjs tiga-file; commit 031bdc4 live 28 Nov; SIAP REVIEW USER (cek iPhone: banner hilang)**

- [x] **Cafe: relay cetak jarak jauh print_jobs (Opsi B, instruksi USER 28 Nov) — waiter/perangkat mana pun insert job via Supabase, helper di tablet kasir berlangganan realtime lalu cetak Bluetooth; migrasi+RLS print_jobs, RelayEngine di helper (GoTrue+Realtime), web 1.20.0 fallback relay di printOrder, helper 1.1.0** (implementasi selesai 28 Nov: 31/31 uji JVM, E2E RLS 14/14, relayIT produksi lulus, web live — **SIAP REVIEW USER**; uji fisik Bluetooth menunggu printer)

- [ ] **Cafe SAAT LAUNCH: hapus mode review — unset secret DEMO_PASSWORD & DEMO_PASSWORD_MAKANAN, set config.demoLogin false, hapus/nonaktifkan akun demo (owner/ownermakanan/kasir/waiter/dapur/barista@ruangtunggu.com); instruksi USER 28 Nov** + **login ulang relay RT Print Helper dengan akun staf asli** (sesi relay akun demo ikut mati saat akun dihapus/sandi direset — tanpa ini cetak dari jauh mati diam-diam; konfirmasi USER 28 Nov)
- [ ] **Cafe SAAT LAUNCH (atau permintaan USER): hapus semua data dummy (LIKE 'Dummy%', 482 order per 28 Nov) — backup dulu ke file SQL, lalu DELETE order_items/orders; sequence pakai setval(max(id)+1) BUKAN restart 1 (order asli id 15 masih ada); verifikasi Closing/Evaluasi bersih**
- [ ] **Cafe: backup otomatis Supabase schema+data dan uji restore berkala** (dikembalikan dari parkir #6 atas konfirmasi USER 28 Nov)

- 🅿️ **10 tugas belum-live DISISIHKAN atas instruksi USER (27 Nov 2026)** menunggu list prioritas baru — 6 Cafe + 4 Non-Cafe, status tetap `- [ ]`, tersimpan utuh di [docs/parked-tasks.md](docs/parked-tasks.md). (Backup otomatis dikembalikan ke aktif 28 Nov; helper printer thermal diaktifkan 28 Nov atas instruksi USER — device helper = tablet kasir, koneksi Bluetooth langsung.)

- 📂 *Seluruh milestone dan riwayat tugas terdahulu telah diselesaikan dan diarsipkan ke [docs/history/completed-milestones-archive.md](docs/history/completed-milestones-archive.md).*

---

## 📚 Indeks Dokumentasi (`docs/`)

- 📝 [**Active Session Scratchpad**](ACTIVE_SESSION.md) — Jembatan memori real-time antar agent saat pengerjaan tugas aktif.
- 🅿️ [**Tugas Disisihkan (Parked Tasks)**](docs/parked-tasks.md) — 12 tugas belum-live yang diparkir atas instruksi USER 27 Nov 2026, menunggu list prioritas baru.
- 📑 [**Indeks Master Dokumentasi Terpusat (`docs/README.md`)**](docs/README.md) — Katalog terstruktur seluruh 34 dokumen sistem lintas kategori:
  - 📈 [**Trading Kuantitatif & Algoritmik MT5**](docs/README.md#-1-trading-kuantitatif--algoritmik-mt5) (8 Dokumen: Katalog Audit Bot Profitable vs Unprofitable, Paroli 2-Way, Triad, 12 Pilar Anti-Bias)
  - 🌐 [**Infrastruktur, Server & Jaringan Remote**](docs/README.md#-2-infrastruktur-server--jaringan-remote) (9 Dokumen: Ports, STB Remote, Web Push, Zero Trust, TailShare, Torrent)
  - ⚡ [**AI Tooling, Context Efficiency & Workflow**](docs/README.md#-3-ai-tooling-context-efficiency--developer-workflow) (9 Dokumen: `web2md`, `tokcut`, Graphify Hook, 9Router, Headroom, AGY Bridge)
  - 🏢 [**Ekosistem Platform Web Lembaga & Database**](docs/README.md#-4-ekosistem-platform-web-lembaga--database) (4 Dokumen: LPKP Mentari, Arsip-IMO, Supabase Keepalive)
  - 🎬 [**Creative Media, AI Video & Marketing**](docs/README.md#-5-creative-media-ai-video--marketing-automation) (3 Dokumen: MoneyPrinterTurbo, TikTok Suite, Kling AI Automation)
- 📜 [**Arsip Milestone Terdahulu**](docs/history/completed-milestones-archive.md) — Log lengkap 200+ riwayat pekerjaan selesai terverifikasi.

---

**Last Updated By:** Antigravity (Gemini 3.8 Flash)
**Last Updated At:** 2026-11-29 12:39 WIB


