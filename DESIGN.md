---
version: alpha
name: Obsidian Telemetry Blueprint
description: >-
  Cohesive 3-act editorial and systems-blueprint visual identity for lska367's GitHub profile:
  a single flagship Hero Dossier anchored by a 3px gradient rail, calm interior 1px plates,
  zero redundant copy, and matched dark/light SVG parity.
omitted:
  - section: motion
    reason: "GitHub profile READMEs render static SVGs and HTML without JavaScript transitions."
---

## Overview

**Visual reference**: Aerospace Telemetry Dossier & Swiss Editorial Systems Monograph — dark-mode precision instrumentation inspired by GitHub Dark Canvas, Linear technical specs, and Swiss modular plates, paired with a cool-slate daylight mode for automatic `prefers-color-scheme` parity.

Core narrative & design principles:

1. **Three-act narrative flow** — Act I (`Hero Dossier`) states identity, manifesto, unifying systems thesis, and background *once*; Act II (`01 · 代表工程`) proves both ends of the thesis (`StarLab` cloud platform + `volta-t2iopt` GPU engine); Act III (`02 · 技术架构与动态`) maps the 3-layer stack directly back to those systems alongside live GitHub telemetry.
2. **Single-focal-rail hierarchy** — Only the Act I Hero Dossier carries the `3px` cobalt→indigo→violet top rail, radial ambient glow, and corner-reticle monogram. All interior plates step down to crisp `1px` frames so the page reads as one unified monograph instead of competing dashboard widgets.
3. **Zero redundancy & no double headers** — Never repeat career history, education, or project summaries outside their single canonical card. Omit redundant Markdown H3 headings, badge stacks, and prose summaries directly above self-contained SVG plates.
4. **Dark / Light parity & zero third-party fragility** — Every SVG ships matched dark and light themes with identical geometry via `<picture>` and zero-dependency Python generators committed to `assets/`.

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
  - `primary` (`#38BDF8` dark / `#1D4ED8` light) — GPU/data highlights, bullet markers, and key metric numerals.
  - `secondary` (`#818CF8` dark / `#4F46E5` light) — formal proofs, GPU layer accents, and academic timeline markers.
  - `status-live` (`#34D399` dark / `#047857` light) — active status dots, production platform rail (`StarLab`), and efficiency gains.
  - `accent-cobalt` → `accent-indigo` → `accent-violet` — reserved strictly for the flagship Hero Dossier rail, monogram stroke, and soft backdrop glow.

## Typography

Cross-platform CJK-safe sans-serif for titles and narrative prose, paired with monospace for chapter eyebrows, indices, tech chips, domains, and tabular telemetry numerals.

```yaml
typography:
  headline-display:
    fontFamily: "Segoe UI, -apple-system, PingFang SC, Hiragino Sans GB, Microsoft YaHei, Noto Sans CJK SC, Droid Sans Fallback, sans-serif"
    fontSize: 44px
    fontWeight: 700
    lineHeight: 1.15
    letterSpacing: -0.02em
  headline-lg:
    fontFamily: "Segoe UI, -apple-system, PingFang SC, Hiragino Sans GB, Microsoft YaHei, Noto Sans CJK SC, Droid Sans Fallback, sans-serif"
    fontSize: 24px
    fontWeight: 700
    lineHeight: 1.25
    letterSpacing: -0.01em
  headline-md:
    fontFamily: "Segoe UI, -apple-system, PingFang SC, Hiragino Sans GB, Microsoft YaHei, Noto Sans CJK SC, Droid Sans Fallback, sans-serif"
    fontSize: 16px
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
    fontSize: 11px
    fontWeight: 600
    lineHeight: 1.3
    letterSpacing: 0.06em
  metric-mono:
    fontFamily: "JetBrains Mono, SFMono-Regular, Consolas, Liberation Mono, Menlo, monospace"
    fontSize: 27px
    fontWeight: 700
    lineHeight: 1.15
    letterSpacing: -0.02em
```

