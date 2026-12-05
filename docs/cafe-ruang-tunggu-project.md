---
title: "Cafe Ruang Tunggu POS"
description: "POS kafe + Supabase (Auth/Realtime), 4 role, Vercel."
category: "🏢 4. Ekosistem Platform Web Lembaga & Database"
tags: [cafe, pos, supabase, vercel]
status: active
updated: 2026-12-05
---

# Dokumentasi Proyek: Cafe Ruang Tunggu (POS, Antrean & Menu)

## 1. Metadata Repositori & Lingkungan

- **Nama Proyek:** Cafe Ruang Tunggu — POS, Antrean & Menu
- **Lokasi Lokal:** `D:\Projects\cafe-ruang-tunggu` (`/media/cuker/Data/Projects/cafe-ruang-tunggu`)
- **GitHub Repo:** `alwiihsan50-lgtm/cafe-ruang-tunggu` (private, branch `main`)
- **Produksi:** https://cafe-ruang-tunggu.vercel.app
- **Halaman install:** https://cafe-ruang-tunggu.vercel.app/install
- **Vercel Project:** `cafe-ruang-tunggu` (scope `alwi-ikhsan-s-projects`), Git-connected, production branch `main`
- **Supabase Project:** `cafe ruang tunggu` — ref `svgbotpzgukqurwcrdqd`, region `ap-southeast-1`, Postgres 17.12
- **Firebase:** project `project-998f2`, package Android `com.ruangtunggu.cafe`
- **Tipe Aplikasi:** Web statis (HTML + CSS + JS) + Supabase; PWA; APK Android via Capacitor
- **Status:** Web live (Warm Specialty), **LAUNCH 30 Nov 2026 selesai** (web 1.23.0; mode review dihapus, 6 akun peran, backup cron harian 03:30). Menu owner, PWA, APK 1.1.0, push FCM, dan abstraksi printer aktif. **Sisa satu tugas: uji app printer (RT Print Helper/relay) — ⛔ BLOCKED menunggu perangkat printer dari pihak cafe** (konfirmasi USER 3 Des 2026); perubahan lanjutan sesuai permintaan owner.

## 2. Tech Stack

- **Frontend:** `public/index.html`, `styles.css`, `app.js` (vanilla JS), `config.js` publik.
- **Auth:** Supabase Auth `signInWithPassword`; sesi dipulihkan otomatis.
- **Database:** `menu`, `orders`, `order_items`, `profiles`, `device_tokens`; RPC `buat_order`, `my_role`.
- **Realtime:** publikasi `orders` + `menu`.
- **PWA:** `manifest.webmanifest`, service worker `sw.js` (cache shell), `offline.html`.
- **Android:** Capacitor 8, `@capacitor/push-notifications`, browser, app, status-bar, splash-screen.
- **Push:** Firebase FCM v1 + Edge Function `push-notify` + trigger Postgres `pg_net`.
- **Printer:** ESC/POS via helper HTTP localhost (APK terpisah).
- **Hosting:** Vercel static `public/`; APK di Supabase Storage bucket `apk`.
- **Build CI:** GitHub Actions (`.github/workflows/android.yml`), JDK 21, Android SDK 36.

## 3. Struktur Folder Proyek

```
public/       aplikasi web produksi (+ manifest, sw, ikon, install, version.json)
android/      proyek Capacitor (izin, ikon, signing config, google-services.json)
supabase/     migrations SQL + functions/push-notify
.github/      workflow build APK
prototype/    mockup desain awal (data dummy)
legacy/       snapshot sebelum redesign
docs/         DESIGN-SYSTEM, SUPABASE, DEPLOYMENT, ANDROID, PUSH-NOTIFICATIONS, PRINTER, ROADMAP
screenshots/  bukti visual
scripts/      serve.sh, update-version.mjs
vercel.json   output public/, cleanUrls, header cache/keamanan
```

Folder `prototype/`, `legacy/`, `docs/`, `android/`, `supabase/`, `screenshots/`
tidak ikut ter-publish ke web.

## 4. Peran & Navigasi

| Role | Tab | Catatan |
| --- | --- | --- |
| `owner` | Closing, Pesanan, Menu | Kelola menu (CRUD + soft delete) |
| `kasir` | Order, Pesanan, Closing | Order, cetak struk, export CSV |
| `waiter` | Order, Pesanan | Order + minta struk |
| `dapur` | Antrean | Kanban Baru → Diproses → Siap |

Akun Auth (sandi **tidak** disimpan di repo/dokumen): `owner@`, `kasir@`,
`waiter@`, `dapur@ruangtunggu.com`. Sandi demo masih perlu diganti.
Sejak web 1.8.0: signup publik **ditutup**; akun baru hanya dibuat owner
lewat **Kelola Staf** (`staff-admin`); staf bisa ganti sandi mandiri.

## 5. Status Data Saat Update

- `menu`: 6 baris (aktif), dikelola lewat tab Menu owner.
- `orders`: 2 baris; `id=1` adalah order produksi nyata (`12/aji sumanto`,
  Rp40.000, status `siap`) — **jangan dihapus/diubah**. `id=6` adalah sisa uji
  meja 7 (perlu keputusan user sebelum dibersihkan).
- `order_items`: 6 baris.
- `profiles` / `auth.users`: 4 akun role.
- `device_tokens`: 0 (menunggu APK terpasang).
- Order uji `A7`, `TEST-DEPLOY`, dan `QA-TABLET` sebelumnya sudah dihapus.

## 6. Arah Desain (Warm Specialty)

- Krem `#F7F5F0`, hijau tua `#1F3D33`, terracotta `#C4703C`.
- UI Plus Jakarta Sans; judul Fraunces.
- Layout: sidebar + topbar di desktop, bottom nav + cart sheet di mobile.
- Antrean kanban 3 kolom dengan timer; status >10 menit merah.
- Token lengkap & keputusan per layar: `docs/DESIGN-SYSTEM.md` di repo proyek.

## 7. Fitur Baru (26 Nov 2026)

### 7.1 Kelola menu owner
- Tab `menu` dengan pencarian + filter (Semua/Makanan/Minuman/Nonaktif).
- Tambah/edit lewat bottom sheet; validasi nama 2–80 karakter, harga 0–10 jt.
- Nonaktifkan = soft delete (`aktif=false`); hilang dari kasir/waiter, riwayat aman.
- Hapus permanen hanya bila `order_items` belum pernah memakai menu tersebut.
- Realtime `menu` → kasir/waiter langsung ter-update; item nonaktif dibuang dari
  keranjang dengan notifikasi.
- `buat_order` menolak item nonaktif/tidak ada (bukan lagi silent drop).

### 7.2 PWA & versi
- `manifest.webmanifest` (standalone, ikon 192/512/maskable/apple).
- Service worker cache-first untuk shell, network-first untuk navigasi; halaman
  `offline.html`.
- `/install` berisi unduhan APK + panduan Add to Home Screen iOS.
- `version.json` + banner update: web reload via service worker, APK buka URL
  unduhan bila `versionCode` lebih baru.

### 7.3 APK Android
- Package `com.ruangtunggu.cafe`, minSdk 24 (Android 7), target 36.
- `server.url` memuat web produksi → update web tanpa rebuild.
- Ikon adaptive + splash brand; izin `POST_NOTIFICATIONS`, `VIBRATE`.
- Network security config: cleartext hanya untuk `127.0.0.1`/`localhost` (helper printer).
- Build CI menandatangani dengan PKCS12, unggah ke Storage, update `version.json`.

