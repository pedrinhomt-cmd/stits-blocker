<div align="center">

  <a href="https://github.com/pedrinhomt-cmd/stits-blocker/releases/latest">
    <img src="assets/banner.png" alt="Stits Blocker — Open-Source Windows Focus Guardian & Local Wi-Fi DNS Blocker" width="100%" />
  </a>

  <br />
  <br />

  [![CI Build](https://img.shields.io/github/actions/workflow/status/pedrinhomt-cmd/stits-blocker/ci.yml?style=for-the-badge&logo=githubactions&logoColor=white&label=CI%20Build)](https://github.com/pedrinhomt-cmd/stits-blocker/actions/workflows/ci.yml)
  [![Latest Release](https://img.shields.io/github/v/release/pedrinhomt-cmd/stits-blocker?style=for-the-badge&color=06B6D4&logo=github&logoColor=white)](https://github.com/pedrinhomt-cmd/stits-blocker/releases/latest)
  [![Downloads](https://img.shields.io/github/downloads/pedrinhomt-cmd/stits-blocker/total?style=for-the-badge&color=8B5CF6&logo=windows&logoColor=white)](https://github.com/pedrinhomt-cmd/stits-blocker/releases)
  [![License: MIT](https://img.shields.io/github/license/pedrinhomt-cmd/stits-blocker?style=for-the-badge&color=10B981)](LICENSE)
  [![Stars](https://img.shields.io/github/stars/pedrinhomt-cmd/stits-blocker?style=for-the-badge&color=F59E0B)](https://github.com/pedrinhomt-cmd/stits-blocker/stargazers)

  <br />

  [![Download for Windows](https://img.shields.io/badge/Download_StitsBlocker.exe-Windows_10%2F11-0284C7?style=for-the-badge&logo=windows11&logoColor=white)](https://github.com/pedrinhomt-cmd/stits-blocker/releases/latest/download/StitsBlocker.exe)
  [![Live Landing Page](https://img.shields.io/badge/Website_%26_Live_Simulator-GitHub_Pages-0F172A?style=for-the-badge&logo=githubpages&logoColor=22D3EE)](https://pedrinhomt-cmd.github.io/stits-blocker/)

  <p>
    <strong>English</strong> &nbsp;•&nbsp;
    <a href="README.pt-BR.md">Português (Brasil)</a>
  </p>

  <p>
    <a href="#-why-stits-blocker">Why Stits Blocker?</a> &nbsp;·&nbsp;
    <a href="#-interface-preview">Preview</a> &nbsp;·&nbsp;
    <a href="#-how-it-works">Architecture</a> &nbsp;·&nbsp;
    <a href="#-quick-start">Quick Start</a> &nbsp;·&nbsp;
    <a href="#-blocking-smartphones-on-wi-fi">Wi-Fi Mobile DNS</a> &nbsp;·&nbsp;
    <a href="#-roadmap">Roadmap</a>
  </p>

</div>

---

## ✨ What is Stits Blocker?

**Stits Blocker** is a fast, **100% local, open-source** focus guardian for Windows. Instead of relying on fragile browser extensions that can be bypassed in incognito mode or another browser, Stits Blocker works at the **OS and local network level** — blocking distracting websites, desktop `.exe` applications, and even smartphones connected to your Wi-Fi from a single desktop interface.

> [!IMPORTANT]
> **Zero cloud. Zero accounts. Zero telemetry.** Every rule, log, and backup stays exclusively on your PC (`%LOCALAPPDATA%\StitsBlocker`).

---

## 🖥️ Interface Preview

<div align="center">
  <img src="assets/preview.png" alt="Stits Blocker Desktop Interface Preview" width="96%" />
</div>

---

## ⚡ Why Stits Blocker?

| Capability | **Stits Blocker** | Browser Extensions | Manual `hosts` Editing |
| :--- | :---: | :---: | :---: |
| Works across **all browsers** & incognito mode | ✅ | ❌ | ✅ |
| Auto-expands mobile & API subdomains (`m.`, `api.`, `youtu.be`) | ✅ | ⚠️ Partial | ❌ Manual |
| Instant Windows DNS cache flush | ✅ | ❌ | ❌ Manual |
| Blocks **desktop `.exe` apps** (Process Guard + Windows Firewall) | ✅ | ❌ | ❌ |
| Blocks **smartphones & tablets on Wi-Fi** (built-in DNS `:53`) | ✅ | ❌ | ❌ |
| One-click presets & **Focus / Pomodoro timer** | ✅ | ⚠️ Partial | ❌ |
| Automatic `hosts` backup & one-click restore | ✅ | N/A | ❌ |
| 100% local, open-source & free (MIT) | ✅ | ⚠️ Varies | ✅ |

---

## 🛡️ Core Capabilities

<table>
  <tr>
    <td width="50%" valign="top">
      <h3>🌐 Website & Social Media Blocker</h3>
      <p>Atomically writes managed rules inside <code>C:\Windows\System32\drivers\etc\hosts</code>, normalizes pasted URLs automatically, expands common subdomains, and flushes Windows DNS immediately.</p>
    </td>
    <td width="50%" valign="top">
      <h3>💻 Desktop App Blocker (.exe)</h3>
      <p>Monitors running processes in real time via <code>psutil</code> to close blocked apps automatically and supports outbound <strong>Windows Firewall</strong> rules per executable.</p>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h3>📡 Embedded Wi-Fi DNS Server</h3>
      <p>Runs a lightweight UDP DNS server (<code>dnslib</code>) on port <code>53</code> so smartphones and devices on your Wi-Fi inherit your blocklist, while forwarding clean traffic to <code>1.1.1.1</code> / <code>8.8.8.8</code>.</p>
    </td>
    <td width="50%" valign="top">
      <h3>⏱️ Focus Mode, Themes & System Tray</h3>
      <p>Includes a built-in Focus/Pomodoro timer, Light/Dark/System themes, live activity logs, automatic <code>hosts</code> backups, and quick Block/Unblock All tray controls.</p>
    </td>
  </tr>
</table>

---

## 🧩 Built-in One-Click Presets

| Category | Included Presets |
| :--- | :--- |
| **Social Media** | Instagram, Facebook & Messenger, TikTok, X (Twitter), Reddit, Pinterest |
| **Video & Streaming** | YouTube (+ `m.youtube.com`, `youtu.be`, `music.youtube.com`), Twitch, Netflix |
| **Messengers** | WhatsApp Web, Discord Web |
| **Betting & Gambling** | Betting & casino presets (`bet365.com` & customizable custom domains) |
| **Desktop Apps (`.exe`)** | Discord, Telegram, Spotify, Steam, Roblox Player, Epic Games Launcher |

---

## 🏗️ How It Works

```mermaid
flowchart LR
    UI["Stits Blocker GUI<br/>(CustomTkinter + Tray)"] --> HOSTS["Hosts Core Engine<br/>(0.0.0.0 + DNS Flush)"]
    UI --> GUARD["App Blocker<br/>(Process Guard + Firewall)"]
    UI --> DNS["Local DNS Server<br/>(UDP :53 via dnslib)"]

    HOSTS --> PC["Windows PC<br/>(All Browsers)"]
    GUARD --> APPS["Desktop Apps<br/>(.exe Blocked)"]
    PHONE["Smartphones & Tablets<br/>(Same Wi-Fi)"] --> DNS
    DNS -- "Blocked Domain" --> DROP["0.0.0.0 / Blocked"]
    DNS -- "Allowed Domain" --> UP["Upstream DNS<br/>(1.1.1.1 / 8.8.8.8)"]
```

---

## 🚀 Quick Start

### Option 1 — Download Ready-to-Use `.exe` (Recommended)

1. Download **`StitsBlocker.exe`** from the [Latest Release](https://github.com/pedrinhomt-cmd/stits-blocker/releases/latest).
2. *(Optional)* Verify integrity using the published `StitsBlocker.exe.sha256` checksum:
   ```powershell
   Get-FileHash .\StitsBlocker.exe -Algorithm SHA256
   ```
3. Run `StitsBlocker.exe` and accept the Windows Administrator (UAC) prompt.

### Option 2 — Run from Source (Python 3.11+)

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

### Option 3 — Build Your Own `.exe`

```powershell
python build_exe.py
```

The standalone executable is generated at `dist/StitsBlocker.exe` with native Windows UAC elevation (`--uac-admin`).

---

## 📱 Blocking Smartphones on Wi-Fi

1. Open the **Wi-Fi DNS (Mobile)** tab in Stits Blocker and turn on the **Local DNS Server**.
2. Check your PC's local IP displayed in the sidebar/panel (for example, `192.168.1.100`).
3. On your smartphone's Wi-Fi settings (connected to the same network), set DNS to **Manual / Static** and enter your PC's local IP as the Primary DNS.
4. Allow inbound **UDP port `53`** in Windows Firewall for your **Private** network profile.

> [!TIP]
> Only enable the local DNS server on trusted home or private networks.

---

## 📂 Project Structure

```text
stits-blocker/
├── .github/
│   ├── ISSUE_TEMPLATE/     # Bug report & Feature request forms
│   └── workflows/          # Automated CI validation & Windows .exe Release builds
├── assets/
│   ├── banner.png          # Repository hero & GitHub social preview (1280x640)
│   ├── preview.png         # Desktop interface showcase
│   ├── icon.ico            # Multi-resolution Windows icon
│   └── icon.png            # PNG icon asset
├── src/
│   ├── app.py              # CustomTkinter GUI & main application controller
│   ├── blocker_core.py     # Hosts file engine, URL normalization & DNS flush
│   ├── app_blocker.py      # Process watcher (psutil) & Windows Firewall rules
│   ├── dns_server.py       # Embedded UDP DNS server (dnslib)
│   ├── presets.py          # Curated one-click site & app presets
│   ├── security.py         # UAC elevation & hosts backup/restore
│   ├── storage.py          # Local JSON configuration persistence
│   └── tray.py             # System tray icon & menu (pystray)
├── build_exe.py            # Automated PyInstaller build script
├── create_icon.py          # Programmatic icon generator
├── StitsBlocker.spec       # Portable PyInstaller spec file
└── requirements.txt        # Python dependencies
```

---

## 🗺️ Roadmap

- [x] Atomic Windows `hosts` blocker with subdomain expansion & DNS flush
- [x] Desktop `.exe` process guard + Windows Firewall rules
- [x] Embedded local Wi-Fi DNS server for smartphones & LAN devices
- [x] Automated GitHub Actions CI & Windows `.exe` Release builds with SHA-256
- [ ] Scheduled blocking profiles (e.g., work hours / study blocks)
- [ ] Strict Focus Lock mode (prevent unblocking until timer expires)
- [ ] English / Portuguese runtime UI language switcher
- [ ] Custom blocklist import/export (`.txt` / `.json`)

Have an idea? [Open a Feature Request](https://github.com/pedrinhomt-cmd/stits-blocker/issues/new?template=feature_request.yml)!

---

## 🔒 Security & Safety

- Stits Blocker only writes inside its delimited markers (`# >>> STITS_BLOCKER_START >>>` ... `# <<< STITS_BLOCKER_END <<<`), leaving all other entries in your `hosts` file untouched.
- Your original `hosts` file is backed up automatically on first run to `%LOCALAPPDATA%\StitsBlocker\backups\hosts.stits_original` and can be restored in one click.
- See [SECURITY.md](SECURITY.md) for privilege explanations and vulnerability reporting.

---

## 🤝 Contributing & License

Contributions, bug reports, new presets, and pull requests are always welcome! Read [CONTRIBUTING.md](CONTRIBUTING.md) and our [Code of Conduct](CODE_OF_CONDUCT.md) to get started.

Licensed under the **[MIT License](LICENSE)**.

<div align="center">
  <br />
  <strong>If Stits Blocker helps you stay focused, consider giving the repository a ⭐ on GitHub!</strong>
</div>
