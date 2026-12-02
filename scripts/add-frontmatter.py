#!/usr/bin/env python3
"""Idempotent: add YAML frontmatter to every doc that lacks it.

Sources the mapping (title/description/category/tags/status) from INDEX.md
plus the H1 of each file. `updated` is taken from git log (last commit date).
Run: python3 scripts/add-frontmatter.py
"""
import os
import re
import subprocess
from datetime import datetime, timezone

BRAIN_DIR = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))

CATEGORIES = {
    "trading": "📈 1. Trading Kuantitatif & Algoritmik (MT5)",
    "infra": "🌐 2. Infrastruktur, Server & Jaringan Remote",
    "tooling": "⚡ 3. AI Tooling, Context Efficiency & Developer Workflow",
    "web": "🏢 4. Ekosistem Platform Web Lembaga & Database",
    "media": "🎬 5. Creative Media, AI Video & Marketing Automation",
    "archive": "📜 6. Riwayat Milestone & Arsip",
}

# filename (rel to docs/) -> (category_key, title, description, tags, status)
META = {
    "9router-ai-gateway.md": ("tooling", "9Router AI Gateway", "Port 20128 + Headroom 8787.", ["router", "ai-gateway", "headroom"], "active"),
    "agent-brain-and-graphify-synergy-guide.md": ("tooling", "Sinergi agent-brain & graphify", "SOP memori makro + AST mikro.", ["agent-brain", "graphify", "memori"], "active"),
    "agent-completion-notification-protocol.md": ("infra", "Protokol Notifikasi Selesai Tugas AI", "Dual-channel notif: desktop + Apple Push.", ["notifikasi", "agent", "apple-push"], "active"),
    "agy-local-openai-bridge.md": ("tooling", "AGY Local OpenAI Bridge", "Bridge lokal Port 5050 (agy).", ["agy", "openai", "bridge"], "active"),
    "ai-browser-automation-tools.md": ("tooling", "AI Browser Automation Tools", "playwright MCP, crawl4ai, browser-use.", ["browser", "automasi", "playwright", "crawl4ai"], "active"),
    "arsip-imo-project.md": ("web", "Arsip-IMO 2025", "Web presensi Cloudflare (Pages + D1 + KV).", ["arsip-imo", "cloudflare", "presensi"], "active"),
    "cafe-ruang-tunggu-project.md": ("web", "Cafe Ruang Tunggu POS", "POS kafe + Supabase (Auth/Realtime), 4 role, Vercel.", ["cafe", "pos", "supabase", "vercel"], "active"),
    "cloudflare-manager-architecture-and-dns-mapping.md": ("infra", "Cloudflare Manager & DNS", "12 DNS subdomain untuk 2 domain.", ["cloudflare", "dns", "domain"], "active"),
    "drive-d-projects-catalog.md": ("tooling", "Katalog Proyek Drive D", "Pemetaan 18 repositori aktif.", ["proyek", "katalog", "repositori"], "active"),
    "git-post-commit-graphify-hook.md": ("tooling", "Git Post-Commit Graphify Hook", "Auto-update graph AST saat commit.", ["git", "graphify", "hook"], "active"),
    "high-performance-trading-bots-catalog.md": ("trading", "Katalog Bot Berperforma Unggul", "Etalase bot trading teruji (Cent Grid v3.2, Engulfing, D1 Doji, SMC) & Arsip Substandard.", ["mt5", "bot", "katalog", "audit"], "active"),
    "institutional-macro-quant-trading-framework.md": ("trading", "Kerangka Trading Makro Institusional", "Top-Down Tri-Pillar (Makro, Sentimen, SMC, R:R 1:3).", ["trading", "makro", "smc", "institusional"], "active"),
    "kling-ai-browser-automation-and-moneyprinter-pipeline.md": ("media", "Kling AI Browser Automation", "Otomasi kuota harian Kling + pipeline video.", ["kling", "video", "automasi", "moneyprinter"], "active"),
    "linux-mint-developer-workflow-customizations.md": ("tooling", "Kustomisasi Workflow Linux Mint", "Starship, Zoxide, FZF, LazyDocker, Btop.", ["linux-mint", "workflow", "alias", "tools"], "active"),
    "lpkp-mentari-ecosystem.md": ("web", "LPKP Mentari Ecosystem", "Portal lpkpmentari.id, kursus online, Supabase.", ["lpkp", "supabase", "portal"], "active"),
    "mentari-server-debian-infrastructure.md": ("infra", "Infrastruktur mentari-server Debian", "Server Debian, SSH, Docker container.", ["server", "debian", "ssh", "docker"], "active"),
    "moneyprinterturbo-hybrid-architecture.md": ("media", "MoneyPrinterTurbo Hybrid", "Pabrik video AI, port 8095/8501.", ["video", "ai", "moneyprinter"], "active"),
    "mt5-docker-forex-trading-automation.md": ("trading", "Automasi Trading MT5 & Push", "Docker MT5, Wine Python, risk engine, telemetry.", ["mt5", "docker", "automasi", "push"], "active"),
    "mt5-xauusd-backtesting-and-strategy-calibration.md": ("trading", "Kalibrasi Strategi XAUUSD M5", "Catatan kalibrasi parameter XAUUSD M5.", ["mt5", "xauusd", "backtest", "kalibrasi"], "active"),
    "optimal-xauusd-cent-grid-harvester-architecture.md": ("trading", "Arsitektur Cent Grid Harvester", "Bot grid Akun 1 Cent v2.2/v3.2 (Mandatory Cut-Loss L4, Hard SL, Closed-Bar Law).", ["mt5", "grid", "cent", "xauusd"], "active"),
    "parked-tasks.md": ("archive", "Tugas Disisihkan (Parked Tasks)", "Tugas diparkir menunggu list prioritas baru.", ["tugas", "parked"], "active"),
    "pnpm-global-store-node-modules-optimization.md": ("tooling", "Standardisasi PNPM", "Virtual store global + hard-links.", ["pnpm", "node-modules", "optimasi"], "active"),
    "quantitative-bot-development-and-zero-bias-backtesting-protocol.md": ("trading", "Protokol Backtest Anti-Bias (12 Pilar)", "Eliminasi lookahead bias, intra-bar blindspot, spread drag.", ["backtest", "protocol", "zero-bias"], "active"),
    "reverse-martingale-paroli-2way-architecture.md": ("trading", "Reverse Martingale Paroli 2-Way", "Sistem Paroli 2 arah anti-martingale + atomic sync counter.", ["mt5", "paroli", "martingale", "anti-martingale"], "active"),
    "safari-ios-web-push-notification.md": ("infra", "Safari iOS Web Push", "PWA iOS, VAPID Apple Push.", ["safari", "ios", "pwa", "web-push"], "active"),
    "simpkk-digital-supabase-keepalive.md": ("web", "SIMPKK-DIGITAL Keep-Alive", "Dual-layer keepalive Supabase Free Tier.", ["simpkk", "supabase", "keepalive"], "active"),
    "sop-bulk-upload-foto-absensi-tailshare.md": ("web", "SOP Bulk Upload Foto Absensi", "ZIP foto → kompres ≤150KB → Supabase.", ["sop", "absensi", "foto", "tailshare"], "active"),
    "stb-rockchip-web-remote-architecture.md": ("infra", "STB RockChip Web Remote", "Daemon uinput, 4-Tab Hub, HDMI 1080p.", ["stb", "rockchip", "remote", "hdmi"], "active"),
    "system-environment-and-ports.md": ("infra", "System Environment, Ports & Remote Access", "Lingkungan sistem, port reserved (40506/3000/8080), tunnel, Zero Trust.", ["sistem", "port", "remote", "zero-trust"], "active"),
    "tailshare-linux-mint-installation.md": ("infra", "TailShare Linux Mint Guide", "Instalasi + auto-start + transfer gigabit.", ["tailshare", "linux-mint", "transfer"], "active"),
    "tiktok-marketing-agent-suite.md": ("media", "TikTok Marketing Agent Suite", "ttagent, CLI tt, video 9:16, CRM SQLite.", ["tiktok", "marketing", "ttagent"], "active"),
    "token-efficiency-and-mcp-tooling.md": ("tooling", "Tooling Efisiensi Token & MCP", "web2md, tokcut, sqlite-utils, MCP SQLite.", ["token", "mcp", "efisiensi"], "active"),
    "torrent-download-centralization-policy.md": ("infra", "Kebijakan Sentralisasi Torrent PC", "Larangan torrent di STB/server; sentralisasi ke PC (6801/6888).", ["torrent", "kebijakan", "pc-only"], "active"),
    "triad-hedged-martingale-nonstop-architecture.md": ("trading", "Triad Hedged Martingale Non-Stop", "3 solusi non-stop: Tail Pruning, Dynamic Decay, Trend Booster.", ["mt5", "hedged-martingale", "nonstop"], "active"),
    "universal-web-push-notification-service.md": ("infra", "Universal Web Push Service", "Hub notifikasi CF Workers + KV.", ["web-push", "cloudflare", "workers", "notifikasi"], "active"),
    "windows-removal-linux-only-migration.md": ("infra", "Migrasi Linux-Only (Windows Dihapus)", "Rekam jejak penghapusan Windows 3 Des 2026 + backup + restore.", ["migrasi", "linux-only", "backup"], "active"),
    "history/completed-milestones-archive.md": ("archive", "Arsip Milestone Terdahulu", "Log 200+ pekerjaan selesai tervalidasi USER.", ["arsip", "milestone", "riwayat"], "archived"),
}