### 7.4 Push FCM
- Tabel `device_tokens` + RLS per user.
- Edge Function memetakan event → role: order baru (dapur+owner), minta struk
  (kasir+owner), siap (waiter+owner).
- Channel Android `orders`, `receipt`, `ready`; tap notifikasi membuka tab terkait.
- Token invalid dihapus otomatis; logout menghapus token user.

### 7.5 Printer thermal
- Pengaturan di sidebar APK: enabled, port 9123, PIN, lebar 58/80, tes koneksi.
- `buildEscPos()` mengirim struk sebagai base64 ke `POST /print` helper.
- Helper APK terpisah belum dibuat (menunggu printer dibeli); fallback dialog
  print Android tetap aktif. Kontrak lengkap: `docs/PRINTER.md`.

### 7.6 Kelola staf & akun (web 1.8.0, 27 Nov 2026 — dikonfirmasi USER 27 Nov 2026)
- **Kelola staf (owner)**: sheet baru dari sidebar/topbar — daftar staf
  (email, peran, status, masuk terakhir), tambah staf (email/nama/peran/
  sandi awal + generator acak), edit nama/peran, reset sandi,
  nonaktifkan/aktifkan (ban). Edge function `staff-admin` (JWT + cek role
  owner di server; anti-lockout: owner tak bisa ban/menurunkan peran diri).
- **Ganti sandi mandiri** (semua peran): sheet "Akun saya" dari chip user
  topbar / sidebar; min 8 karakter + konfirmasi ulang (`auth.updateUser`).
- **Signup publik ditutup**: `disable_signup=true`, `password_min_length=8`
  (Management API). Akun baru hanya via owner.
- **Sandi 5 akun demo TIDAK diubah** (instruksi USER); secret `DEMO_PASSWORD`
  tetap → mode review sekali klik tetap jalan. Reset sandi suatu akun oleh
  owner otomatis menghentikan login sekali klik untuk peran itu.
- E2E produksi 20/20 (buat/login/ganti sandi/reset/ban/unban/403 non-owner/
  anti-lockout/mobile 360px/demo-login 5 peran 200/cleanup cascade).
  Screenshot: `screenshots/staff-*.png`. Commit `6bd28b4` + `61d7ab0`.

## 8. Deployment

- **Web:** push `main` → Vercel build (output `public/`). `vercel.json` mengatur
  cleanUrls, no-cache untuk `config.js`/`version.json`/`sw.js`, cache ikon.
- **APK:** Actions → Build Android APK. Workflow menaikkan `versionCode`,
  build, unggah ke bucket `apk`, lalu commit `public/version.json` ke `main`.
- **Secrets GitHub:** `ANDROID_KEYSTORE_BASE64`, `ANDROID_KEYSTORE_PASSWORD`,
  `ANDROID_KEY_ALIAS`, `ANDROID_KEY_PASSWORD`, `SUPABASE_URL`,
  `SUPABASE_SERVICE_ROLE_KEY`.
- **Supabase secrets:** `FIREBASE_SERVICE_ACCOUNT`, `PUSH_WEBHOOK_SECRET`.
- Detail: `docs/DEPLOYMENT.md`, `docs/ANDROID.md`, `docs/PUSH-NOTIFICATIONS.md`.

## 9. Batasan & Keamanan (Constraints)

1. **Jangan simpan service role key**, service account Firebase, keystore, atau
   sandi akun di repo/dokumen.
2. Anon key memang publik di frontend; tetap patuhi RLS.
3. Skema Supabase hanya diubah lewat migration yang dibahas; `buat_order` sudah
   di-hardening.
4. Hanya isi `public/` yang boleh dipublikasikan.
5. Ganti sandi demo sebelum aplikasi dipakai lebih luas.
6. Jangan hapus/ubah order produksi `id=1`.
7. `minta_struk` harus direset `false` setelah struk dicetak agar permintaan
   berikutnya memicu notifikasi.
8. Keystore APK wajib dicadangkan; kehilangan = tidak bisa update menimpa.

## 10. Verifikasi yang Sudah Dilakukan

- **Login UI produksi:** 4/4 role berhasil, 0 error console.
- **Alur order live:** kasir → dapur → siap → minta struk → closing.
- **Menu owner (Playwright):** tambah, edit, nonaktifkan, filter nonaktif, hapus
  permanen, dan kasir tidak melihat tab Menu — semua lulus.
- **Layout menu:** 320–1440px tanpa overflow (filter membungkus di 320px).
- **PWA:** manifest terpasang, service worker aktif, 11 aset ter-cache, reload
  offline menampilkan shell login.
- **Install page:** 320–1280px tanpa overflow; tombol APK menunggu version.json.
- **Database:** RLS `device_tokens` 4 policy; publikasi realtime `menu` aktif;
  fungsi `buat_order` sudah memuat validasi baru.
- **APK 1.1.0 (versionCode 1):** build CI sukses, terunggah ke Storage,
  `version.json` produksi menunjuk ke berkas itu; SHA-256 cocok dan sertifikat
  v2 sama dengan keystore rilis (`44:E3:40:5C…`). Halaman `/install` live
  menampilkan tombol unduh.
- **FCM backend:** Edge Function `push-notify` ter-deploy; smoke test 401
  (secret salah), token palsu dihapus otomatis (`dropped:1`); trigger
  `orders_push_webhook` + `pg_net` aktif.
- **Belum diverifikasi:** pemasangan APK di perangkat, push end-to-end 3 role,
  banner update, dan helper printer.

## 11. Perintah Cepat

```bash
# Lokal
cd /media/cuker/Data/Projects/cafe-ruang-tunggu
python3 -m http.server 8901 --directory public

# Web deploy
git add -A && git commit -m "..." && git push origin main
vercel ls cafe-ruang-tunggu

# Capacitor
npm run cap:sync
npm run android:build        # butuh JDK 21 + Android SDK

# Build APK via CI
gh workflow run android.yml -f notes="Rilis ..."
gh run watch

# Supabase
supabase functions deploy push-notify --project-ref svgbotpzgukqurwcrdqd --no-verify-jwt
supabase secrets list --project-ref svgbotpzgukqurwcrdqd
```

## 12. Breakpoint Penting

| Rentang | Shell | Keranjang | Grid menu |
| --- | --- | --- | --- |
| ≥1181px | Sidebar | Rail sticky | 3–6 kolom |
| 901–1180px | Sidebar | Cart bar (setelah sidebar) | 2–4 kolom |
| ≤900px | Bottom nav | Cart bar di atas nav | 2–4 kolom |
| ≤340px | Bottom nav | Cart bar | 1 kolom |

Login satu kolom jika lebar ≤800px **atau** tinggi ≤520px.
Screenshot acuan: `screenshots/tablet-768-order.png`,
`tablet-1024-order.png`, `phone-360-order.png`, `tablet-768-cart-sheet.png`,
`phone-landscape-login.png`.

## 13. Pekerjaan Berikutnya

1. USER memasang APK 1.1.0 dan menguji push 3 role pada perangkat fisik.
2. Bila ada laporan notifikasi: periksa `device_tokens`, log `push-notify`, dan
   `net._http_response`; pastikan secret Vault = secret function.
