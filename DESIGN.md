---
version: alpha
name: Calm Slate Systems Sheet
description: >-
  Quiet, glare-free monochrome slate visual system for lska367's GitHub profile:
  native 920px 1:1 readability, one unified profile canvas, large high-contrast
  typography, single calm accent color, and zero decorative noise.
omitted:
  - section: motion
    reason: "GitHub profile READMEs render static SVGs and HTML without JavaScript transitions."
---

## Overview

**Visual reference**: Swiss Technical Monograph & Linear Spec Sheet — deep matte graphite (`#11151C`) in dark mode, clean paper (`#FFFFFF`) in light mode, structured purely by whitespace and `1px` neutral hairlines.

Core principles:

1. **Calm, zero glare** — No dot grids, no radial neon glows, no rainbow gradient rails, and no stacked boxes inside boxes.
2. **Native `920px` 1:1 legibility** — Sized directly to GitHub's README column so every pixel renders near 1:1 (`36px` name, `30px` KPIs, `15px` bullets, minimum `13px` labels).
3. **One unified canvas** — Identity, flagship engineering works (`StarLab` and `volta-t2iopt`), background, and core stack live inside a single cohesive sheet, separated only by quiet `1px` horizontal rules.
4. **Single accent discipline** — Only one calm steel-blue (`#60A5FA` dark / `#2563EB` light) highlights section indices and key outcome metrics.

## Colors

```yaml
colors:
  primary: "#60A5FA"
  secondary: "#94A3B8"
  surface: "#11151C"
  on-surface: "#F1F5F9"
  error: "#F87171"
  dark:
    canvas: "#11151C"
    surface-subtle: "#161C26"
    border: "#232B38"
    on-surface: "#F1F5F9"
    on-surface-secondary: "#CBD5E1"
    on-surface-muted: "#8B98AC"
    accent: "#60A5FA"
    accent-subtle: "#1A273D"
  light:
    canvas: "#FFFFFF"
    surface-subtle: "#F8FAFC"
    border: "#E2E8F0"
    on-surface: "#0F172A"
    on-surface-secondary: "#334155"
    on-surface-muted: "#64748B"
    accent: "#2563EB"
    accent-subtle: "#EFF6FF"
```

- **Accent restraint**: Use `dark.accent` / `light.accent` sparingly for section indices (`01`/`02`), standout KPI numerals, bullet markers, and the contribution curve.
- **No decorative gradients**: Keep backgrounds flat (`canvas`) with subtle `1px` hairlines (`border`).

## Typography

Designed at native `920px` width so text stays comfortably large on both desktop and laptop viewports. No text anywhere in profile SVGs may be smaller than `13px`.

```yaml
typography:
  headline-display:
    fontFamily: "Segoe UI, -apple-system, PingFang SC, Hiragino Sans GB, Microsoft YaHei, Noto Sans CJK SC, Droid Sans Fallback, sans-serif"
    fontSize: 36px
    fontWeight: 700
    lineHeight: 1.2
    letterSpacing: -0.02em
  headline-lg:
    fontFamily: "Segoe UI, -apple-system, PingFang SC, Hiragino Sans GB, Microsoft YaHei, Noto Sans CJK SC, Droid Sans Fallback, sans-serif"
    fontSize: 22px
    fontWeight: 700
    lineHeight: 1.25
    letterSpacing: -0.01em
  headline-md:
    fontFamily: "Segoe UI, -apple-system, PingFang SC, Hiragino Sans GB, Microsoft YaHei, Noto Sans CJK SC, Droid Sans Fallback, sans-serif"
    fontSize: 17px
    fontWeight: 700
    lineHeight: 1.35
  body-md:
    fontFamily: "Segoe UI, -apple-system, PingFang SC, Hiragino Sans GB, Microsoft YaHei, Noto Sans CJK SC, Droid Sans Fallback, sans-serif"
    fontSize: 15px
    fontWeight: 400
    lineHeight: 1.5
  body-sm:
    fontFamily: "Segoe UI, -apple-system, PingFang SC, Hiragino Sans GB, Microsoft YaHei, Noto Sans CJK SC, Droid Sans Fallback, sans-serif"
    fontSize: 13.5px
    fontWeight: 400
    lineHeight: 1.45
  label-mono:
    fontFamily: "JetBrains Mono, SFMono-Regular, Consolas, Liberation Mono, Menlo, monospace"
    fontSize: 13px
    fontWeight: 500
    lineHeight: 1.35
  metric-mono:
    fontFamily: "JetBrains Mono, SFMono-Regular, Consolas, Liberation Mono, Menlo, monospace"
    fontSize: 30px
    fontWeight: 700
    lineHeight: 1.15
    letterSpacing: -0.02em
```