## Layout

All profile SVGs share a canonical `1280px` viewport width with `40px` outer horizontal padding (`1200px` inner grid) so every act aligns optically edge-to-edge inside GitHub's README column.

```yaml
spacing:
  xs: 8px
  sm: 12px
  md: 16px
  lg: 24px
  xl: 32px
  xxl: 40px
```

- **Act I — Hero Dossier (`1280 × 504`)**: Flagship opening canvas combining live status pill, identity, personal manifesto, 2-line systems thesis, right monogram crest with corner reticles, and integrated 3-column foundation strip (`388 × 216`, `18px` gap: Experience | Education & Honor | Focus Vectors).
- **Act II — Selected Engineering Plates (`1280 × 560` each)**: Calm `1px` framed chapter plates (`WORK 01 · StarLab` and `WORK 02 · volta-t2iopt`) with 4 KPI tiles (`288 × 88`) and 2×2 engineering pillars (`592 × 128`).
- **Act III — 3-Layer Systems Stack (`1280 × 368`)**: Full-width horizontal layer rows (`1200 × 78`, `12px` gap) linking `L3 ← StarLab`, `L2 ← ByteDance`, and `L1 ← volta-t2iopt · ECNU`.
- **Act III — Activity Signal Telemetry (`1280 × 604`)**: Full-width 52-week contribution curve (`1200 × 264`) above balanced 2-column GitHub Stats and Language Bar panels (`592 × 232`).

## Elevation & Depth

Depth uses restrained tonal stepping rather than drop shadows:

- **Flagship Hero Canvas (Act I only)**: Gradient `bg-from → bg-to`, `26px` dot-matrix grid, subtle ambient radial glows (`opacity <= 0.24`), right architectural gridlines, and a `3px` cobalt→indigo→violet top rail.
- **Interior Plates (Act II & III)**: Quiet gradient `bg-from → bg-to`, faint `26px` dot-matrix grid (`0.035` dark / `0.04` light), crisp `1px` `border` frame — zero heavy top rails or ambient glows.
- **Sub-panels & Chips**: Solid `surface` / `surface-elevated` / `pill-bg` fills framed by `1px` `border` hairlines and `2px`–`3px` semantic micro-accent ticks.

## Shapes

```yaml
rounded:
  none: 0px
  xs: 4px
  sm: 6px
  md: 10px
  lg: 14px
  xl: 22px
  full: 9999px
```

- Outer plate frames: `{rounded.lg}` (`14px`).
- Inner Bento tiles, KPI tiles, and layer rows: `{rounded.md}` (`10px`).
- Monogram crest: `{rounded.xl}` (`22px` outer / `16px` inner).
- Tech pills, chips, and compact honor strip: `{rounded.sm}` (`6px`).
- Live telemetry dots and status pill: `{rounded.full}` (`9999px`).

## Motion & Micro-interaction

GitHub READMEs sanitize CSS animations and JavaScript; motion tokens are intentionally omitted. Interaction relies purely on native browser affordances:

- **Theme adaptation**: Instant dark/light SVG swap via `<picture>` and `prefers-color-scheme: dark`.
- **Language toggle**: `<details>` is reserved solely for switching to the mirrored English dossier.

## Voice & Content Strategy

- **One story, zero repetition**: State each fact once in its rightful act. Never echo card contents in extra Markdown headings, badge rows, or prose paragraphs.
- **Editorial section titles**: Use Swiss numbered act headings (`## 01 · 代表工程`, `## 02 · 技术架构与动态`) with a single bridge sentence connecting each act to the next.
- **3-second scan budget**: Keep pillar bullets to 1 visual line (≤ 30 CJK chars or ≤ 14 English words). Lead with outcome before tool names.
- **Restrained badges**: Use `labelColor=0F172A` `flat-square` Shields.io badges strictly for the single-row top action bar and bottom view counter.
- **Public sanitization**: Never expose private IPv4 addresses, cloud account/org/instance/bucket IDs, internal/staging hostnames, or secrets.

