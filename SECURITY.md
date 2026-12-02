# Security Policy

## Supported Versions

Security fixes are applied to the latest release on the `main` branch.

| Version | Supported |
| ------- | --------- |
| Latest (`main`) | Yes |
| Older releases | No |

## Why Stits Blocker Requests Administrator Privileges

Stits Blocker requires Windows Administrator (UAC) elevation strictly for its core blocking capabilities:

1. **Website Blocking**: Writing managed block entries between `# >>> STITS_BLOCKER_START >>>` and `# <<< STITS_BLOCKER_END <<<` inside `C:\Windows\System32\drivers\etc\hosts` and running `ipconfig /flushdns`.
2. **Local Wi-Fi DNS Server**: Binding a local UDP socket on port `53` so devices on your local network can route DNS queries through your PC.
3. **Desktop App Blocking**: Terminating user-selected blocked processes and creating/removing outbound Windows Firewall rules via `netsh advfirewall`.

Before modifying the `hosts` file for the first time, Stits Blocker saves an automatic backup of your original `hosts` file under `%LOCALAPPDATA%\StitsBlocker\backups\hosts.stits_original`, which can be restored at any time from the **Config & Backup** tab.

## Network & Privacy Note

- All configuration and logs stay strictly local on your machine (`%LOCALAPPDATA%\StitsBlocker`).
- No telemetry, analytics, or remote tracking is collected.
- When the Local DNS Server is enabled, non-blocked DNS queries are forwarded to public upstream resolvers (`1.1.1.1`, `8.8.8.8`, `1.0.0.1`, `8.8.4.4`). Only expose UDP port 53 on trusted private/home networks.

## Reporting a Vulnerability

If you discover a security vulnerability, **please do not open a public issue**.

Instead, report it privately using **GitHub Security Advisories** ("Report a vulnerability" under the repository's **Security** tab). Please include:

- A clear description of the vulnerability and its potential impact.
- Steps to reproduce or a proof of concept.
- Suggested remediation, if any.

We will acknowledge reports as soon as possible and coordinate a fix before public disclosure.
