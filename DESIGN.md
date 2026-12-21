---
version: alpha
name: Obsidian Telemetry Blueprint
description: >-
  Precision telemetry and systems-blueprint visual identity for lska367's GitHub profile:
  dark-first obsidian surfaces, cool-slate daylight parity, tabular metrics, restrained badges,
  and 3-second scannable engineering cards.
omitted:
  - section: motion
    reason: "GitHub profile READMEs render static SVGs and HTML without JavaScript transitions."
---

## Overview

**Visual reference**: Aerospace Telemetry & Systems Blueprint — dark-mode precision instrumentation inspired by GitHub Dark Canvas, Linear technical specifications, and Swiss modular data sheets, paired with a cool-slate daylight mode for automatic `prefers-color-scheme` parity.

Core principles:

1. **Tech-forward precision** — Crisp `1px` structural hairlines, tabular monospace indices/metrics, cobalt-to-violet accent rails, and subtle `26px` dot-matrix backgrounds replace noisy gradients and sticker walls.
2. **3-second scannability** — Every project card answers *what it is*, *quantified impact (at most 4 KPIs)*, and *core engineering pillars (at most 4 modules)* in a single glance.
3. **Dark / Light parity** — Every custom SVG asset ships matched dark and light themes with identical geometry via `<picture>` and `prefers-color-scheme`.
4. **Zero third-party fragility** — Charts and project blueprint cards are generated locally as static SVGs by zero-dependency Python scripts and committed to `assets/`.

## Colors

Dark mode is the primary telemetry canvas; light mode mirrors every semantic role on a cool-slate surface so contrast stays AA/AAA across both GitHub themes.

```yaml
colors:
  primary: "#38BDF8"
  secondary: "#818CF8"
  tertiary: "#34D399"
  surface: "#0B1220"
  on-surface: "#F1F5F9"
  error: "#F87171"
  dark:
    bg-from: "#0B1220"
    bg-to: "#101C33"
    surface: "#111B2E"
    surface-elevated: "#16233B"
    border: "#1E3050"
    border-strong: "#2B436E"
    on-surface: "#F1F5F9"
    on-surface-secondary: "#CBD5E1"
    on-surface-muted: "#94A3B8"
    primary: "#38BDF8"
    secondary: "#818CF8"
    accent-cobalt: "#2563EB"
    accent-indigo: "#4F46E5"
    accent-violet: "#8B5CF6"
    status-live: "#34D399"
    pill-bg: "#13223A"
    pill-text: "#93C5FD"
    dot: "#FFFFFF"
  light:
    bg-from: "#F8FAFF"
    bg-to: "#EBF2FF"
    surface: "#FFFFFF"
    surface-elevated: "#F1F5FD"
    border: "#CBD5E1"
    border-strong: "#94A3B8"
    on-surface: "#0F172A"
    on-surface-secondary: "#334155"
    on-surface-muted: "#475569"
    primary: "#1D4ED8"
    secondary: "#4F46E5"
    accent-cobalt: "#2563EB"
    accent-indigo: "#4F46E5"
    accent-violet: "#7C3AED"
    status-live: "#047857"
    pill-bg: "#EFF6FF"
    pill-text: "#1E40AF"
    dot: "#0B1220"
```

- **Color roles**:
  - `primary` (`#38BDF8` dark / `#1D4ED8` light) — primary highlights, bullet markers, and key metric numerals.
  - `secondary` (`#818CF8` dark / `#4F46E5` light) — formal-proof / secondary telemetry accent.
  - `status-live` (`#34D399` dark / `#047857` light) — live production dot and positive efficiency/cost metrics.
  - `accent-cobalt` → `accent-indigo` → `accent-violet` — reserved strictly for thin top accent rails (`3px`), banner rule (`4px`), and subtle ambient radial glows.
- **Border contrast**: Structural card hairlines use `dark.border` / `light.border` (`1px`); interactive/pill frames step up to `dark.border-strong` / `light.border-strong`.

## Typography

Use cross-platform CJK-safe sans-serif for titles and narrative prose, paired with monospace for indices, eyebrow labels, tech pills, domains, and KPI telemetry numbers.

