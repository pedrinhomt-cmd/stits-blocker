# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added
- Open-source documentation (`README.md`, `README.pt-BR.md`, `LICENSE`, `CONTRIBUTING.md`, `SECURITY.md`, `CODE_OF_CONDUCT.md`).
- GitHub Issue/PR templates and automated GitHub Actions workflows for validation and Windows `.exe` release builds.

### Changed
- Converted `StitsBlocker.spec` paths to portable relative paths.

## [1.0.0] - 2026-12-01

### Added
- Modern desktop GUI built with CustomTkinter with Light, Dark, and Windows System themes.
- Website and social media blocker via Windows `hosts` file with URL normalization, automatic subdomain expansion, and instant DNS flush.
- Curated one-click presets for social media, video/streaming, messengers, betting sites, and desktop apps.
- Desktop `.exe` application blocker combining real-time process monitoring (`psutil`) and Windows Firewall rules.
- Embedded local DNS server (`dnslib`) for blocking sites across smartphones and other devices on the local Wi-Fi network, with live query stats and logs.
- Focus / Pomodoro timer mode.
- System Tray integration with quick Block All / Unblock All actions.
- Automatic `hosts` backup and one-click restore, plus UAC Administrator elevation.