3. Putuskan order uji `id=6` (meja 7) — hapus atau biarkan.
4. Beli printer → bangun APK helper sesuai `docs/PRINTER.md`.
5. Hardening: ganti sandi akun demo **oleh owner sendiri** lewat Kelola Staf
   → Reset sandi (ditunda atas instruksi USER 27 Nov; jangan diubah agent),
   audit RLS, backup schema/data. Signup publik sudah ditutup (web 1.8.0).
6. Peningkatan: foto menu asli, nomor urut harian, custom domain.

> Catatan protokol: seluruh task proyek ini **sudah ditandai selesai** atas
> konfirmasi eksplisit USER pada 26 Nov 2026. Yang tersisa bersifat opsional
> lanjutan (uji perangkat, printer fisik, hardening).
## 14. Rilis 28 Nov 2026 (1.10.0 → 1.15.0) — dikonfirmasi USER "semua berjalan baik"

- **1.10.0/1.11.0/1.11.1/1.11.2**: meja 1–30, tab Selesai, print independen,
  penjualan per menu; batal order berizin+alasan; fix ghost-danger & grid aksi.
- **1.12.0**: format uang K untuk jutaan (`1.554.000 → 1.554K`; tidak-bulat penuh;
  struk & CSV penuh via `rp()`); logo beringin minimal 4 titik + ikon `tree-*.png`
  (nama baru karena `/icons/*` immutable 1 tahun).
- **1.13.0**: tab **Evaluasi** owner — periode hari ini/7/30/custom + pembanding,
  tren, badge Laris(≥10%)/Sepi(<2%)/Tidak terjual, KPI, export CSV.
- **Dummy 30 hari**: 468 order lampau (seed `seed-dummy-30d-20261128.sql`,
  setseed 0.42, guard anti-duplikat); total 482 dummy + order asli `id=15`.
- **1.14.0**: kunci manajemen menu per owner — role `owner_makanan` (RLS
  makanan-only, migrasi `20261128020000`); UI owner(minuman+admin) & owner_makanan
  di-scope per kategori; RLS owner tetap penuh = override darurat server.
  Pelajaran: RLS UPDATE/DELETE menolak senyap (0 baris), INSERT error 403.
- **1.15.0**: review 6 peran — tombol sekali klik Owner Makanan (provision otomatis
  via secret baru `DEMO_PASSWORD_MAKANAN`; secret lama <8 karakter ditolak GoTrue);
  rename owner → **Owner Minuman** (profil, label, topbar, form staf).
- **Keputusan USER 28 Nov**: task review ditutup (`[x]` + arsip); parkir #6
  (backup otomatis) dikembalikan ke aktif; **data dummy TETAP** sampai permintaan
  hapus atau launch; mode review dihapus **saat launch** (task terpisah).
- **Checklist launch**: unset `DEMO_PASSWORD` + `DEMO_PASSWORD_MAKANAN`,
  `demoLogin: false`, bersihkan akun demo, hapus dummy (backup dulu; sequence
  `setval(max(id)+1)` — jangan restart 1 karena order asli id 15 masih ada),
  **login ulang relay RT Print Helper dengan akun staf asli** (28 Nov, konfirmasi
  USER — sesi relay akun demo ikut mati; tanpa ini cetak dari jauh mati diam-diam).

## 15. Rilis 28 Nov 2026 malam — 1.16.0/1.16.1 Jejak Aktivitas (audit trail)

- **Keputusan USER**: seluruh staf & owner melihat SEMUA riwayat (transparansi
  penuh); cukup perubahan data (tanpa event login); retensi 12 bulan;
  chat realtime + tab Jejak (filter/cari/CSV).
- **Database**: `audit_log` append-only (trigger `fn_audit` security definer di
  orders/order_items/menu/profiles; actor snapshot; diff kolom; teks siap baca).
  orders INSERT = constraint trigger DEFERRED (ringkasan item saat commit).
  Noise filter: inisialisasi status kategori null→'baru' tidak dicatat.
  `messages.tipe` chat/audit; pengirim nullable (Sistem); klien wajib tipe='chat'.
  pg_cron harian: hapus audit >12 bulan (satu-satunya jalur hapus).
- **Edge functions**: staff-admin mencatat create/ubah/reset-sandi/ban/unban
  dengan pelaku owner terverifikasi (sandi tidak pernah dicatat); demo-login
  mencatat provisioning akun demo sebagai Sistem.
- **UI**: chat = percakapan + kartu sistem realtime (chip Semua/Percakapan/
  Aktivitas; badge unread hanya pesan manusia); tab Jejak semua peran;
  bottomnav flex muat 6 tab di 390px; 1.16.1 refresh Jejak senyap + fokus cari.
- **Batas jujur**: riwayat mulai sejak migrasi; akses service role/dashboard
  tetap bisa mengubah log (di luar app); akun dihapus → pesan chatnya cascade,
  arsip audit_log tetap (tanpa FK).
- Verifikasi penuh lokal+produksi lulus; data uji dibersihkan total; baseline
  utuh (482 dummy + 2 order asli, 7 staf termasuk Tomo — cafe sudah pakai app).

### 15.1 Patch 1.16.2 — toggle "Rincian item" (B-ringkas)

- Keluhan USER (IMG_6752): 1 order = 5 baris Jejak (1 order + 4 item).
- Opsi A (gabung di trigger) ditolak setelah analisis risiko: trigger fail-closed
  di jalur order produksi, lubang audit bila nanti ada fitur tambah-item-berjalan,
  arsip belang lama/baru. Dipilih B-ringkas: murni client-side.
- `state.jejakRinci` (default false) menyembunyikan `item.tambah` di jejakFiltered();
  toggle checkbox di toolbar; pencarian menembus toggle; CSV mengikuti toggle.
- Nol migrasi; fn_audit & seluruh jalur order tidak disentuh.
- Produksi sudah dipakai sungguhan: 6 order asli (15, 498 batal, 517–520),
  68 baris audit asli — semuanya utuh setelah cleanup uji.

### 15.2 Rilis 1.17.0 — Jejak owner-only (RLS di server)

- Usul USER: tab Jejak tidak perlu di semua staff. Keputusan: arsip Jejak untuk
  kedua owner; staff cukup chat live (messages tetap terbuka semua peran).
- Migrasi 20261128040000: policy audit_baca → my_role() in ('owner','owner_makanan').
  UI: TABS staff tanpa jejak; realtime audit_log hanya berlangganan owner.
- Pencatatan trigger TIDAK berubah: semua tindakan semua peran tetap tercatat.
- Verifikasi: staff select 0 baris + tulis 403 DITOLAK; uji silang baris asli UTUH;
  owner penuh; chat staff tetap realtime; navigasi staff lebih lega.

### 15.3 Rilis 1.17.1 — koneksi jujur & refresh eksplisit

- Paket kecil event-driven (nol polling, nol perubahan DB): tombol refresh
  topbar semua peran; pill Live/Menyambung…/Offline berdasar kesehatan channel
  realtime + navigator.onLine; titik sidebar & dot mobile sinkron.
- Pemulihan: online event / visibilitychange / refresh → resubscribe bila channel
  tidak sehat; SUBSCRIBED pasca-putus → reload kompensasi (order tidak terlewat).