```yaml
typography:
  headline-display:
    fontFamily: "Segoe UI, -apple-system, PingFang SC, Hiragino Sans GB, Microsoft YaHei, Noto Sans CJK SC, Droid Sans Fallback, sans-serif"
    fontSize: 54px
    fontWeight: 700
    lineHeight: 1.15
    letterSpacing: -0.02em
  headline-lg:
    fontFamily: "Segoe UI, -apple-system, PingFang SC, Hiragino Sans GB, Microsoft YaHei, Noto Sans CJK SC, Droid Sans Fallback, sans-serif"
    fontSize: 25px
    fontWeight: 700
    lineHeight: 1.25
    letterSpacing: -0.01em
  headline-md:
    fontFamily: "Segoe UI, -apple-system, PingFang SC, Hiragino Sans GB, Microsoft YaHei, Noto Sans CJK SC, Droid Sans Fallback, sans-serif"
    fontSize: 16.5px
    fontWeight: 700
    lineHeight: 1.35
  body-md:
    fontFamily: "Segoe UI, -apple-system, PingFang SC, Hiragino Sans GB, Microsoft YaHei, Noto Sans CJK SC, Droid Sans Fallback, sans-serif"
    fontSize: 14.5px
    fontWeight: 400
    lineHeight: 1.5
  body-sm:
    fontFamily: "Segoe UI, -apple-system, PingFang SC, Hiragino Sans GB, Microsoft YaHei, Noto Sans CJK SC, Droid Sans Fallback, sans-serif"
    fontSize: 13.5px
    fontWeight: 400
    lineHeight: 1.5
  label-mono:
    fontFamily: "JetBrains Mono, SFMono-Regular, Consolas, Liberation Mono, Menlo, monospace"
    fontSize: 11.5px
    fontWeight: 600
    lineHeight: 1.3
    letterSpacing: 0.06em
  metric-mono:
    fontFamily: "JetBrains Mono, SFMono-Regular, Consolas, Liberation Mono, Menlo, monospace"
    fontSize: 28px
    fontWeight: 700
    lineHeight: 1.15
    letterSpacing: -0.02em
```

## Layout

All profile SVGs share a canonical `1280px` viewport width so `banner`, `starlab-card`, and `activity-signal` align optically edge-to-edge inside GitHub's README column.

```yaml
spacing:
  xs: 8px
  sm: 12px
  md: 16px
  lg: 24px
  xl: 32px
  xxl: 40px
```

- **Hero Banner (`1280 × 268`)**:
  - Live telemetry status pill (`ONLINE · AI INFRA & BIG DATA`), display typography (`52px`), gradient accent rule, architectural right-side gridlines, and corner-reticle monogram crest (`KY / LSKA367`).
- **Profile Overview Card (`1280 × 316`)**:
  - Top identity & manifesto row (`y = 20..92`): live telemetry indicator, eyebrow label, personal tagline + mission statement, and right-aligned domain pills.
  - 2-column Bento grid (`y = 104..292`, `592 × 188`, `16px` gap): current status/internship card (`01`) and vertical dashed education timeline (`02`).
- **Project Blueprint Card (`1280 × 560`)**:
  - Outer horizontal padding: `{spacing.xxl}` (`40px`), yielding a `1200px` inner grid.
  - Grid gutter: `{spacing.md}` (`16px`).
  - Header zone (`y = 26..106`): live telemetry indicator, title, subtitle, and right-aligned tech pills.
  - KPI Telemetry Strip (`y = 118..206`): 4 equal columns (`288 × 88`, `16px` gap).
  - Engineering Pillar Grid (`y = 224..496`): 2 × 2 modular cards (`592 × 128`, `16px` gap).
  - Footer Hairline (`y = 514..548`): sanitized project note on the left, public URLs on the right.
- **Focus, Experience & Honors Card (`1280 × 376`)**:
  - 2-column Bento grid (`592 × 256`, `16px` gap): 4 numbered research focus tracks (`01`) and dashed career timeline + inset Honors strip (`02`).
- **Tech Stack Matrix (`1280 × 388`)**:
  - 3 × 2 modular domain cards (`388 × 128`, `18px` col gap, `16px` row gap) with auto-wrapping monospace tech chips.
- **Activity Signal Telemetry (`1280 × 604`)**:
  - Full-width 52-week contribution line/area chart (`1200 × 264`) above balanced 2-column GitHub Stats & Language Bar cards (`592 × 232`).

## Elevation & Depth

Depth is expressed through flat tonal stepping and crisp borders rather than drop shadows:

