#!/usr/bin/env python3
"""Generate dark/light top Profile Overview & Education blueprint SVGs from DESIGN.md.

Usage:
    python3 scripts/make_profile_card.py

Outputs:
    assets/profile-overview-zh-dark.svg
    assets/profile-overview-zh-light.svg
    assets/profile-overview-en-dark.svg
    assets/profile-overview-en-light.svg

Colors are read directly from the `colors` YAML block in DESIGN.md (single source
of truth). Dark and light variants share identical geometry so `<picture>` theme
switching on GitHub never shifts layout.
"""

from __future__ import annotations

import re
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent.parent
DESIGN_MD = ROOT / "DESIGN.md"
OUT = ROOT / "assets"

W, H = 1280, 316
PAD = 40
GAP = 16
CARD_Y = 104
CARD_W = 592
CARD_H = 188

SANS = (
    "'Segoe UI', -apple-system, 'PingFang SC', 'Hiragino Sans GB', "
    "'Microsoft YaHei', 'Noto Sans CJK SC', 'Droid Sans Fallback', "
    "Ubuntu, Helvetica, Arial, sans-serif"
)
MONO = (
    "'JetBrains Mono', 'SFMono-Regular', Consolas, 'Liberation Mono', "
    "Menlo, monospace"
)

REQUIRED_THEME_TOKENS = (
    "bg-from",
    "bg-to",
    "surface",
    "surface-elevated",
    "border",
    "border-strong",
    "on-surface",
    "on-surface-secondary",
    "on-surface-muted",
    "primary",
    "secondary",
    "accent-cobalt",
    "accent-indigo",
    "accent-violet",
    "status-live",
    "pill-bg",
    "pill-text",
    "dot",
)

PILLS = [("AI Infra", 78), ("Big Data", 78), ("ECNU '26", 82)]

CONTENT = {
    "zh": {
        "aria": "杨锴（lska367）个人简介：做一个有思考的奶龙 · 字节跳动大数据开发实习生 · 华东师范大学人工智能硕士在读 · 东北林业大学本科",
        "eyebrow": "PROFILE  ·  个人简介与状态",
        "manifesto": lambda p: (
            f'<tspan font-size="21" font-weight="700" fill="{p["on-surface"]}">做一个有思考的奶龙</tspan>'
            f'<tspan font-size="16" fill="{p["border-strong"]}">   ·   </tspan>'
            f'<tspan font-size="16" font-weight="600" fill="{p["primary"]}">Make AI usable everywhere</tspan>'
        ),
        "left_title": "当前在研与实习",
        "left_items": [
            (
                "status-live",
                "字节跳动 · 国际化广告与交易部门",
                "2026.11 –",
                "大数据开发实习生 · TikTok 广告转化归因算法与数据链路优化",
            ),
            (
                "primary",
                "华东师范大学 · 人工智能硕士在读",
                "2026.09 –",
                "聚焦方向：LLM 推理优化 · 云原生 AI 基础设施 · 大数据链路",
            ),
        ],
        "right_title": "学习经历",
        "edu_items": [
            (
                True,
                "华东师范大学",
                " · 计算机科学与技术学院",
                "2026.09 –",
                "primary",
                "硕士 · 人工智能（保研）",
            ),
            (
                False,
                "东北林业大学",
                " · 计算机与人工智能学院",
                "2022 – 2026",
                "on-surface-muted",
                "本科 · 数据科学与大数据技术",
            ),
        ],
    },
    "en": {
        "aria": "Kai Yang (lska367) Profile: Be a thinking Nailong · ByteDance Big Data Dev Intern · M.S. in AI at ECNU · B.S. at NEFU",
        "eyebrow": "PROFILE  ·  IDENTITY & STATUS",
        "manifesto": lambda p: (
            f'<tspan font-size="20" font-weight="700" fill="{p["on-surface"]}">Be a thinking Nailong</tspan>'
            f'<tspan font-size="14.5" fill="{p["on-surface-muted"]}"> (做一个有思考的奶龙)</tspan>'
            f'<tspan font-size="15.5" fill="{p["border-strong"]}">   ·   </tspan>'
            f'<tspan font-size="15.5" font-weight="600" fill="{p["primary"]}">Make AI usable everywhere</tspan>'
        ),
        "left_title": "Current Status & Internship",
        "left_items": [
            (
                "status-live",
                "ByteDance · International Ads & Transactions",
                "2026.11 –",
                "Big Data Dev Intern · TikTok Ads conversion attribution & pipelines",
            ),
            (
                "primary",
                "East China Normal University · M.S. Candidate",
                "2026.09 –",
                "Focus: LLM inference optimization · cloud-native AI infra · data pipelines",
            ),
        ],
        "right_title": "Education Timeline",
        "edu_items": [
            (
                True,
                "East China Normal University",
                " · School of CS",
                "2026.09 –",
                "primary",
                "M.S. · Artificial Intelligence (Recommended Admission)",
            ),
            (
                False,
                "Northeast Forestry University",
                " · School of CS & AI",
                "2022 – 2026",
                "on-surface-muted",
                "B.S. · Data Science & Big Data Technology",
            ),
        ],
    },
}


