# Stits Blocker Design System (`DESIGN.md`)

> Single source of truth for Stits Blocker's visual identity, tokens, typography, component standards, accessibility, and purposeful motion.

---

## 1. Mission & Brand Identity

- **Product Archetype:** Local-first Windows Productivity & Network Defense Tool (Open Source / MIT)
- **Visual Personality:** Precision-engineered, dark OLED clarity, calm authority, zero-bloat utility
- **Primary Target Audience:** Developers, students, remote professionals, and Windows power users seeking OS-level and LAN-wide distraction blocking without cloud accounts or telemetry
- **Core Idea:** Make OS-level defense tangible — real `hosts` entries, live UDP `:53` DNS packets, and Windows `.exe` process rules, never generic marketing fluff.

---

## 2. Color System & Semantic Tokens

All UI code must reference CSS custom properties (never raw inline hex values).

### Brand & Surfaces (Dark Mode Default — OLED High Contrast)
| Token | Value | Role | Contrast vs Ground |
| :--- | :--- | :--- | :--- |
| `--bg-ground` | `#070B14` | Primary page canvas | — |
| `--bg-surface` | `#0F172A` | Elevated sections, header, sidebar | — |
| `--bg-card` | `#131C31` | Cards, panels, interactive simulator | — |
| `--bg-code` | `#04070E` | Terminal, `hosts` preview, DNS log surface | — |
| `--border-subtle` | `#1E293B` | Quiet structural hairlines | — |
| `--border-strong` | `#334155` | Interactive borders & active outlines | — |

### Text Hierarchy
| Token | Value | Role | Contrast vs `#070B14` |
| :--- | :--- | :--- | :--- |
| `--text-primary` | `#F8FAFC` | Headlines, primary body copy, active labels | `18.3:1` (AAA) |
| `--text-secondary` | `#CBD5E1` | Supporting copy, descriptions | `12.6:1` (AAA) |
| `--text-muted` | `#94A3B8` | Metadata, timestamps, secondary hints | `6.8:1` (AA+) |

### Accent & Semantic Feedback
| Token | Value | Role |
| :--- | :--- | :--- |
| `--accent-cyan` | `#06B6D4` | Primary brand accent, focus rings, active tabs |
| `--accent-cyan-hover` | `#22D3EE` | Hover state for primary cyan controls |
| `--accent-on-cyan` | `#04131E` | High-contrast dark ink on cyan primary CTA (`9.8:1`) |
| `--accent-violet` | `#8B5CF6` | Secondary technical accent (desktop app guard) |
| `--status-success` | `#10B981` | Active DNS/protection status, allowed traffic, verified badge |
| `--status-danger` | `#F43F5E` | Blocked domains, terminated processes, destructive actions |
| `--status-warning` | `#F59E0B` | Focus timer & UAC advisory notes |

---

## 3. Typography Scale & Hierarchy

- **Display & Body Font:** `IBM Plex Sans`, system-ui, `-apple-system`, `Segoe UI`, sans-serif
- **Technical / Code Font:** `JetBrains Mono`, `Consolas`, monospace

| Role | Size (`clamp`) | Line Height | Weight | Tracking |
| :--- | :--- | :--- | :--- | :--- |
| `Display H1` | `clamp(2.4rem, 5vw, 3.75rem)` | `1.06` | `700` | `-0.03em` |
| `Section H2` | `clamp(1.75rem, 3.2vw, 2.5rem)` | `1.15` | `700` | `-0.025em` |
| `Card H3` | `1.125rem` (18px) | `1.3` | `600` | `-0.01em` |
| `Body` | `1rem` (16px) | `1.6` | `400` | `0` |
| `Body Small` | `0.875rem` (14px) | `1.55` | `400` | `0` |
| `Code / Log` | `0.8125rem` (13px) | `1.6` | `500` | `0` |

**Rules:**
- Hero `H1` fits cleanly in 2 lines across desktop (`1440px`) and mobile (`390px`).
- Never use body copy below `14px` or line-height below `1.5` for prose.

---

## 4. Spacing, Radius & Ergonomics

- **Spacing Scale:** `4px`, `8px`, `12px`, `16px`, `24px`, `32px`, `48px`, `64px`, `96px`
- **Container Max Width:** `1200px` with consistent outer gutters (`24px` mobile, `32px` tablet, `40px` desktop)
- **Border Radii:** `sm: 8px`, `md: 12px`, `lg: 16px`, `xl: 20px`, `pill: 9999px`
- **Touch Targets (Mobile & Desktop):** Minimum `44×44px` on all buttons, navigation links, language switchers, preset toggles, and FAQ triggers; minimum `8px` spacing between adjacent interactive elements.
- **Inputs:** Minimum `16px` font size on `<input>` to prevent iOS Safari auto-zoom.

---

## 5. Motion Principles

Context: **Marketing landing page for a developer/productivity tool.**
Designer weighting: **Primary Jakub Krehel** (subtle production polish, 220–420ms) · **Secondary Emil Kowalski** (frequency gate restraint, sub-180ms tactile feedback on repeated toggles/clicks).

- **Easing Curves:**
  - `--ease-out-expo: cubic-bezier(0.16, 1, 0.3, 1)` (entrances & reveals)
  - `--ease-ui: cubic-bezier(0.2, 0, 0, 1)` (fast interactive controls, 150–180ms)
- **GPU-Only Properties:** Animate strictly `transform`, `opacity`, and subtle `filter`. Never animate `width`, `height`, `top`, or `left`.
- **Frequency Gate:** Preset toggles and input actions respond immediately (`150ms` tactile feedback, no sluggish bounces). Section reveals trigger once on scroll (`IntersectionObserver`) with `60ms` stagger.
- **Accessibility:** `@media (prefers-reduced-motion: reduce)` disables all travel/blur transitions and renders final states immediately.

---

## 6. Rules: Do and Don't

- **DO:**
  - Use crisp inline vector SVGs (`stroke-width="1.75"`, `aria-hidden="true"` when decorative).
  - Maintain explicit visible keyboard focus rings (`outline: 2px solid var(--accent-cyan); outline-offset: 2px`).
  - Show real Stits Blocker outputs (`hosts` markers, normalized domains, real preset lists, real SHA-256 verification).
- **DON'T:**
  - **NEVER** use raw emojis as functional UI icons.
  - **NEVER** fabricate customer testimonials, fake user counts, or press logos.
  - **NEVER** allow horizontal scroll at `375px` / `390px` mobile widths.
  - **NEVER** hide content permanently if JavaScript fails to load (progressive enhancement).