- **Layer 0 (Canvas)**: Gradient from `bg-from` to `bg-to` overlaid with a `26px` dot-matrix grid (`dot`, opacity `0.045` dark / `0.05` light) and subtle ambient radial glows in `accent-cobalt` / `accent-violet` (`opacity <= 0.22`).
- **Layer 1 (Module Cards)**: Solid `surface` fill enclosed by a `1px` `border` hairline.
- **Layer 2 (Icon Wells & Pills)**: Solid `surface-elevated` or `pill-bg` fill with `1px` `border-strong` for pills.
- **Accent Rail**: A `3px` clipped horizontal bar (`accent-cobalt → accent-indigo → accent-violet`) anchors the top edge of every blueprint card.

## Shapes

Consistent medium-soft rounding keeps technical cards approachable without drifting into bubbly consumer UI.

```yaml
rounded:
  none: 0px
  xs: 4px
  sm: 6px
  md: 10px
  lg: 14px
  xl: 24px
  full: 9999px
```

- Outer blueprint card frame: `{rounded.lg}` (`14px`).
- KPI cards and 2×2 engineering pillar cards: `{rounded.md}` (`10px`).
- Vector icon wells: `7px` (`sm`/`md` transitional micro-radius inside pillar cards).
- Tech pills and Shields.io `flat-square` badges: `{rounded.sm}` (`6px`) / crisp square corners.
- Telemetry status dot: `{rounded.full}` (`9999px`).

## Motion & Micro-interaction

GitHub READMEs sanitize CSS animations and JavaScript; all motion tokens are intentionally omitted. Progressive interaction relies purely on native browser/GitHub affordances:

- **Theme adaptation**: Instant dark/light SVG swap via `<picture>` and `prefers-color-scheme: dark`.
- **Self-contained cards**: Each project showcase is complete inside its `1280×560` blueprint card without collapsible breakdown tables; `<details>` is reserved strictly for the bilingual English toggle.

## Voice & Content Strategy

Keep every showcase scannable, concrete, and jargon-light so both engineers and recruiters understand the impact in seconds:

- **3-second scan rule**: Headline → 1-sentence positioning → visual blueprint card (4 KPIs + 4 pillar cards) → 1-line link footer.
- **Copy budget**: Each pillar bullet stays on 1 visual line (roughly ≤ 30 CJK characters or ≤ 14 English words). Lead with capability and outcome before tool names.
- **Badge restraint**: Maximum 3 `flat-square` Shields.io badges per project heading, all anchored with `labelColor=0F172A` and palette-matched values (`#10B981`, `#2563EB`, `#4F46E5`).
- **Public sanitization**: Never expose private IPv4 addresses, cloud account/org/instance/bucket IDs, internal/staging hostnames, or secrets.

## Components

```yaml
components:
  banner-card:
    backgroundColor: "{colors.dark.surface}"
    textColor: "{colors.dark.on-surface}"
    typography: "{typography.headline-display}"
    rounded: "{rounded.lg}"
    padding: "{spacing.xxl}"
    width: 1280px
    height: 268px
  profile-card:
    backgroundColor: "{colors.dark.surface}"
    textColor: "{colors.dark.on-surface}"
    typography: "{typography.body-sm}"
    rounded: "{rounded.lg}"
    padding: "{spacing.xxl}"
    width: 1280px
    height: 316px
  blueprint-card:
    backgroundColor: "{colors.dark.surface}"
    textColor: "{colors.dark.on-surface}"
    typography: "{typography.body-sm}"
    rounded: "{rounded.lg}"
    padding: "{spacing.xxl}"
    width: 1280px
    height: 560px
  experience-card:
    backgroundColor: "{colors.dark.surface}"
    textColor: "{colors.dark.on-surface}"
    typography: "{typography.body-sm}"
    rounded: "{rounded.lg}"
    padding: "{spacing.xxl}"
    width: 1280px
    height: 376px
  stack-matrix:
    backgroundColor: "{colors.dark.surface}"
    textColor: "{colors.dark.on-surface}"
    typography: "{typography.label-mono}"
    rounded: "{rounded.lg}"
    padding: "{spacing.xxl}"
    width: 1280px
    height: 388px
  activity-panel:
    backgroundColor: "{colors.dark.surface}"
    textColor: "{colors.dark.on-surface}"
    typography: "{typography.metric-mono}"
    rounded: "{rounded.lg}"
    padding: "{spacing.xxl}"
    width: 1280px
    height: 604px
  kpi-tile:
    backgroundColor: "{colors.dark.surface}"
    textColor: "{colors.dark.on-surface}"
    typography: "{typography.metric-mono}"
    rounded: "{rounded.md}"
    padding: "{spacing.md}"
    width: 288px
    height: 88px
  pillar-tile:
    backgroundColor: "{colors.dark.surface}"
    textColor: "{colors.dark.on-surface-secondary}"
    typography: "{typography.body-sm}"
    rounded: "{rounded.md}"
    padding: "{spacing.md}"
    width: 592px
    height: 128px
  tech-pill:
    backgroundColor: "{colors.dark.pill-bg}"
    textColor: "{colors.dark.pill-text}"
    typography: "{typography.label-mono}"
    rounded: "{rounded.sm}"
    height: 28px
  icon-well:
    backgroundColor: "{colors.dark.surface-elevated}"
    textColor: "{colors.dark.primary}"
    rounded: "{rounded.sm}"
    width: 28px
    height: 28px
```

