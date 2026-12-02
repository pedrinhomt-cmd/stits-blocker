<div align="center">
  <img src="assets/icon.png" alt="Stits Blocker Logo" width="96" height="96" />

  # Stits Blocker

  **Open-source Windows desktop focus guardian — block websites, `.exe` apps, and smartphones on your local Wi-Fi network.**

  [![License: MIT](https://img.shields.io/badge/License-MIT-06B6D4.svg)](LICENSE)
  [![Platform: Windows](https://img.shields.io/badge/Platform-Windows%2010%2F11-0284C7.svg)](#requirements)
  [![Python: 3.11+](https://img.shields.io/badge/Python-3.11%2B-8B5CF6.svg)](#running-from-source)

  **English** | [Português (Brasil)](README.pt-BR.md)
</div>

---

## Overview

**Stits Blocker** is a lightweight, local-first desktop application for Windows built with Python and CustomTkinter. It helps eliminate distractions by combining four layers of control in a single interface:

1. **Website & Social Media Blocker** — Atomically manages `C:\Windows\System32\drivers\etc\hosts`, expands common mobile/API subdomains (`m.`, `api.`, `web.whatsapp.com`, `youtu.be`, etc.), and runs an instant Windows DNS flush.
2. **Desktop Application Blocker (`.exe`)** — Monitors running processes in real time (`psutil`) to terminate blocked apps and optionally enforces outbound **Windows Firewall** rules.
3. **Local Wi-Fi DNS Server (Smartphones & LAN Devices)** — Runs an embedded UDP DNS server (`dnslib`) on port `53` so phones, tablets, and other devices on your Wi-Fi network share the exact same blocklist, with live query logs and counters.
4. **Focus / Pomodoro Mode & System Tray** — Timed focus sessions, Light/Dark/Windows appearance modes, automatic `hosts` backup/restore, and quick Block All / Unblock All controls from the system tray.

> **100% Local & Private:** No accounts, no cloud sync, no telemetry. All settings and backups are stored locally in `%LOCALAPPDATA%\StitsBlocker`.

---

## Features

- **One-click presets** for popular distractions: Instagram, Facebook, TikTok, YouTube, X (Twitter), WhatsApp Web, Reddit, Twitch, Netflix, Discord, Pinterest, betting sites, plus desktop apps (Discord, Telegram, Spotify, Steam, Roblox, Epic Games).
- **Custom domains & apps** with automatic URL normalization (paste any full URL like `https://www.instagram.com/reels/...` and it normalizes to `instagram.com`).
- **Process Guard + Firewall rules** to block desktop executables completely or cut their network access.
- **Built-in DNS server** forwarding allowed requests to `1.1.1.1` / `8.8.8.8` and blocking listed domains (and subdomains) across your local Wi-Fi.
- **Automatic safety backup** of your original Windows `hosts` file (`hosts.stits_original`) with one-click restoration.
- **System Tray background mode** so closing the window keeps protection active quietly near the clock.

---

## Requirements

- **OS:** Windows 10 or Windows 11 (Administrator / UAC privileges required for `hosts`, Firewall rules, and UDP port 53)
- **Python:** 3.11 or newer (only needed if running from source or building the `.exe`)

---

## Quick Start

### Option 1: Download Standalone Executable

Download the latest `StitsBlocker.exe` from the [Releases](https://github.com/pedrinhomt-cmd/stits-blocker/releases) page and run it. Windows will prompt for Administrator elevation (UAC).

### Option 2: Running from Source

```powershell
# 1. Clone the repository
git clone https://github.com/pedrinhomt-cmd/stits-blocker.git
cd stits-blocker

# 2. Create and activate a virtual environment
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# 3. Install dependencies
pip install -r requirements.txt

# 4. Launch Stits Blocker
python src/app.py
```

---

## Building the Windows `.exe`

Stits Blocker includes an automated PyInstaller build script:

```powershell
python build_exe.py
```

The standalone executable will be generated at `dist/StitsBlocker.exe` with native UAC manifest elevation (`--uac-admin`).

To regenerate the application icon assets (`assets/icon.ico` and `assets/icon.png`):

```powershell
python create_icon.py
```

---

## Blocking Sites on Smartphones (Wi-Fi DNS)

1. Open the **DNS Wi-Fi** tab in Stits Blocker and enable the **Local DNS Server**.
2. Note your PC's local IP address shown in the interface (for example, `192.168.1.100`).
3. On your smartphone's Wi-Fi settings (same network as your PC), switch DNS from Automatic to **Manual / Static** and set the Primary DNS to your PC's local IP.
4. Make sure Windows Firewall allows inbound UDP traffic on port `53` for your **Private** network profile.

> **Tip:** Only enable the local DNS server on trusted home/private networks.

---

## Architecture

```text
stits-blocker/
├── assets/
│   ├── icon.ico            # Multi-resolution Windows icon
│   └── icon.png            # PNG icon asset
├── src/
│   ├── app.py              # CustomTkinter GUI & main controller
│   ├── blocker_core.py     # Hosts file engine, URL normalization & DNS flush
│   ├── app_blocker.py      # Process watcher (psutil) & Windows Firewall rules
│   ├── dns_server.py       # Embedded UDP DNS server (dnslib)
│   ├── presets.py          # Curated one-click site & app presets
│   ├── security.py         # UAC elevation & hosts backup/restore
│   ├── storage.py          # Local JSON config persistence
│   └── tray.py             # System tray icon & menu (pystray)
├── build_exe.py            # Automated PyInstaller build script
├── create_icon.py          # Programmatic icon generator
├── StitsBlocker.spec       # Portable PyInstaller spec file
└── requirements.txt        # Python dependencies
```

---

## Security & Safety

- Stits Blocker only edits lines strictly enclosed between `# >>> STITS_BLOCKER_START >>>` and `# <<< STITS_BLOCKER_END <<<` in your `hosts` file, preserving any pre-existing custom entries.
- An automatic backup of your original `hosts` file is saved on first run in `%LOCALAPPDATA%\StitsBlocker\backups\hosts.stits_original`.
- Read [SECURITY.md](SECURITY.md) for details on privilege usage and how to report vulnerabilities.

---

## Contributing

Contributions are welcome! Please read [CONTRIBUTING.md](CONTRIBUTING.md) and our [Code of Conduct](CODE_OF_CONDUCT.md) before submitting a pull request.

---

## License

This project is licensed under the **MIT License** — see [LICENSE](LICENSE) for details.