def parse_design_colors(path: Path) -> dict[str, dict[str, str]]:
    """Extract colors.dark and colors.light maps from the ## Colors YAML block."""
    text = path.read_text(encoding="utf-8")
    sec_match = re.search(
        r"##\s+Colors\b.*?```yaml\s*\n(.*?)```",
        text,
        flags=re.DOTALL,
    )
    if not sec_match:
        raise ValueError(f"Could not find ## Colors YAML block in {path}")

    themes: dict[str, dict[str, str]] = {"dark": {}, "light": {}}
    current_group: str | None = None
    in_colors = False

    for raw in sec_match.group(1).splitlines():
        if not raw.strip() or raw.lstrip().startswith("#"):
            continue
        indent = len(raw) - len(raw.lstrip(" "))
        line = raw.strip()
        if indent == 0:
            in_colors = line == "colors:"
            current_group = None
            continue
        if not in_colors:
            continue
        if indent == 2:
            current_group = line[:-1] if line in ("dark:", "light:") else None
        elif indent == 4 and current_group in themes:
            m = re.match(r'^([a-z0-9-]+):\s*"([^"]+)"\s*$', line)
            if m:
                themes[current_group][m.group(1)] = m.group(2)

    for theme in ("dark", "light"):
        missing = [k for k in REQUIRED_THEME_TOKENS if k not in themes[theme]]
        if missing:
            raise ValueError(f"Missing DESIGN.md colors.{theme} tokens: {missing}")

    return themes


def icon_svg(kind: str, stroke: str) -> str:
    """Return compact 16×16 stroke vector icon centered inside a 28×28 well."""
    if kind == "briefcase":
        body = (
            '<rect x="2" y="5" width="12" height="8.5" rx="1.5"/>'
            '<path d="M5.5 5V3.7A1.2 1.2 0 0 1 6.7 2.5h2.6a1.2 1.2 0 0 1 1.2 1.2V5"/>'
            '<line x1="2" y1="8.7" x2="14" y2="8.7"/>'
        )
    else:
        body = (
            '<polygon points="8 2.5 14.5 6 8 9.5 1.5 6 8 2.5"/>'
            '<path d="M4.2 7.5v3.5c0 1.2 1.7 2.2 3.8 2.2s3.8-1 3.8-2.2V7.5"/>'
            '<line x1="14.5" y1="6" x2="14.5" y2="10.8"/>'
        )
    return (
        f'<g transform="translate(6,6)" fill="none" stroke="{stroke}" '
        f'stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">'
        f'{body}</g>'
    )


def render_pills(p: dict[str, str]) -> str:
    gap = 8
    total_w = sum(pw for _, pw in PILLS) + gap * (len(PILLS) - 1)
    x = W - PAD - total_w
    y = 46
    h = 28
    parts: list[str] = []
    for label, pw in PILLS:
        parts.append(
            f'<g>'
            f'<rect x="{x}" y="{y}" width="{pw}" height="{h}" rx="6" '
            f'fill="{p["pill-bg"]}" stroke="{p["border-strong"]}" stroke-width="1"/>'
            f'<text x="{x + pw / 2:.1f}" y="{y + 18.5:.1f}" text-anchor="middle" '
            f'font-family="{MONO}" font-size="12" font-weight="600" '
            f'fill="{p["pill-text"]}">{escape(label)}</text>'
            f'</g>'
        )
        x += pw + gap
    return "\n  ".join(parts)