> Structural `1px` borders (`colors.dark.border` / `colors.light.border` on cards, `border-strong` on pills) and the `3px` top gradient rail (`accent-cobalt → accent-indigo → accent-violet`) are applied directly by the SVG generators.

Canonical implementations and generated artifacts:

- **Profile Document** → `@README.md`
- **Hero Banner Generator** → `@scripts/make_banner.py` → `@assets/banner-dark.svg`, `@assets/banner-light.svg`
- **Profile Overview Generator** → `@scripts/make_profile_card.py` → `@assets/profile-overview-zh-dark.svg`, `@assets/profile-overview-zh-light.svg`, `@assets/profile-overview-en-dark.svg`, `@assets/profile-overview-en-light.svg`
- **Project Blueprint Generator** → `@scripts/make_project_cards.py` →
  - StarLab: `@assets/starlab-card-zh-dark.svg`, `@assets/starlab-card-zh-light.svg`, `@assets/starlab-card-en-dark.svg`, `@assets/starlab-card-en-light.svg`
  - volta-t2iopt: `@assets/volta-t2iopt-card-zh-dark.svg`, `@assets/volta-t2iopt-card-zh-light.svg`, `@assets/volta-t2iopt-card-en-dark.svg`, `@assets/volta-t2iopt-card-en-light.svg`
- **Focus & Experience Generator** → `@scripts/make_experience_card.py` → `@assets/focus-experience-zh-dark.svg`, `@assets/focus-experience-zh-light.svg`, `@assets/focus-experience-en-dark.svg`, `@assets/focus-experience-en-light.svg`
- **Tech Stack Matrix Generator** → `@scripts/make_stack_card.py` → `@assets/tech-stack-zh-dark.svg`, `@assets/tech-stack-zh-light.svg`, `@assets/tech-stack-en-dark.svg`, `@assets/tech-stack-en-light.svg`
- **Activity Signal Generator** → `@scripts/render_activity_signal.py` → `@assets/activity-signal.svg`, `@assets/activity-signal-light.svg`, `@assets/activity-signal-zh.svg`, `@assets/activity-signal-zh-light.svg`

## Do's and Don'ts

- **Do** read color tokens directly from `DESIGN.md` inside generator scripts so documentation and rendered SVGs stay synchronized.
- **Do** ship matched dark and light SVG variants with identical geometry for every custom graphic.
- **Do** cap KPI strips at 4 quantified metrics and pillar grids at 4 cards (2 short bullets per card).
- **Do** verify every generated SVG visually in both dark and light backgrounds for CJK/Latin clipping before pushing.
- **Do** maintain WCAG AA contrast (≥ 4.5:1) for all body and label text.
- **Don't** place more than 3 Shields.io badges on a single project heading or mix rainbow sticker colors.
- **Don't** duplicate blueprint card content in extra collapsible breakdown tables or nested bullet walls below a project card.
- **Don't** add heavy drop shadows, neon outer glows, animated GIFs, or third-party dynamic image hosts.
- **Don't** introduce ad-hoc hex colors outside the `colors` token table without updating `DESIGN.md` and re-running lint.
- **Don't** include internal IPs, cloud resource IDs, staging domains, or credentials in public profile assets.