- subscribeRealtime membuang SEMUA channel (db.getChannels) saat resubscribe:
  cegah channel yatim/dobel setelah network flap.
- Pelajaran uji: nama data uji harus unik per run (sisa run lama terbaca sebagai
  data baru); instrumentasi loadTab+stack untuk membuktikan sumber reload.

### 16. Rilis 1.18.0 — foto per menu + ganti foto oleh owner

- Keputusan USER: foto ilustrasi dari internet untuk 49 menu existing; satu rilis
  sekalian dengan fitur owner ganti foto sendiri (pilihan "Sekalian satu rilis").
- Foto default: 49 webp (±35KB masing-masing, total 1,7MB) di public/menu/<id>.webp,
  sumber Wikimedia Commons lisensi bebas; QA visual montase membuang kandidat salah.
  Pola QRIS: nol beban Supabase untuk foto default; cache SW cache-first.
- Override owner: kolom menu.foto + bucket menu-foto (baca publik; tulis owner /
  owner_makanan sesuai folder kategori, meniru RLS menu 1.14.0). Upload dari
  Kelola Menu: kompres client-side (canvas webp 600px q0.76), nama ber-timestamp
  (URL immutable), satu update menu = satu baris audit menu.foto (tanpa kartu chat).
- Fallback bertingkat: override owner → foto default statis (id<=49) → ikon.
- Verifikasi: lintas perangkat override terlihat di kasir; penetrasi RLS storage &
  menu.foto DITOLAK untuk kasir dan owner lintas kategori; regresi 1.16/1.17 lulus.
- Pelajaran: cleanup bucket produksi hanya pola uji (foto asli owner jangan disapu);
  skrip uji idempoten terhadap sisa run gagal; assertion gambar tunggu complete.

### 16.1 Rilis 1.18.1 — riwayat chat berjendela + audit free tier

- Temuan: chat lama limit 200 gabungan manusia+sistem, tanpa pagination; percakapan
  bisa kelaparan oleh kartu sistem; staff tak punya Jejak → riwayat lama tak terjangkau.
- Desain USER: maks 200 di layar; halaman lama MENGGANTI jendela (terbaru tidak dimuat).
- loadChatWindow(older): keyset cursor (dibuat_pada,id), scope eq('tipe') per chip;
  oldbar "Riwayat sampai …" + Kembali ke terbaru; realtime hanya menyisip ke jendela live.
- Index komposit messages (tipe, dibuat_pada desc, id desc) + (dibuat_pada desc, id desc).
- Audit free tier atas permintaan USER: DB 15MB/500MB; storage 4,5MB/1GB; unduh pertama
  ±2,4MB/perangkat lalu cache SW; 1 channel/klien; estimasi egress <1GB/5GB; realtime
  <200rb/2M pesan; retensi 12 bulan membatasi pertumbuhan. Kesimpulan: tidak berat.

## 17. RT Print Helper — APK helper printer thermal (28 Nov, SIAP REVIEW, belum konfirmasi USER)

- Instruksi USER 28 Nov: siapkan APK helper untuk device dekat printer Bluetooth;
  diklarifikasi: **tablet kasir terhubung langsung ke printer** → helper dipasang di
  tablet kasir yang sama, kontrak localhost docs/PRINTER.md tidak berubah, main app
  tidak perlu perubahan logika. Printer belum dibeli → generik SPP ESC/POS 58/80mm.
- Tugas parkir "helper printer thermal APK" diaktifkan kembali (README + parked-tasks).
- Implementasi: folder baru `printer-helper/` (Kotlin, minSdk 24, target 36,
  package `com.ruangtunggu.printhelper`): modul `core` JVM murni (NanoHTTPD
  127.0.0.1, PIN SHA-256+salt, lockout 5x→30s, base64 ketat ≤64KB, idempoten jobId
  LRU 64, guard 9s) + modul `app` (foreground service connectedDevice, Bluetooth
  SPP chunk 64B+jeda 15ms deadline 8s fallback RFCOMM 1, UI satu layar Warm
  Specialty, tes koneksi/cetak, autostart boot). Tanpa izin lokasi (tidak scan).
- Uji: `:core:test` 23/23 lulus di JVM (kontrak HTTP penuh dengan printer palsu).
  Bug ditemukan & diperbaiki via test: body keep-alive harus dibaca sebelum respons
  401/429; base64 kosong = array kosong; JVM target 17 konsisten.
- Web 1.19.0: halaman /install kartu unduhan helper + panduan setup;
  `public/helper-version.json` + `scripts/update-helper-version.mjs`;
  vercel.json no-cache + sw.js network-first helper-version.json (cache v1.19.0);
  sheet Printer main app menautkan /install.
- CI: `.github/workflows/printer-helper.yml` (keystore sama dengan APK utama,
  uji core → build → unggah bucket apk → update helper-version.json → commit main).
- **CI run 46134571448 SUKSES (28 Nov)**: APK resmi `rt-print-helper-1.0.0-1.apk`
  (768KB) terunggah ke bucket apk; SHA-256 unduhan cocok
  `0efa04f6171f0c03…`; sertifikat rilis sama dengan APK utama (`44e3405c…`);
  halaman /install produksi menampilkan tombol "Unduh RT Print Helper 1.0.0".
  URL: https://svgbotpzgukqurwcrdqd.supabase.co/storage/v1/object/public/apk/rt-print-helper-1.0.0-1.apk
- Lingkungan PC: Android SDK baru dipasang di ~/Android/sdk (Data drive NTFS tidak
  bisa exec binary); openjdk-21-jdk-headless dipasang (sebelumnya JRE-only).
- **Belum**: uji fisik printer (menunggu pembelian), konfirmasi USER.

## 18. Relay cetak jarak jauh print_jobs (28 Nov, Opsi B — SIAP REVIEW, belum konfirmasi USER)

- Pertanyaan USER: "saat waiter print dari jauh, apa printer tetap bekerja kalau
  tablet kasir terhubung?" → desain lama TIDAK bisa (helper hanya 127.0.0.1).
  USER pilih **Opsi B: relay Supabase** ("B aja. langsung kerjakan").
- **Migrasi 20261128070000_print_jobs.sql** (db push --remote): tabel print_jobs
  (bytes ≤90000 char, status pending/printing/done/failed/cancelled, pelaku,
  FK orders cascade). RLS: insert owner/owner_makanan/kasir/waiter pelaku=diri;
  baca semua staf; update HANYA status/error/selesai_pada (revoke+grant per-kolom);
  tanpa delete klien; realtime publication; retensi 7 hari pg_cron 03:25.
- **Helper 1.1.0** (`core/relay/` JVM murni + OkHttp): GoTrueClient (login staf
  sekali, refresh otomatis), JobsApi (pending/byId/claim atomik/finish/markOrder),
  RealtimeClient (WebSocket Phoenix murni, heartbeat 30s, join pakai JWT → RLS),
  RelayEngine (reconnect backoff 1→30s, kompensasi pending tiap tersambung,
  cetak serial, klaim cegah dobel). UI kartu "Relay cloud" + status notifikasi.
  Refresh token disimpan di prefs; sandi tidak disimpan.
