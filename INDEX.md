# 📑 Indeks Dokumentasi (MOC — Map of Content)

> Daftar seluruh dokumen knowledge vault per kategori. **Muat hanya yang relevan dengan tugas** — jangan baca semua sekaligus.

## 📈 1. Trading Kuantitatif & Algoritmik (MT5)

| Dokumen | Deskripsi Inti |
| :--- | :--- |
| [Katalog Bot Berperforma Unggul](docs/high-performance-trading-bots-catalog.md) | Etalase bot trading teruji (Cent Grid v3.2, Engulfing, D1 Doji, SMC) & Arsip Substandard. |
| [Arsitektur Cent Grid Harvester](docs/optimal-xauusd-cent-grid-harvester-architecture.md) | Bot grid Akun 1 Cent v2.2/v3.2 (Mandatory Cut-Loss L4, Hard SL, Closed-Bar Law). |
| [Reverse Martingale Paroli 2-Way](docs/reverse-martingale-paroli-2way-architecture.md) | Sistem Paroli 2 arah anti-martingale + atomic sync counter. |
| [Triad Hedged Martingale Non-Stop](docs/triad-hedged-martingale-nonstop-architecture.md) | 3 solusi non-stop: Tail Pruning, Dynamic Decay, Trend Booster. |
| [Kerangka Trading Makro Institusional](docs/institutional-macro-quant-trading-framework.md) | Top-Down Tri-Pillar (Makro, Sentimen, SMC, R:R 1:3). |
| [Protokol Backtest Anti-Bias (12 Pilar)](docs/quantitative-bot-development-and-zero-bias-backtesting-protocol.md) | Eliminasi lookahead bias, intra-bar blindspot, spread drag. |
| [Automasi Trading MT5 & Push](docs/mt5-docker-forex-trading-automation.md) | Docker MT5, Wine Python, risk engine, telemetry. |
| [Kalibrasi Strategi XAUUSD M5](docs/mt5-xauusd-backtesting-and-strategy-calibration.md) | Catatan kalibrasi parameter XAUUSD M5. |

## 🌐 2. Infrastruktur, Server & Jaringan Remote

| Dokumen | Deskripsi Inti |
| :--- | :--- |
| [System Environment, Ports & Remote Access](docs/system-environment-and-ports.md) | Lingkungan sistem, port reserved (40506/3000/8080), tunnel, Zero Trust. |
| [Migrasi Linux-Only (Windows Dihapus)](docs/windows-removal-linux-only-migration.md) | Rekam jejak penghapusan Windows 3 Des 2026 + backup + restore. |
| [STB RockChip Web Remote](docs/stb-rockchip-web-remote-architecture.md) | Daemon uinput, 4-Tab Hub, HDMI 1080p. |
| [Infrastruktur mentari-server Debian](docs/mentari-server-debian-infrastructure.md) | Server Debian, SSH, Docker container. |
| [Universal Web Push Service](docs/universal-web-push-notification-service.md) | Hub notifikasi CF Workers + KV. |
| [Protokol Notifikasi Selesai Tugas AI](docs/agent-completion-notification-protocol.md) | Dual-channel notif: desktop + Apple Push. |
| [Safari iOS Web Push](docs/safari-ios-web-push-notification.md) | PWA iOS, VAPID Apple Push. |
| [Cloudflare Manager & DNS](docs/cloudflare-manager-architecture-and-dns-mapping.md) | 12 DNS subdomain untuk 2 domain. |
| [TailShare Linux Mint Guide](docs/tailshare-linux-mint-installation.md) | Instalasi + auto-start + transfer gigabit. |
| [Kebijakan Sentralisasi Torrent PC](docs/torrent-download-centralization-policy.md) | Larangan torrent di STB/server; sentralisasi ke PC (6801/6888). |

## ⚡ 3. AI Tooling, Context Efficiency & Developer Workflow

| Dokumen | Deskripsi Inti |
| :--- | :--- |
| [Tooling Efisiensi Token & MCP](docs/token-efficiency-and-mcp-tooling.md) | `web2md`, `tokcut`, `sqlite-utils`, MCP SQLite. |
| [Sinergi agent-brain & graphify](docs/agent-brain-and-graphify-synergy-guide.md) | SOP memori makro + AST mikro. |
| [AI Browser Automation Tools](docs/ai-browser-automation-tools.md) | playwright MCP, crawl4ai, browser-use. |
| [Git Post-Commit Graphify Hook](docs/git-post-commit-graphify-hook.md) | Auto-update graph AST saat commit. |
| [Standardisasi PNPM](docs/pnpm-global-store-node-modules-optimization.md) | Virtual store global + hard-links. |
| [Kustomisasi Workflow Linux Mint](docs/linux-mint-developer-workflow-customizations.md) | Starship, Zoxide, FZF, LazyDocker, Btop. |
| [Katalog Proyek Drive D](docs/drive-d-projects-catalog.md) | Pemetaan 18 repositori aktif. |
| [9Router AI Gateway](docs/9router-ai-gateway.md) | Port 20128 + Headroom 8787. |
| [AGY Local OpenAI Bridge](docs/agy-local-openai-bridge.md) | Bridge lokal Port 5050 (agy). |

## 🏢 4. Ekosistem Platform Web Lembaga & Database

| Dokumen | Deskripsi Inti |
| :--- | :--- |
| [LPKP Mentari Ecosystem](docs/lpkp-mentari-ecosystem.md) | Portal `lpkpmentari.id`, kursus online, Supabase. |
| [Arsip-IMO 2025](docs/arsip-imo-project.md) | Web presensi Cloudflare (Pages + D1 + KV). |
| [SOP Bulk Upload Foto Absensi](docs/sop-bulk-upload-foto-absensi-tailshare.md) | ZIP foto → kompres ≤150KB → Supabase. |
| [SIMPKK-DIGITAL Keep-Alive](docs/simpkk-digital-supabase-keepalive.md) | Dual-layer keepalive Supabase Free Tier. |
| [Cafe Ruang Tunggu POS](docs/cafe-ruang-tunggu-project.md) | POS kafe + Supabase (Auth/Realtime), 4 role, Vercel. |

## 🎬 5. Creative Media, AI Video & Marketing Automation

| Dokumen | Deskripsi Inti |
| :--- | :--- |
| [MoneyPrinterTurbo Hybrid](docs/moneyprinterturbo-hybrid-architecture.md) | Pabrik video AI, port 8095/8501. |
| [TikTok Marketing Agent Suite](docs/tiktok-marketing-agent-suite.md) | ttagent, CLI `tt`, video 9:16, CRM SQLite. |
| [Kling AI Browser Automation](docs/kling-ai-browser-automation-and-moneyprinter-pipeline.md) | Otomasi kuota harian Kling + pipeline video. |

## 📜 6. Riwayat Milestone & Arsip

| Dokumen | Deskripsi Inti |
| :--- | :--- |
| [Arsip Milestone Terdahulu](docs/history/completed-milestones-archive.md) | Log 200+ pekerjaan selesai tervalidasi USER. |
| [Tugas Disisihkan (Parked Tasks)](docs/parked-tasks.md) | Tugas diparkir menunggu list prioritas baru. |