def render_left_card(c: dict, p: dict[str, str]) -> str:
    x, y = PAD, CARD_Y
    items_svg: list[str] = []
    for idx, (dot_key, title, period, sub) in enumerate(c["left_items"]):
        iy = y + 82 + idx * 60
        accent = p[dot_key]
        items_svg.append(
            f'<circle cx="{x + 28}" cy="{iy - 4}" r="6.5" fill="{accent}" opacity="0.16"/>'
            f'<circle cx="{x + 28}" cy="{iy - 4}" r="3.2" fill="{accent}"/>'
            f'<text x="{x + 46}" y="{iy}" font-family="{SANS}" font-size="14.5" '
            f'font-weight="700" fill="{p["on-surface"]}">{escape(title)}</text>'
            f'<text x="{x + CARD_W - 22}" y="{iy - 0.5}" text-anchor="end" '
            f'font-family="{MONO}" font-size="12" font-weight="600" '
            f'fill="{accent}">{escape(period)}</text>'
            f'<text x="{x + 46}" y="{iy + 24}" font-family="{SANS}" font-size="13" '
            f'fill="{p["on-surface-secondary"]}">{escape(sub)}</text>'
        )

    return (
        f'<g>'
        f'<rect x="{x}" y="{y}" width="{CARD_W}" height="{CARD_H}" rx="10" '
        f'fill="{p["surface"]}" stroke="{p["border"]}" stroke-width="1"/>'
        f'<rect x="{x + 20}" y="{y}" width="28" height="2" rx="1" fill="{p["status-live"]}"/>'
        f'<g transform="translate({x + 20},{y + 18})">'
        f'<rect width="28" height="28" rx="7" fill="{p["surface-elevated"]}" '
        f'stroke="{p["border"]}" stroke-width="1"/>'
        f'{icon_svg("briefcase", p["primary"])}'
        f'</g>'
        f'<text x="{x + 60}" y="{y + 37.5}" font-family="{MONO}" font-size="12" '
        f'font-weight="700" letter-spacing="0.04em" fill="{p["primary"]}">01</text>'
        f'<text x="{x + 86}" y="{y + 38}" font-family="{SANS}" font-size="16" '
        f'font-weight="700" fill="{p["on-surface"]}">{escape(c["left_title"])}</text>'
        f'<line x1="{x + 20}" y1="{y + 56}" x2="{x + CARD_W - 20}" y2="{y + 56}" '
        f'stroke="{p["border"]}" stroke-width="1" opacity="0.65"/>'
        f'{"".join(items_svg)}'
        f'</g>'
    )


def render_right_card(c: dict, p: dict[str, str]) -> str:
    x, y = PAD + CARD_W + GAP, CARD_Y
    items_svg: list[str] = []
    # Dashed vertical timeline connector between node 1 and node 2
    items_svg.append(
        f'<line x1="{x + 28}" y1="{y + 84}" x2="{x + 28}" y2="{y + 132}" '
        f'stroke="{p["border-strong"]}" stroke-width="1.5" stroke-dasharray="3 3"/>'
    )
    for idx, (is_current, school, dept, period, date_key, degree) in enumerate(c["edu_items"]):
        iy = y + 82 + idx * 60
        if is_current:
            node = (
                f'<circle cx="{x + 28}" cy="{iy - 4}" r="7" fill="{p["primary"]}" opacity="0.18"/>'
                f'<circle cx="{x + 28}" cy="{iy - 4}" r="3.8" fill="{p["primary"]}"/>'
            )
        else:
            node = (
                f'<circle cx="{x + 28}" cy="{iy - 4}" r="4.2" fill="{p["surface"]}" '
                f'stroke="{p["secondary"]}" stroke-width="2"/>'
            )
        items_svg.append(
            f'{node}'
            f'<text x="{x + 46}" y="{iy}" font-family="{SANS}" font-size="14.5">'
            f'<tspan font-weight="700" fill="{p["on-surface"]}">{escape(school)}</tspan>'
            f'<tspan font-size="13" fill="{p["on-surface-muted"]}">{escape(dept)}</tspan>'
            f'</text>'
            f'<text x="{x + CARD_W - 22}" y="{iy - 0.5}" text-anchor="end" '
            f'font-family="{MONO}" font-size="12" font-weight="600" '
            f'fill="{p[date_key]}">{escape(period)}</text>'
            f'<text x="{x + 46}" y="{iy + 24}" font-family="{SANS}" font-size="13" '
            f'fill="{p["on-surface-secondary"]}">{escape(degree)}</text>'
        )

    return (
        f'<g>'
        f'<rect x="{x}" y="{y}" width="{CARD_W}" height="{CARD_H}" rx="10" '
        f'fill="{p["surface"]}" stroke="{p["border"]}" stroke-width="1"/>'
        f'<rect x="{x + 20}" y="{y}" width="28" height="2" rx="1" fill="{p["primary"]}"/>'
        f'<g transform="translate({x + 20},{y + 18})">'
        f'<rect width="28" height="28" rx="7" fill="{p["surface-elevated"]}" '
        f'stroke="{p["border"]}" stroke-width="1"/>'
        f'{icon_svg("cap", p["primary"])}'
        f'</g>'
        f'<text x="{x + 60}" y="{y + 37.5}" font-family="{MONO}" font-size="12" '
        f'font-weight="700" letter-spacing="0.04em" fill="{p["primary"]}">02</text>'
        f'<text x="{x + 86}" y="{y + 38}" font-family="{SANS}" font-size="16" '
        f'font-weight="700" fill="{p["on-surface"]}">{escape(c["right_title"])}</text>'
        f'<line x1="{x + 20}" y1="{y + 56}" x2="{x + CARD_W - 20}" y2="{y + 56}" '
        f'stroke="{p["border"]}" stroke-width="1" opacity="0.65"/>'
        f'{"".join(items_svg)}'
        f'</g>'
    )