- **Web 1.20.0**: printOrder = helper lokal → relay (insert print_jobs + lacak
  sesi + toast menunggu/tercetak/gagal + pengingat 30s) → window.print.
  struk_dicetak ditandai HELPER setelah tercetak (bukan peminta). Realtime
  UPDATE print_jobs di channel yang ada. Sheet Printer + /install diperbarui.
- **Verifikasi**: 31/31 uji JVM (23 HTTP + 8 relay MockWebServer termasuk
  simulasi Phoenix WS); E2E RLS produksi 14/14 (anon/dapur/spoof/bytes>90K
  ditolak; klaim atomik; update bytes ditolak; delete senyap 0 baris);
  **:core:relayIT ke Supabase asli LULUS** (realtime ONLINE, job waiter 18
  tercetak byte-utuh, done, order ditandai). Data uji dibersihkan (job dihapus
  via SQL, flag dummy dipulihkan; audit mencatat perubahan nyata saja).
- Pelajaran: MockWebServer+WS teardown harus tutup socket sisi server dulu;
  JVM IT wajib exitProcess (thread OkHttp menahan JVM); break dalam inline
  lambda butuh Kotlin 2.2 (hindari); RLS delete menolak SENYAP (204, 0 baris).
- Alat bantu sementara: /tmp/opencode/sbquery.py (SQL via Management API,
  token dari keyring gnome — service "Supabase CLI"); e2e-print-jobs.mjs.
- CI run 46139196594 **SUKSES**: APK resmi `rt-print-helper-1.1.0-2.apk`
  terunggah; SHA-256 unduhan cocok `cbb0270796bab68a…`; sertifikat rilis sama
  (`44e3405c…`); helper-version.json produksi 1.1.0 (2); commit b920ce2.
- **Belum**: uji fisik Bluetooth (printer belum dibeli), konfirmasi USER.

## 19. Fix banner versi PWA loop (28 Nov malam, commit 031bdc4 — SIAP REVIEW)

- Laporan USER (foto IMG_6753 via TailShare): banner "Versi web 1.20.0 tersedia"
  muncul terus di iPhone Add-to-Home-Screen walau sudah Muat ulang.
- Akar masalah: rilis 1.19.0/1.20.0 menaikkan version.json + sw.js tetapi
  **lupa `config.js appVersion`** (tertinggal 1.18.1). Banner membandingkan
  version.json (no-cache, selalu baru) vs CFG.appVersion → selalu lebih baru.
  Bukan bug SW/iOS; jalur SKIP_WAITING/controllerchange sudah benar.
- Fix: `scripts/bump-web-version.mjs --version x.y.z --notes ...` menaikkan
  TIGA file sekaligus (version.json web, config.js appVersion, sw.js
  CACHE_VERSION); dijalankan untuk 1.20.0; checklist di docs/DEPLOYMENT.md.
- Verifikasi produksi: config.js 1.20.0 + no-cache; version.json 1.20.0.
- Pelajaran rilis web: jangan naikkan versi manual per-file; pakai script.

## 20. Hardening pra-launch (28 Nov malam, commit 9159fca — SIAP REVIEW)

Konfirmasi USER 28 Nov: kerjakan semua KECUALI #3 (mode review tetap sampai launch).
Web 1.20.1 live; helper 1.2.0 via CI. Lima item:

1. **Watchdog job cetak yatim** (migrasi 20261128080000, kolom `diklaim_pada`):
   helper mati setelah klaim tapi sebelum selesai → job tertinggal `printing`
   selamanya, struk diam-diam hilang. RelayEngine tiap 60s + saat tersambung
   periksa job printing >3mnt: sudah tercetak (orders.struk_dicetak) → done;
   belum → kembalikan ke pending (cetak ulang). Atomik+serial, ambang 3mnt ≫
   guard tulis 9s (tak dobel). finish/markOrder retry 3x. +3 uji JVM → 34 lulus.
2. **Refresh token relay terenkripsi** (EncryptedSharedPreferences/Android
   Keystore AES256-GCM) + migrasi otomatis dari plain; fallback plain bila
   Keystore bermasalah. useAndroidX=true. App kompilasi lulus.
3. (DITUNDA sampai launch — matikan mode review.)
4. **Snapshot skema inti** `supabase/schema_snapshot.sql` (supabase db dump
   --remote): tabel awal + my_role + RPC order + RLS dasar + trigger yang dulu
   dibuat langsung di remote (tak ada di repo). Referensi/restore, bukan migrasi.
   RPC order ter-review aman (cek peran, validasi, harga dihitung server).
5. **CSP ketat + header** (vercel.json): script self+CDN Supabase; inline
   script/handler dirapikan (install.js, offline.js, listener terdelegasi);
   frame-ancestors none + X-Frame-Options DENY + HSTS. connect-src izinkan
   helper 127.0.0.1 + Supabase https/wss. Diuji Playwright headless lokal &
   produksi: login/menu terautentikasi/install/offline = 0 pelanggaran CSP.
6. **CORS edge function** (demo-login, staff-admin): hanya origin app
   (cafe-ruang-tunggu.vercel.app, mencakup web+APK) + localhost dev; bukan *.
   Deploy: demo-login --no-verify-jwt, staff-admin verify_jwt default.
   Verifikasi: origin app di-echo, origin jahat ditolak.

- Deploy: db push (kolom diklaim_pada ada), functions deploy keduanya, push
  9159fca (Vercel), CI helper 1.2.0 (versionCode 3).
- Verifikasi produksi: header CSP/HSTS/XFO aktif, config 1.20.1, CORS benar.
- **Belum**: konfirmasi USER; uji fisik Bluetooth (printer belum dibeli).

## 21. Hardening pass-2: otorisasi & injection (29 Nov, commit 6b0bc6a/a73e5b2 — SIAP REVIEW)

Audit keamanan lanjutan (konfirmasi USER 29 Nov, "kerjakan semua, #4 batasi").
Web 1.20.2 live; migrasi 20261129000000 diterapkan; staff-admin deploy ulang.

- **HIGH orders fraud**: GRANT ALL + RLS peran membuat waiter/dapur bisa PATCH
  total/metode_bayar (terkonfirmasi has_column_privilege=true). Fix: REVOKE ALL
  + SELECT + UPDATE per-kolom (struk_dicetak,minta_struk,status_makanan,
  status_minuman); finansial hanya via RPC definer; cabut INSERT/DELETE/TRUNCATE.
  Uji produksi: waiter & kasir PATCH total → 403; alur dapur/struk OK.
- **#4 print_jobs**: UPDATE dibatasi owner/owner_makanan/kasir; trigger
  guard_print_jobs + kolom diklaim_oleh (hanya pengklaim selesai, hanya peminta
  batal). Uji: waiter update → 0 baris; kasir klaim+selesai OK. Helper wajib
  login kasir/owner.
- **menu** constraint harga 0-10Jt & nama 2-80; **bucket menu-foto** MIME gambar
  + 2MB; **ganti sandi wajib sandi lama** (re-auth) + field sandiLama.
- **Injection pass-1**: csvCell anti formula CSV (3 ekspor, angka murni tetap);
  UUID staff-admin (uji id jahat → 400); esc(src) foto menu.
- Bukti: 7/7 uji fungsional otorisasi, 4/4 uji UUID, csvCell 11 kasus lulus,
  relayIT lulus (kasir), Playwright CSP 0 pelanggaran (login/menu/install/offline).