## Layout

Canonical viewport width is **`920px`** with `44px` outer horizontal padding (`832px` usable inner width).

```yaml
spacing:
  xs: 8px
  sm: 12px
  md: 16px
  lg: 24px
  xl: 32px
  xxl: 44px
```

- **Unified Profile Canvas (`920 × 964`)**:
  - Band 1 · Identity (`y = 0..136`): Name, tagline, and current roles.
  - Band 2 · `01` StarLab (`y = 136..412`): 4 bold open KPIs + 3 concise `15px` highlights.
  - Band 3 · `02` volta-t2iopt (`y = 412..688`): 4 bold open KPIs + 3 concise `15px` highlights.
  - Band 4 · Background & Core Stack (`y = 688..964`): 2 open columns separated by a single vertical hairline.
- **Activity Signal Panel (`920 × 496`)**:
  - Upper 52-week contribution curve separated by a horizontal hairline from lower GitHub Stats and Language Breakdown columns.

## Elevation & Depth

Completely flat editorial surface:

- **Outer sheet**: Flat `canvas` fill enclosed by a `1px` `border` rectangle (`rx = 16`).
- **Internal separation**: `1px` horizontal and vertical `border` hairlines only — zero nested card borders, zero drop shadows, zero dot grids, zero ambient glows.

## Shapes

```yaml
rounded:
  none: 0px
  sm: 6px
  md: 10px
  lg: 16px
  full: 9999px
```

- Primary canvas & activity panel: `{rounded.lg}` (`16px`).
- Language progress track & subtle bars: `{rounded.sm}` (`6px`).
- Bullet markers & status dots: `{rounded.full}` (`9999px`).

## Motion & Micro-interaction

GitHub READMEs strip CSS animations and JavaScript; motion tokens are omitted. Interaction uses only native `<picture>` (`prefers-color-scheme`) theme switching and a single `<details>` toggle for the English mirror.

## Voice & Content Strategy

- **No micro-label clutter**: Skip uppercase eyebrow labels, repeated summaries, badge walls, and filler sentences between sections.
- **3-second clarity**: Each project shows 4 bold metrics + 3 crisp outcome-first lines at `15px`.
- **Single source of facts**: State every project, experience, degree, and stack item once inside the unified canvas.
- **Quiet link bar**: Place one centered row of plain Markdown links between the profile canvas and the activity panel.
- **Public sanitization**: Never expose private IPv4 addresses, cloud resource IDs, staging domains, or credentials.

## Components

```yaml
components:
  profile-canvas:
    backgroundColor: "{colors.dark.canvas}"
    textColor: "{colors.dark.on-surface}"
    typography: "{typography.body-md}"
    rounded: "{rounded.lg}"
    padding: "{spacing.xxl}"
    width: 920px
    height: 964px
  activity-panel:
    backgroundColor: "{colors.dark.canvas}"
    textColor: "{colors.dark.on-surface}"
    typography: "{typography.metric-mono}"
    rounded: "{rounded.lg}"
    padding: "{spacing.xxl}"
    width: 920px
    height: 496px
```

Canonical sources and generated assets:

- **Profile Document** → `@README.md`
- **Unified Canvas Generator** → `@scripts/make_profile_canvas.py` → `@assets/profile-canvas-zh-dark.svg`, `@assets/profile-canvas-zh-light.svg`, `@assets/profile-canvas-en-dark.svg`, `@assets/profile-canvas-en-light.svg`
- **Activity Signal Generator** → `@scripts/render_activity_signal.py` → `@assets/activity-signal.svg`, `@assets/activity-signal-light.svg`, `@assets/activity-signal-zh.svg`, `@assets/activity-signal-zh-light.svg`

## Do's and Don'ts

- **Do** read color tokens directly from `DESIGN.md` inside generator scripts.
- **Do** design SVGs at native `920px` width so fonts render near 1:1 on GitHub.
- **Do** keep all SVG text at `13px` or larger.
- **Do** separate internal bands with whitespace and `1px` hairlines instead of nested boxes.
- **Don't** add dot-matrix grids, radial glows, neon borders, or rainbow badge rows.
- **Don't** duplicate headings or add micro-text filler between sections.
- **Don't** expose internal IPs, cloud resource IDs, staging domains, or credentials.