def git_last_modified(rel_path):
    try:
        out = subprocess.run(
            ["git", "-C", BRAIN_DIR, "log", "-1", "--format=%cs", "--", rel_path],
            capture_output=True, text=True, check=True,
        ).stdout.strip()
        if re.match(r"^\d{4}-\d{2}-\d{2}$", out):
            return out
    except Exception:
        pass
    return datetime.now(timezone.utc).strftime("%Y-%m-%d")


def yaml_quote(value):
    value = value.replace('"', '\\"')
    return f'"{value}"'


def build_frontmatter(meta, updated):
    cat_key, title, desc, tags, status = meta
    category = CATEGORIES[cat_key]
    tag_list = "[" + ", ".join(tags) + "]"
    return (
        "---\n"
        f"title: {yaml_quote(title)}\n"
        f"description: {yaml_quote(desc)}\n"
        f"category: {yaml_quote(category)}\n"
        f"tags: {tag_list}\n"
        f"status: {status}\n"
        f"updated: {updated}\n"
        "---\n"
    )


def main():
    docs_dir = os.path.join(BRAIN_DIR, "docs")
    targets = [os.path.join("history", "completed-milestones-archive.md")]
    for fn in sorted(os.listdir(docs_dir)):
        if fn.endswith(".md") and fn != "README.md":
            targets.append(fn)

    changed, skipped = 0, 0
    for rel in targets:
        path = os.path.join(docs_dir, rel)
        with open(path, "r", encoding="utf-8") as f:
            content = f.read()
        if content.startswith("---\n"):
            skipped += 1
            continue
        if rel not in META:
            print(f"  ! no mapping for {rel}, skipped")
            skipped += 1
            continue
        updated = git_last_modified(rel)
        fm = build_frontmatter(META[rel], updated)
        with open(path, "w", encoding="utf-8") as f:
            f.write(fm + "\n" + content)
        print(f"  + frontmatter -> {rel} (updated {updated})")
        changed += 1

    print(f"\nDone: {changed} docs updated, {skipped} skipped.")


if __name__ == "__main__":
    main()