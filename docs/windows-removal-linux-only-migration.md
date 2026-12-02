---
title: "Migrasi Linux-Only (Windows Dihapus)"
description: "Rekam jejak penghapusan Windows 3 Des 2026 + backup + restore."
category: "🌐 2. Infrastruktur, Server & Jaringan Remote"
tags: [migrasi, linux-only, backup]
status: active
updated: 2026-12-02
---

# Migrasi Workstation: Dual-Boot → Linux-Only (Windows Dihapus)

> **Tanggal:** 2–3 Desember 2026 · **Status:** ✅ SELESAI & DIVALIDASI USER
> Ringkasan: Partisi Windows (MSR, C:, Recovery) di SSD dihapus total, partisi Linux `/`
> digeser & diperbesar menjadi SATU partisi besar. Sistem kini 100% Linux-only.

---

## 1. Latar Belakang

Workstation sebelumnya dual-boot **Linux Mint 22.3 (Zena)** + **Windows 11** pada SSD 256GB.
Partisi `/` Linux nyaris penuh (95%), Windows memakan ±155 GB. USER memutuskan **hapus Windows,
pakai Linux hanya**, dengan hasil akhir **satu partisi sistem besar** (Jalur A).

## 2. Kondisi Disk — Sebelum vs Sesudah

### SSD Sistem `/dev/sdb` (GPT, 238,5 GB — Wellcomm Master 256GB)
| Partisi | Sebelum | Sesudah |
| :--- | :--- | :--- |
| `sdb1` | EFI 100M (vfat) — GRUB `ubuntu` + folder `Microsoft` | ✅ EFI 100M — hanya `ubuntu` (`Microsoft` dihapus) |
| `sdb2` | Microsoft Reserved 16M | ❌ dihapus |
| `sdb3` | **Windows C: NTFS 154,8G** | ❌ dihapus |
| `sdb5` | Linux `/` ext4 82,7G (**95% penuh**) | ✅ **ext4 238,4G** (235G usable, sisa ±150G) — digeser & diperbesar |
| `sdb6` | Windows Recovery 870M | ❌ dihapus |

### HDD Data `/dev/sda` (465,8G — tidak diubah)
| Partisi | Isi | Status |
| :--- | :--- | :--- |
| `sda1` | `Data` NTFS 338G (Projects, Downloads, dll) | ✅ tetap NTFS, tidak disentuh |
| `sda2` | `VM_Storage` ext4 125G (VM CachyOS/fedora, backup) | ✅ tidak disentuh |

## 3. Proses Eksekusi

1. **Backup pengaman** — rsync `/home/cuker` + `/etc` + `dpkg --get-selections` + `docker-compose.yml`
   + baseline `BEFORE_STATE.txt` → **`/media/cuker/VM_Storage/backup_home_20261202/`** (±46 GB).
2. **Boot offline (wajib):** GParted Live via **Ventoy USB** — ruang bebas Windows berada DI KIRI
   partisi root, jadi root harus digeser (ext4 tidak bisa melebar ke kiri) → proses offline.
3. **GParted:** Delete `sdb2`/`sdb3`/`sdb6` → Move+Resize `sdb5` ke awal & perbesar sampai ujung disk → Apply.
4. **Post-boot cleanup:** `update-grub` (entri Windows hilang), `efibootmgr -b 0000 -B`
   (hapus "Windows Boot Manager"), hapus `/boot/efi/EFI/Microsoft`, hapus launcher
   `boot-to-windows.desktop`.
5. **UUID partisi tidak berubah** → GRUB, fstab, swapfile tetap berfungsi tanpa konfigurasi ulang.

## 4. Kebijakan & Kondisi Final (PENTING)

| Aspek | Status / Kebijakan |
| :--- | :--- |
| **Boot UEFI** | Hanya `Ubuntu` (Boot0002). Fallback `EFI/Boot/BOOTX64.EFI` = **shim GRUB** (bukan Windows). |
| **Kernel** | 7.0.0-**43** (sebelumnya berjalan) & 7.0.0-**44** (terbaru, auto-upgrade resolusi apt). Kernel tua (28–38,42) di-purge; `/boot` & `/lib/modules` bersih. |
| **Timeshift** | ⚠️ **DIMATIKAN TOTAL** (instruksi USER 3 Des): semua jadwal off, cron `timeshift-*` dinonaktifkan. **Snapshot manual** tetap tersedia: `sudo timeshift --create --comments "..." --tags W`. |
| **Exclude Timeshift** | `/home/**`, `/media/**`, `/mnt/**`, `/tmp/**`, `/var/lib/docker/**`, `/var/lib/containerd/**`, `/var/lib/libvirt/**`, `/root/**` — mencegah snapshot menyalin partisi Data & dirinya sendiri (penyebab HDD jebol 2 Des). |
| **fstrim (SSD TRIM)** | Aktif (`fstrim.timer`). |
| **MT5 Docker** | Container `exness-mt5` & `propfirm-mt5` **di-stop** (3 Des). Mulai lagi: `docker start exness-mt5 propfirm-mt5`. |
| **Disk `/`** | 235G, terpakai ±70G, free ±150G (33%). |

## 5. Restore / Recovery (Bila Perlu)

- **Data pribadi:** backup 46 GB di `/media/cuker/VM_Storage/backup_home_20261202/`
  (berisi `/home` + `/etc` + `BEFORE_STATE.txt`). Restore: `rsync -a /media/cuker/VM_Storage/backup_home_20261202/ /home/cuker/`.
- **Sistem telantar:** boot Ventoy USB → `gparted-live` (periksa partisi) atau ISO **Linux Mint live**
  (rescue / reinstall; data `/home` ditarik dari backup di atas).
- **GRUB rusak:** dari live Mint: `mount` partisi root → `grub-install` + `update-grub` (UUID tidak berubah).

## 6. Housekeeping Tertunda (Pending)

- [ ] **12 Des 2026:** evaluasi & (setelah konfirmasi USER) hapus backup `/home` 46 GB
      (`VM_Storage/backup_home_20261202`) — pengingat otomatis terpasang.
- [ ] Reboot uji sekali untuk pindah ke kernel 7.0.0-44 (opsional).
- [ ] `apt upgrade` ±147 paket tertunda (opsional, tidak mendesak).

---

**Last Updated By:** OpenCode (DeepSeek V4 Flash) · **Last Updated At:** 2026-12-03