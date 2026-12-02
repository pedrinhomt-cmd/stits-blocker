# Contributing to Stits Blocker

Thank you for your interest in contributing to **Stits Blocker**! Contributions of all kinds are welcome — bug reports, feature suggestions, documentation improvements, presets, and pull requests.

## Code of Conduct

This project adheres to the [Code of Conduct](CODE_OF_CONDUCT.md). By participating, you are expected to uphold it.

## Development Setup (Windows)

Stits Blocker targets Windows because it integrates directly with the Windows `hosts` file, Windows Firewall (`netsh`), UAC elevation, and local DNS binding on UDP port 53.

1. **Fork and clone** the repository:
   ```bash
   git clone https://github.com/pedrinhomt-cmd/stits-blocker.git
   cd stits-blocker
   ```

2. **Create and activate a virtual environment** (Python 3.11+ recommended):
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

3. **Install dependencies**:
   ```powershell
   pip install -r requirements.txt
   ```

4. **Run from source** (an Administrator UAC prompt will appear automatically):
   ```powershell
   python src/app.py
   ```

5. **Build the standalone `.exe`** (optional):
   ```powershell
   python build_exe.py
   ```

## Project Structure

- `src/app.py` — Main CustomTkinter GUI and application orchestration
- `src/blocker_core.py` — `hosts` file manipulation, domain normalization, subdomain expansion, DNS flush
- `src/app_blocker.py` — Background process watcher (`psutil`) and Windows Firewall rules
- `src/dns_server.py` — Embedded local UDP DNS server (`dnslib`) for Wi-Fi / mobile blocking
- `src/presets.py` — Curated one-click site and app presets
- `src/security.py` — UAC elevation and `hosts` backup/restore helpers
- `src/storage.py` — Local JSON configuration persistence (`%LOCALAPPDATA%\StitsBlocker`)
- `src/tray.py` — System Tray integration (`pystray`)
- `build_exe.py` / `StitsBlocker.spec` — PyInstaller packaging scripts
- `create_icon.py` — Programmatic `.ico` / `.png` icon generator

## Pull Request Guidelines

- Create a feature or fix branch from `main` (e.g., `feat/schedule-blocking`, `fix/dns-ipv6-timeout`).
- Keep pull requests focused and atomic.
- Never commit build outputs (`dist/`, `build/`), bytecode (`__pycache__/`), personal configs, or hardcoded machine paths.
- Test your changes on Windows (including `hosts` backup/restore and graceful exit) before opening a PR.
- Update `README.md` / `README.pt-BR.md` if you add or change user-facing behavior.

## Reporting Issues

Before opening an issue, please search existing issues to avoid duplicates. Use the provided Bug Report or Feature Request templates and include your Windows version, Python version (if running from source), and reproduction steps.