## Components

```yaml
components:
  hero-dossier:
    backgroundColor: "{colors.dark.surface}"
    textColor: "{colors.dark.on-surface}"
    typography: "{typography.headline-display}"
    rounded: "{rounded.lg}"
    padding: "{spacing.xxl}"
    width: 1280px
    height: 504px
  blueprint-plate:
    backgroundColor: "{colors.dark.surface}"
    textColor: "{colors.dark.on-surface}"
    typography: "{typography.body-sm}"
    rounded: "{rounded.lg}"
    padding: "{spacing.xxl}"
    width: 1280px
    height: 560px
  stack-layers:
    backgroundColor: "{colors.dark.surface}"
    textColor: "{colors.dark.on-surface}"
    typography: "{typography.label-mono}"
    rounded: "{rounded.lg}"
    padding: "{spacing.xxl}"
    width: 1280px
    height: 368px
  activity-panel:
    backgroundColor: "{colors.dark.surface}"
    textColor: "{colors.dark.on-surface}"
    typography: "{typography.metric-mono}"
    rounded: "{rounded.lg}"
    padding: "{spacing.xxl}"
    width: 1280px
    height: 604px
  tech-chip:
    backgroundColor: "{colors.dark.pill-bg}"
    textColor: "{colors.dark.pill-text}"
    typography: "{typography.label-mono}"
    rounded: "{rounded.sm}"
    height: 24px
```

> Structural `1px` borders (`colors.dark.border` / `colors.light.border`), semantic `2px`/`3px` micro-accents, and the Hero-only `3px` gradient rail are applied directly by the Python SVG generators.

Canonical generators and generated artifacts:

- **Profile Document** → `@README.md`
- **Act I · Hero Dossier Generator** → `@scripts/make_hero_dossier.py` → `@assets/hero-dossier-zh-dark.svg`, `@assets/hero-dossier-zh-light.svg`, `@assets/hero-dossier-en-dark.svg`, `@assets/hero-dossier-en-light.svg`
- **Act II · Project Blueprint Generator** → `@scripts/make_project_cards.py` →
  - StarLab: `@assets/starlab-card-zh-dark.svg`, `@assets/starlab-card-zh-light.svg`, `@assets/starlab-card-en-dark.svg`, `@assets/starlab-card-en-light.svg`
  - volta-t2iopt: `@assets/volta-t2iopt-card-zh-dark.svg`, `@assets/volta-t2iopt-card-zh-light.svg`, `@assets/volta-t2iopt-card-en-dark.svg`, `@assets/volta-t2iopt-card-en-light.svg`
- **Act III · 3-Layer Stack Generator** → `@scripts/make_stack_card.py` → `@assets/tech-stack-zh-dark.svg`, `@assets/tech-stack-zh-light.svg`, `@assets/tech-stack-en-dark.svg`, `@assets/tech-stack-en-light.svg`
- **Act III · Activity Signal Generator** → `@scripts/render_activity_signal.py` → `@assets/activity-signal.svg`, `@assets/activity-signal-light.svg`, `@assets/activity-signal-zh.svg`, `@assets/activity-signal-zh-light.svg`

## Do's and Don'ts

- **Do** read color tokens directly from `DESIGN.md` inside generator scripts.
- **Do** reserve the loud `3px` gradient rail and ambient glow exclusively for the Act I Hero Dossier.
- **Do** connect every section to the next with a single editorial bridge line so the profile reads as one continuous story.
- **Do** verify full-page dark and light renders via headless Chromium screenshots before pushing.
- **Don't** put duplicate H3 headings, badge stacks, or prose summaries right above a self-contained SVG plate.
- **Don't** repeat experience, education, or focus items across multiple cards.
- **Don't** place ungrounded tech dictionaries without linking each layer back to real shipped systems.
- **Don't** expose internal IPs, cloud resource IDs, staging domains, or credentials in public assets.