def build_svg(lang: str, theme: str, p: dict[str, str]) -> str:
    c = CONTENT[lang]
    dot_op = "0.045" if theme == "dark" else "0.05"
    glow_op = "0.20" if theme == "dark" else "0.14"

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{escape(c['aria'])}">
  <defs>
    <clipPath id="frame-clip">
      <rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="14"/>
    </clipPath>
    <linearGradient id="bg" x1="0" y1="0" x2="{W}" y2="{H}" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="{p['bg-from']}"/>
      <stop offset="1" stop-color="{p['bg-to']}"/>
    </linearGradient>
    <linearGradient id="top-rail" x1="0" y1="0" x2="{W}" y2="0" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="{p['accent-cobalt']}"/>
      <stop offset="0.5" stop-color="{p['accent-indigo']}"/>
      <stop offset="1" stop-color="{p['accent-violet']}"/>
    </linearGradient>
    <radialGradient id="glow-a" cx="0.5" cy="0.5" r="0.5">
      <stop offset="0" stop-color="{p['accent-cobalt']}" stop-opacity="{glow_op}"/>
      <stop offset="1" stop-color="{p['accent-cobalt']}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="glow-b" cx="0.5" cy="0.5" r="0.5">
      <stop offset="0" stop-color="{p['accent-violet']}" stop-opacity="{glow_op}"/>
      <stop offset="1" stop-color="{p['accent-violet']}" stop-opacity="0"/>
    </radialGradient>
    <pattern id="dots" width="26" height="26" patternUnits="userSpaceOnUse">
      <circle cx="1.5" cy="1.5" r="1.15" fill="{p['dot']}" opacity="{dot_op}"/>
    </pattern>
  </defs>

  <g clip-path="url(#frame-clip)">
    <rect width="{W}" height="{H}" fill="url(#bg)"/>
    <circle cx="1140" cy="20" r="260" fill="url(#glow-a)"/>
    <circle cx="180" cy="300" r="240" fill="url(#glow-b)"/>
    <rect width="{W}" height="{H}" fill="url(#dots)"/>
    <rect x="0" y="0" width="{W}" height="3" fill="url(#top-rail)"/>
  </g>
  <rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="14" fill="none" stroke="{p['border']}" stroke-width="1"/>

  <!-- Identity & Manifesto -->
  <g>
    <circle cx="46" cy="32" r="7.5" fill="{p['status-live']}" opacity="0.20"/>
    <circle cx="46" cy="32" r="3.5" fill="{p['status-live']}"/>
    <text x="60" y="36" font-family="{MONO}" font-size="11" font-weight="600" letter-spacing="0.08em" fill="{p['on-surface-muted']}">{escape(c['eyebrow'])}</text>
    <text x="{PAD}" y="72" font-family="{SANS}">{c['manifesto'](p)}</text>
  </g>
  {render_pills(p)}

  <!-- 2-Column Bento Cards -->
  {render_left_card(c, p)}
  {render_right_card(c, p)}
</svg>
"""


def main() -> None:
    themes = parse_design_colors(DESIGN_MD)
    OUT.mkdir(parents=True, exist_ok=True)
    for lang in ("zh", "en"):
        for theme in ("dark", "light"):
            svg = build_svg(lang, theme, themes[theme])
            path = OUT / f"profile-overview-{lang}-{theme}.svg"
            path.write_text(svg, encoding="utf-8")
            print(f"wrote {path.relative_to(ROOT)} ({len(svg)} bytes)")


if __name__ == "__main__":
    main()