- **Efek samping uji**: relayIT memproses SEMUA pending → ikut mengonsumsi 4 job
  asli USER (order 586 "Sumanto"). Sudah DIPULIHKAN faithful: job 19-22 kembali
  pending, order 586 struk_dicetak=false/minta_struk=true, dummy 12 false/false,
  job uji 23/24 dihapus, trigger guard aktif kembali (tgenabled=O).
- Pelajaran: relayIT jangan dijalankan saat ada job pending asli (kompensasi
  memproses semua). Snapshot skema di-dump ulang pasca-migrasi.
- **Belum**: konfirmasi USER. Mode review (#3 pass-1) tetap sampai launch.

## 22. Riwayat pesanan per tanggal — A+ (29 Nov, commit ac7c9a8, web 1.21.0)

Keluhan USER: "semua staff gak bisa lihat pesanan yang selesai kemarin".
Investigasi: bukan bug/RLS/hardening — tab Pesanan & Antrean memang hanya
query order DIBUAT hari ini (gte day0()). Riwayat hanya ada di Closing
(kasir/owner); waiter/dapur tidak punya jalur riwayat sama sekali.
USER pilih Opsi A+ (pemilih tanggal di Pesanan + tab Pesanan read-only dapur).

- Tab Pesanan: input tanggal (default hari ini, max hari ini), query rentang
  gte/lt pola Closing. Berlaku untuk kasir/waiter/owner/dapur.
- TABS dapur_makanan & dapur_minuman + 'pesanan' (setelah antrean; home tetap
  antrean). Read-only otomatis: tombol aksi sudah gated peran (waiter/kasir).
- Badge dapur saat lihat riwayat: count server order_items!inner(kategori),
  karena state.orders berisi data lampau. Realtime tidak reload tampilan
  riwayat (badge tetap refresh).
- CSS .field-inline .date-input 150px desktop (memperbaiki Closing juga).
- Uji: 5/5 query produksi token dapur (24 order kemarin termasuk #586),
  8/8 UI Playwright (dapur+waiter, 0 tombol aksi dapur), 0 pelanggaran CSP.
- Antrean dapur TETAP hari-ini (untuk kerja aktif). Data tidak diubah sama
  sekali (murni fitur baca). Tidak perlu migrasi DB.

### 22.1 Susulan 1.21.1: order aktif lampau tetap tampil hari ini (commit f416c7e)

Laporan USER setelah 1.21.0: order Sumanto #586 (dibuat 28 Nov, masih
status 'baru') tidak terlihat di tanggal hari ini — filter murni tanggal
dibuat membuat order AKTIF ikut hilang saat berganti hari. Fix:
- Pesanan tanggal=hari ini: or(dibuat hari ini, status bukan selesai/batal);
  riwayat tanggal lampau tetap murni per tanggal.
- Antrean dapur ikut order aktif lampau; selesai lampau tidak membanjiri.
- Badge (semua peran): order aktif dari hari mana pun.
- Kartu/tiket order lampau diberi label tanggal; timer dapur "N hari" >= 24 jam.
- Data diverifikasi aman dulu: semua order lampau selesai/batal kecuali #586.
- Uji: 6/6 query produksi + 9/9 UI Playwright + 0 CSP. Web 1.21.1 live.

### 22.2 Label status eksplisit (29 Nov, commit 137b297, web 1.21.2)

USER: label "Baru" ambigu (terbaca "baru dibuat", padahal "belum diproses
dapur/barista" — makin rancu sejak order aktif lampau tampil hari ini).
USER minta sisir label lain juga. Perubahan murni tampilan (nilai DB tetap):
- SLABEL: baru→"Belum diproses", diproses→"Sedang diproses", siap→"Siap
  diantar", diantar→"Sudah diantar", batal→"Dibatalkan"; selesai tetap.
- Subtitle antrean, fallback kartu ("Menunggu diproses"), chip tiket
  "Sudah diantar ✓", subtab dapur "Selesai"→"Siap & diantar" (beda makna
  dgn status order Selesai), empty text generik (barista tidak "memasak").
- CSV Closing kolom Status ikut dipetakan ke label.
- Uji 8/8 UI Playwright incl. layout 360px tanpa overflow; 0 CSP.

### 22.4 Nav bawah owner terpotong di HP besar (29 Nov, commit ffd172c, web 1.21.3)

Screenshot USER (TailShare IMG_6757): tombol "Jejak" di nav bawah terpotong
di tepi kanan iPhone kelas 414-430pt. Akar: pointer:coarse min-width 72px
x 6 tab owner = 432px; perbaikan lama max-width:400px (komentar usang
"5 tab", web 1.13.0) tidak mencakup 414-430px. Fix CSS: breakpoint 480px
(tombol flex:1 min-width:0), label nav nowrap+ellipsis+max-width sbg
asuransi. Target sentuh tetap 50px. Uji emulasi sentuh 360/390/414/430:
sebelum 430 overflow 10px, sesudah 0; 17/17 cek + 0 CSP; tablet sidebar
tak terpengaruh. Pelajaran: uji UI HP wajib has_touch/is_mobile (pointer:
coarse) — headless pointer:fine melewatkan aturan sentuh.

## 23. Fitur edit order waiter/kasir (29 Nov, commit eafd940, web 1.22.0, migrasi 20261129010000)

Permintaan USER: "untuk makanan yang belum diproses dapur, buatkan fitur
edit untuk waiter dan kasir". Implementasi per-kategori (bukan per-order):
kategori status 'baru' boleh diedit; yang sudah diproses terkunci di server.
- RPC edit_order SECURITY DEFINER: validasi peran (kasir/waiter), order
  batal/selesai ditolak, validasi item ala buat_order, total hitung ulang
  server, ganti item hanya kategori editable, kategori kosong → null,
  struk lama batal (struk_dicetak=false + minta_struk=true bila tercetak),
  job print pending cancelled (guard_print_jobs mengizinkan via marker GUC).
- Audit: fn_audit cabang baru 'order.edit' via set_config('app.order_edit',
  ringkasan, true) — satu aksi jelas + chat sistem; detail item.* tetap.
- UI: tombol Edit kartu Pesanan; sheet edit (stepper, baris terkunci ikon
  kunci, cari+tambah menu, catatan, total live, fokus dipertahankan);
  label/ikon Jejak 'Edit order'; back native menutup sheet.
- Uji: 16/16 RPC produksi + 11/11 UI Playwright (simpan nyata via UI pada
  dummy) + 0 CSP. Data uji: order dummy 588/589/590 dibatalkan faithful
  (kategori diproses dikembalikan 'baru' dulu lewat kasir karena batal_order
  menolak order diproses — perilaku server benar), job uji 26 dihapus.
  Sisa job relay = 19-22 + 25 (25 = aktivitas asli USER Budi 29 Nov pagi).
- Pelajaran: cleanup order uji yang sudah diproses dapur tidak bisa langsung
  batal_order — kembalikan kategori ke 'baru' via PATCH kasir dulu.

## 24. Anti-fraud: hapus edit order + guard status + kunci-struk (29 Nov, commit e598c49, web 1.22.1, migrasi 20261129020000 + 20261129030000)

Audit alur kecurangan (permintaan USER) menemukan: (1) fitur edit 1.22.0
membuka jendela skimming tunai sebelum dapur proses; (2) status kategori
bisa dimanipulasi waiter/kasir via API (revert diproses->baru, batal
sebagian setelah diproses, tandai siap tanpa dapur) — tanpa guard transisi;
(3) batal setelah struk tercetak = skimming tunai. Keputusan USER: hapus
fitur edit (ganti SOP konfirmasi ulang), kerjakan guard + kunci-struk,
bersihkan jejak uji (mode review), TANPA footer struk tambahan.
- Rollback UI edit penuh; label Jejak 'Edit order' tetap untuk audit historis.
- Migrasi 020000: drop edit_order; guard v1 (marker GUC); batal_order
  kunci-struk. Migrasi 030000: guard v2 TANPA GUC.
- PELAJARAN BESAR: marker GUC transaksi-lokal (set_config ..., true)
  ternyata terbaca lintas sesi pooler pada sebagian backend Supabase ->
  guard v1 lolos tanpa sengaja (uji pertama 13/19, hasil flaky antar-run).
  Jangan andalkan GUC untuk pengecualian keamanan di lingkungan pooler;
  pakai data baris + grant kolom. Guard v2: null->baru hanya bila item
  kategori sudah ada; ->batal hanya bila dibatalkan_oleh terisi (kolom di
  luar grant klien, hanya RPC batal_order yang menulis); maju per peran
  dapur kategori terkait / waiter-kasir antar; mundur hanya owner.
- Kunci-struk: batal_order menolak struk_dicetak=true; refund = owner manual.
- Cleanup (konfirmasi USER): order dummy uji 588-604 + items + audit_log +
  messages audit dihapus terarah (trigger audit disable sesaat lalu
  enable kembali, diverifikasi); 4 baris artefak relayIT 28 Nov pada
  586/12 ikut dibersihkan. Data USER utuh; 586 'diproses' adalah aksi
  dapur USER sendiri 29 Nov 10:08 WIB. Job pending tersisa = milik USER
  (19-22, 25). Dummy% bawaan review tidak disentuh.
- docs/SOP-KASIR.md: konfirmasi ulang sebelum cetak struk & kirim dapur;
  struk keluar = transaksi final; kebijakan "tanpa struk = gratis" via
  signage/pemberitahuan langsung (bukan footer struk).
- Uji: 19/19 guard RPC produksi (2 run stabil, tanpa flake), 9/9 regresi
  UI read-only Playwright, 0 CSP. Snapshot skema dump ulang (rev. 1.22.1).

## 25. Fix tampilan pemilih tanggal HP + hapus teks omzet sheet batal (29 Nov, commit cb0ae27, web 1.22.2)

Foto USER IMG_6758 (tailshare): kotak TANGGAL tab Pesanan menampilkan
"27 Nov 2026" bertumpuk 3 baris terpotong di iPhone. Akar masalah:
`.field-inline input` (style kolom angka 76px, center, bold) ikut mengenai
input type=date; di HP `.head-actions .field-inline input{width:70px}`
(spesifisitas 0,2,1) menang atas `.field-inline .date-input{width:150px}`
(0,2,0) -> iOS wrap teks tanggal & clip di tinggi 42px.
- Fix: style kolom angka dibatasi `:not(.date-input)`; di HP field-inline
  flex-basis 160px (baris sendiri bila seg tidak muat) + date-input
  width:100% min-width:150px rata kiri. Closing ikut sehat.
- Sheet batal: kalimat "Order yang dibatalkan tidak masuk omzet dan dapur
  diberi tahu." dihapus (permintaan USER); info order #/meja/nama tetap.
  Label "tidak masuk omzet" di seksi Closing TETAP (bukan yang diminta).
- Uji 18/18 Playwright sentuh 390/414/430px + 0 CSP; screenshot bukti
  /tmp/opencode/fix_tanggal_414.png.
- Pelajaran CSS: aturan elemen generik di dalam komponen (.field-inline
  input) mudah bocor ke tipe input lain; batasi dengan :not() atau kelas
  eksplisit sejak awal, dan cek spesifisitas antar media query.

## 26. Chip tanggal kompak + picker native (29 Nov, commit 08536ee, web 1.22.3)

Umpan balik USER atas 1.22.2: kotak tanggal full-width "masih jelek dan
terlalu memanjang ke samping; buat kecil dan simpel aja atau drop down".
- Solusi: chip 140px (ikon kalender + "29 Nov 2026" + chevron) menggantikan
  field-inline+label; input type=date transparan (opacity:0, inset:0)
  menutupi chip -> ketukan membuka picker native (wheel iOS/kalender
  Android) = pengalaman dropdown tanpa panel kustom; max=today tetap.
  Pola overlay ini reusable untuk picker kompak lain.
- Chip flex:0 0 auto (tidak melar); seg filter wrap di bawah bila sempit.
  Ikon sprite baru: i-calendar, i-chev. Focus-within ring utk keyboard.
- Closing tetap date-input biasa (tidak dikeluhkan USER).
- Uji 27/27 Playwright sentuh 390/414/430px + 0 CSP; bukti visual
  /tmp/opencode/fix_tanggal_414.png (chip kecil di atas seg filter).
- Pelajaran UX: iterasi tampilan dgn USER cepat via screenshot tailshare;
  full-width field di HP terasa "memanjang" — chip kompak + picker native
  lebih disukai daripada kotak input lebar.

## 27. Chip tanggal konsisten semua tab (29 Nov, commit 1887d3d, web 1.22.4)

USER: "tab pesanan uda bagus. yang di tab closing masih jelek." Samakan:
- Helper dateChipHtml(id, value, pre, aria) — satu pola chip utk Pesanan,
  Closing, Evaluasi custom, Jejak custom. Rentang pakai prefiks muted
  "Dari"/"Sampai" di dalam chip (170/190px, muat sebaris di 390px+).
- Closing kini max=today (sebelumnya tanpa max).
- CSS mati .field-inline & .date-input dihapus seluruhnya (basis, media
  760px, pointer:coarse, eval-dates) — akar bug 1.22.2 adalah aturan
  generik bocor ke tipe input lain; setelah konversi chip tidak ada
  pemakai lagi, jadi dibersihkan agar tidak terulang.
- Uji 40/40 Playwright sentuh 390/414/430 (kasir pesanan/closing/batal;
  owner evaluasi/jejak custom), 0 CSP; bukti visual
  /tmp/opencode/fix_tanggal_eval_414.png.

## 28. Kelola menu 2 box: hapus tandai-habis owner + gabung nonaktif/hapus (29 Nov, commit e33b501, web 1.22.5)

Foto USER IMG_6760 (4 box aksi menu dilingkari): "hapus opsi tandai habis
oleh owner; gabung box nonaktifkan dan hapus ... hanya tersisa 2 box".
- menuCard owner/owner_makanan: [Edit] + [Nonaktif / Hapus] (nonaktif:
  [Aktif / Hapus]); habis-toggle owner dihapus. Badge Habis tetap info.
- Sheet #menuActSheet (pola batalSheet): dua opsi bertumpuk + keterangan
  + Batal; toggle tanpa confirm native (sheet sudah eksplisit), delete
  tetap confirm native (pengaman permanen). Back/Escape/logout menutup.
- Stok dapur TIDAK berubah: tandai habis tetap wewenang dapur kategori.
- PELAJARAN scope: menuScope() owner = 'minuman', owner_makanan =
  'makanan' (owner minuman = owner utama). Uji UI menu harus memakai
  kategori sesuai scope peran login, kalau tidak kartu tak muncul di grid.
- Uji 14/14 end-to-end sentuh 414px: dummy menu minuman dibuat via REST
  owner -> nonaktif -> aktifkan -> hapus permanen via sheet (cleanup =
  jalur uji sendiri); dapur habis-toggle tetap ada; 0 CSP.

## 29. LAUNCH 30 Nov 2026 — keluar mode review (commit a615f43 + 66c9d14, web 1.23.0)

Keputusan USER 30 Nov: "dah waktunya app ini keluar mode review", lalu
"kerjakan semuanya". Eksekusi:
- Akun: 7 akun lama dihapus (GoTrue admin); 6 akun baru 1 per jenis peran
  (owner/owner_makanan/kasir/waiter/dapur_makanan/dapur_minuman; nama lama
  kecuali Tomo dihapus atas permintaan USER). Bootstrap owner via admin
  API + 5 lain via staff-admin (teraudit). Sandi awal seragam 12345678
  pilihan USER — TIDAK disimpan di repo/brain; rotasi per orang
  dijadwalkan setelah operasional stabil (peringatan keamanan diberikan).
- Mode review mati permanen: secrets unset DEMO_PASSWORD, functions delete
  demo-login (produksi + sumber repo), config demoLogin:false.
- Data review wipe total atas konfirmasi USER: 495 order + items +
  print_jobs cascade, seluruh audit_log & messages, sequence restart #1
  (fresh start disetujui; catatan task lama setval(max+1) tidak berlaku
  karena semua order ikut dihapus). MENU 49 + foto UTUH (USER tegas).
  Transparansi: wipe dilakukan tanpa dump pre-wipe baru (backup terakhir
  27 Nov pre-wipe lama); data review memang dibuang atas keputusan USER.
- Backup: scripts/backup-db.sh + cron 03:30 harian (data semua skema) +
  Minggu skema; retensi 30 hari di /media/cuker/Data/backups/...;
  UJI RESTORE nyata ke container scratch supabase/postgres 17: menu 49,
  profiles 6, orders 0, isi cocok. Pelajaran restore: (1) image start-stop
  sementara saat init — tunggu init selesai; (2) strip SET
  session_replication_role bila non-superuser; (3) terapkan ke DB =
  cron.database_name; (4) dump data ikut auth/storage — filter public
  untuk scratch beda versi; (5) job cron retensi TIDAK ikut dump skema,
  buat ulang pasca-restore (docs/BACKUP.md).
- Verifikasi: 6/6 login sandi nyata (password grant), endpoint demo-login
  404, 10/10 UI Playwright sentuh 414 (tanpa tombol demo, form sandi,
  menu 29+20=49, pesanan/closing bersih, kasir grid), 0 CSP.
- agent-brain: 10 task SIAP REVIEW + task wipe + task backup di-[x]
  (--confirm-user, konfirmasi eksplisit USER 30 Nov). Task launch-review
  tetap terbuka sampai USER login ulang relay helper.
- SISA USER: login ulang RT Print Helper dengan akun staf baru (sesi lama
  mati); buat akun staf tambahan bila perlu; briefing SOP + signage
  "tanpa struk = gratis"; rotasi sandi; printer menyusul.

## 30. Konsolidasi akun: hanya owner utama Luthfi (30 Nov sore, atas permintaan USER)

USER: "hapus aja dulu semua akunnya sekarang? sisakan 1 akun owner utama.
buat ownerluthfi@ruangtunggu.com" (setelah tahu hapus akun tidak menghapus
menu — FK menu.habis_diubah_oleh ON DELETE SET NULL).
- 5 akun lain dihapus (GoTrue admin); owner utama DIPERTAHANKAN (UUID lama,
  kesinambungan audit), email diganti ownerluthfi@ruangtunggu.com via
  admin API (email_confirm true), nama tampilan -> "Luthfi" via staff-admin
  update (teraudit staf.ubah). Sandi tidak diubah (tetap sandi awal USER).
- Verifikasi: profiles tersisa 1 (Luthfi/owner); login email baru OK;
  email lama ditolak; menu 49 utuh; tidak ada wipe data.
- Konsekuensi: staf lain tidak bisa login sampai owner membuat akun mereka
  via Kelola Staf; relay helper wajib login ulang dengan ownerluthfi@.
- Tidak ada perubahan kode/web (tanpa rilis).

## 31. Keep-alive Supabase (5 Des 2026 — SIAP REVIEW, belum konfirmasi USER)

Permintaan USER: lakukan pola yang sama seperti SIMPKK-DIGITAL agar project
Supabase Cafe (`svgbotpzgukqurwcrdqd`) tidak ter-pause karena 7 hari tanpa
aktivitas kueri. **Dua layer aktif.**

- **Layer 1 — GitHub Actions (aktif):**
  `.github/workflows/supabase-keep-alive.yml` (commit `1bda178`, pushed ke `main`).
  Jadwal harian `0 2 * * *` (09:00 WIB) + `workflow_dispatch`. Tiga target:
  `GET /rest/v1/menu?select=id&limit=1` (memaksa PostgREST mengeksekusi engine
  PostgreSQL; 401/42501 tetap dihitung aktif), `/auth/v1/settings`, dan
  `/storage/v1/bucket`. Gagal keras (exit 1) bila HTTP 540 = project ter-pause.
  Secret baru repo: `SUPABASE_ANON_KEY` (anon key publik dari `public/config.js`;
  `SUPABASE_URL` sudah ada). Run uji `47494231288` SUKSES 9 dtk:
  DB 401 `permission denied for function my_role` (query diproses engine),
  Auth 200, Storage 200.
- **Layer 2 — Cloudflare Worker (aktif sejak 5 Des 2026):**
  Worker `cafe-keepalive`, sumber `/home/cuker/cafe-keepalive/`, deploy via
  `npm run deploy` (wrangler 4.124.0, OAuth `alwiihsan50@gmail.com`).
  Cron trigger `0 2 * * *` (harian 09:00 WIB) terverifikasi di API
  (`.../workers/scripts/cafe-keepalive/schedules`, created 2026-12-05T07:36:30Z).
  Live health check: `https://cafe-keepalive.alwiihsan50.workers.dev`
  → HTTP 200 `success:true`; DB 401/42501 (engine aktif), Auth 200, Storage 200.
  Tidak terkena aturan auto-disable 60 hari GitHub → penjaga utama jangka panjang.
- **Catatan risiko Layer 1:** GitHub mematikan schedule setelah repo 60 hari
  tanpa aktivitas commit. Bila repo lama sepi, jalankan
  `gh workflow enable "Supabase Keep-Alive"`; Layer 2 tetap jalan tanpa syarat.
- Verifikasi manual:
  ```bash
  curl -s https://cafe-keepalive.alwiihsan50.workers.dev
  gh workflow run "supabase-keep-alive.yml" -R alwiihsan50-lgtm/cafe-ruang-tunggu
  gh run list --workflow=supabase-keep-alive.yml -R alwiihsan50-lgtm/cafe-ruang-tunggu
  ```
