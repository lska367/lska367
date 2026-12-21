#!/usr/bin/env python3
"""Generate Act I flagship Hero Dossier SVGs (dark/light, zh/en) from DESIGN.md.

Single-source narrative anchor combining identity, personal manifesto, unifying
systems thesis, and the 3-column foundation strip (Experience | Education & Honor
| Core Focus Vectors). This is the ONLY card on the profile wearing the 3px
gradient top rail so clear visual hierarchy guides the reader top-to-bottom.

Usage:
    python3 scripts/make_hero_dossier.py
"""

from __future__ import annotations

import re
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent.parent
DESIGN_MD = ROOT / "DESIGN.md"
OUT = ROOT / "assets"

W, H = 1280, 504
PAD = 40
COL_W = 388
COL_GAP = 18
STRIP_Y = 260
STRIP_H = 216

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

CONTENT = {
    "zh": {
        "aria": "杨锴（Kai Yang · lska367）个人档案：做一个有思考的奶龙 — AI 与数据系统工程师",
        "eyebrow": "ONLINE  ·  AI SYSTEMS & DATA INFRA",
        "name_sub": "杨锴 · lska367",
        "manifesto": lambda p: (
            f'<tspan font-size="20" font-weight="700" fill="{p["on-surface"]}">做一个有思考的奶龙</tspan>'
            f'<tspan font-size="16" fill="{p["border-strong"]}">   —   </tspan>'
            f'<tspan font-size="16.5" font-weight="600" fill="{p["primary"]}">Make AI usable everywhere</tspan>'
        ),
        "thesis": [
            "专注构建「快、稳、可验证」的 AI 与数据生产系统 — 向下深入 GPU 算子、KV Cache 与分布式推理，",
            "向上打通大规模数据归因链路、双轨云原生平台与 Lean 4 形式化验证。",
        ],
        "cols": {
            "exp_title": "职业经历",
            "exp_items": [
                (
                    True,
                    "字节跳动",
                    "2026.11 –",
                    "国际化广告与交易 · 大数据开发实习生",
                    "TikTok 广告转化归因与数据链路优化",
                ),
                (
                    False,
                    "益普索（中国）",
                    "2025.12 – 2026.02",
                    "AI Lab · AI 算法实习生",
                    "大模型应用与算法工程实践",
                ),
            ],
            "edu_title": "学历与荣誉",
            "edu_items": [
                (True, "华东师范大学", "2026.09 –", "计科院 · 人工智能硕士（保研）"),
                (False, "东北林业大学", "2022 – 2026", "计智院 · 数据科学与大数据技术"),
            ],
            "honor": "2025 国家励志奖学金 · 东北林业大学",
            "focus_title": "核心聚焦",
            "focus_items": [
                ("A", "大规模数据链路", "TikTok 广告归因算法与链路调优"),
                ("B", "GPU / LLM 推理", "Tensor Core 迁移 · KV Cache · vLLM/Mooncake"),
                ("C", "云原生与形式化", "K3s / AWS Go CDK 双轨架构 · Lean 4 证明"),
            ],
        },
    },
    "en": {
        "aria": "Kai Yang (lska367) Dossier: Be a thinking Nailong — AI & Data Systems Engineer",
        "eyebrow": "ONLINE  ·  AI SYSTEMS & DATA INFRA",
        "name_sub": "杨锴 · lska367",
        "manifesto": lambda p: (
            f'<tspan font-size="19" font-weight="700" fill="{p["on-surface"]}">Be a thinking Nailong</tspan>'
            f'<tspan font-size="14" fill="{p["on-surface-muted"]}"> (做一个有思考的奶龙)</tspan>'
            f'<tspan font-size="15.5" fill="{p["border-strong"]}">   —   </tspan>'
            f'<tspan font-size="16" font-weight="600" fill="{p["primary"]}">Make AI usable everywhere</tspan>'
        ),
        "thesis": [
            "Building fast, reliable, and verifiable AI & data systems — from pre-Ampere GPU kernels, KV-cache",
            "scheduling, and distributed inference up to ads attribution pipelines, dual-track cloud infra, and Lean 4 proofs.",
        ],
        "cols": {
            "exp_title": "Experience",
            "exp_items": [
                (
                    True,
                    "ByteDance",
                    "2026.11 –",
                    "Int'l Ads & Transactions · Big Data Intern",
                    "TikTok Ads attribution & data pipelines",
                ),
                (
                    False,
                    "Ipsos (China)",
                    "2025.12 – 2026.02",
                    "AI Lab · AI Algorithm Intern",
                    "LLM apps & algorithm engineering",
                ),
            ],
            "edu_title": "Education & Honor",
            "edu_items": [
                (True, "ECNU · East China Normal", "2026.09 –", "M.S. in AI (Recommended Admission)"),
                (False, "NEFU · NE Forestry Univ.", "2022 – 2026", "B.S. in Data Science & Big Data"),
            ],
            "honor": "2025 National Inspirational Scholarship · NEFU",
            "focus_title": "Focus Vectors",
            "focus_items": [
                ("A", "Data Pipelines", "TikTok Ads attribution & pipeline tuning"),
                ("B", "GPU / LLM Inference", "Tensor Core porting · KV Cache · Mooncake"),
                ("C", "Cloud & Verification", "K3s / AWS Go CDK infra · Lean 4 proofs"),
            ],
        },
    },
}


def parse_design_colors(path: Path) -> dict[str, dict[str, str]]:
    text = path.read_text(encoding="utf-8")
    sec_match = re.search(r"##\s+Colors\b.*?```yaml\s*\n(.*?)```", text, flags=re.DOTALL)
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
    if kind == "award":
        return (
            f'<g fill="none" stroke="{stroke}" stroke-width="1.5" '
            f'stroke-linecap="round" stroke-linejoin="round">'
            f'<circle cx="7" cy="5.5" r="3.2"/>'
            f'<path d="M5.1 8.3 4.3 12.8 7 11.4 9.7 12.8 8.9 8.3"/>'
            f'</g>'
        )
    return ""


def render_col_header(x: int, y: int, idx: str, title: str, accent: str, p: dict[str, str]) -> str:
    return (
        f'<rect x="{x}" y="{y}" width="{COL_W}" height="{STRIP_H}" rx="10" '
        f'fill="{p["surface"]}" stroke="{p["border"]}" stroke-width="1"/>'
        f'<rect x="{x + 18}" y="{y}" width="26" height="2" rx="1" fill="{accent}"/>'
        f'<text x="{x + 18}" y="{y + 29}" font-family="{MONO}" font-size="11" '
        f'font-weight="700" letter-spacing="0.06em" fill="{accent}">{escape(idx)}</text>'
        f'<text x="{x + 42}" y="{y + 29.5}" font-family="{SANS}" font-size="14.5" '
        f'font-weight="700" fill="{p["on-surface"]}">{escape(title)}</text>'
        f'<line x1="{x + 18}" y1="{y + 44}" x2="{x + COL_W - 18}" y2="{y + 44}" '
        f'stroke="{p["border"]}" stroke-width="1" opacity="0.65"/>'
    )


def render_exp_col(cols: dict, p: dict[str, str]) -> str:
    x, y = PAD, STRIP_Y
    out = [render_col_header(x, y, "01", cols["exp_title"], p["status-live"], p)]
    out.append(
        f'<line x1="{x + 24}" y1="{y + 72}" x2="{x + 24}" y2="{y + 138}" '
        f'stroke="{p["border-strong"]}" stroke-width="1.5" stroke-dasharray="3 3"/>'
    )
    for i, (active, org, period, role, desc) in enumerate(cols["exp_items"]):
        iy = y + 70 + i * 74
        if active:
            out.append(
                f'<circle cx="{x + 24}" cy="{iy - 4}" r="6.5" fill="{p["status-live"]}" opacity="0.18"/>'
                f'<circle cx="{x + 24}" cy="{iy - 4}" r="3.4" fill="{p["status-live"]}"/>'
            )
            date_fill = p["status-live"]
        else:
            out.append(
                f'<circle cx="{x + 24}" cy="{iy - 4}" r="4" fill="{p["surface"]}" '
                f'stroke="{p["secondary"]}" stroke-width="2"/>'
            )
            date_fill = p["on-surface-muted"]
        out.append(
            f'<text x="{x + 40}" y="{iy}" font-family="{SANS}" font-size="14" '
            f'font-weight="700" fill="{p["on-surface"]}">{escape(org)}</text>'
            f'<text x="{x + COL_W - 18}" y="{iy - 0.5}" text-anchor="end" '
            f'font-family="{MONO}" font-size="11" font-weight="600" fill="{date_fill}">{escape(period)}</text>'
            f'<text x="{x + 40}" y="{iy + 21}" font-family="{SANS}" font-size="12" '
            f'fill="{p["on-surface-secondary"]}">{escape(role)}</text>'
            f'<text x="{x + 40}" y="{iy + 40}" font-family="{SANS}" font-size="11.5" '
            f'fill="{p["on-surface-muted"]}">{escape(desc)}</text>'
        )
    return "".join(out)


def render_edu_col(cols: dict, p: dict[str, str]) -> str:
    x, y = PAD + COL_W + COL_GAP, STRIP_Y
    out = [render_col_header(x, y, "02", cols["edu_title"], p["primary"], p)]
    out.append(
        f'<line x1="{x + 24}" y1="{y + 72}" x2="{x + 24}" y2="{y + 124}" '
        f'stroke="{p["border-strong"]}" stroke-width="1.5" stroke-dasharray="3 3"/>'
    )
    for i, (active, school, period, deg) in enumerate(cols["edu_items"]):
        iy = y + 70 + i * 56
        if active:
            out.append(
                f'<circle cx="{x + 24}" cy="{iy - 4}" r="6.5" fill="{p["primary"]}" opacity="0.18"/>'
                f'<circle cx="{x + 24}" cy="{iy - 4}" r="3.4" fill="{p["primary"]}"/>'
            )
            date_fill = p["primary"]
        else:
            out.append(
                f'<circle cx="{x + 24}" cy="{iy - 4}" r="4" fill="{p["surface"]}" '
                f'stroke="{p["secondary"]}" stroke-width="2"/>'
            )
            date_fill = p["on-surface-muted"]
        out.append(
            f'<text x="{x + 40}" y="{iy}" font-family="{SANS}" font-size="13.5" '
            f'font-weight="700" fill="{p["on-surface"]}">{escape(school)}</text>'
            f'<text x="{x + COL_W - 18}" y="{iy - 0.5}" text-anchor="end" '
            f'font-family="{MONO}" font-size="11" font-weight="600" fill="{date_fill}">{escape(period)}</text>'
            f'<text x="{x + 40}" y="{iy + 20}" font-family="{SANS}" font-size="12" '
            f'fill="{p["on-surface-secondary"]}">{escape(deg)}</text>'
        )

    # Compact Honor pill inside Education column
    hx, hy, hw, hh = x + 18, y + 166, COL_W - 36, 32
    out.append(
        f'<rect x="{hx}" y="{hy}" width="{hw}" height="{hh}" rx="6" '
        f'fill="{p["surface-elevated"]}" stroke="{p["border"]}" stroke-width="1"/>'
        f'<g transform="translate({hx + 10},{hy + 9})">{icon_svg("award", p["secondary"])}</g>'
        f'<text x="{hx + 30}" y="{hy + 20.5}" font-family="{SANS}" font-size="12" '
        f'font-weight="600" fill="{p["on-surface-secondary"]}">{escape(cols["honor"])}</text>'
    )
    return "".join(out)


def render_focus_col(cols: dict, p: dict[str, str]) -> str:
    x, y = PAD + 2 * (COL_W + COL_GAP), STRIP_Y
    out = [render_col_header(x, y, "03", cols["focus_title"], p["secondary"], p)]
    for i, (tag, title, sub) in enumerate(cols["focus_items"]):
        iy = y + 71 + i * 48
        out.append(
            f'<rect x="{x + 18}" y="{iy - 12}" width="22" height="19" rx="4" '
            f'fill="{p["pill-bg"]}" stroke="{p["border"]}" stroke-width="1"/>'
            f'<text x="{x + 29}" y="{iy + 1.5}" text-anchor="middle" '
            f'font-family="{MONO}" font-size="10.5" font-weight="700" fill="{p["secondary"]}">{escape(tag)}</text>'
            f'<text x="{x + 50}" y="{iy + 1.5}" font-family="{SANS}" font-size="13.5" '
            f'font-weight="700" fill="{p["on-surface"]}">{escape(title)}</text>'
            f'<text x="{x + 50}" y="{iy + 21}" font-family="{SANS}" font-size="12" '
            f'fill="{p["on-surface-muted"]}">{escape(sub)}</text>'
        )
    return "".join(out)


def build_svg(lang: str, theme: str, p: dict[str, str]) -> str:
    c = CONTENT[lang]
    dot_op = "0.05" if theme == "dark" else "0.055"
    glow_op = "0.24" if theme == "dark" else "0.16"
    grid_op = "0.16" if theme == "dark" else "0.32"
    crest_fill_op = "0.80" if theme == "dark" else "0.88"

    grid_lines = []
    for gx in (1000, 1060, 1120, 1180, 1240):
        grid_lines.append(
            f'<line x1="{gx}" y1="0" x2="{gx}" y2="242" stroke="{p["border"]}" stroke-width="1" opacity="{grid_op}"/>'
        )
    for gy in (54, 114, 174):
        grid_lines.append(
            f'<line x1="960" y1="{gy}" x2="{W}" y2="{gy}" stroke="{p["border"]}" stroke-width="1" opacity="{grid_op}"/>'
        )

    cx, cy, cw, ch, tick, pad = 1108, 56, 118, 118, 13, 12
    rx1, ry1, rx2, ry2 = cx - pad, cy - pad, cx + cw + pad, cy + ch + pad
    reticles = (
        f'<g fill="none" stroke="{p["primary"]}" stroke-width="1.5" stroke-linecap="round" opacity="0.85">'
        f'<path d="M{rx1},{ry1 + tick} V{ry1} H{rx1 + tick}"/>'
        f'<path d="M{rx2 - tick},{ry1} H{rx2} V{ry1 + tick}"/>'
        f'<path d="M{rx1},{ry2 - tick} V{ry2} H{rx1 + tick}"/>'
        f'<path d="M{rx2 - tick},{ry2} H{rx2} V{ry2 - tick}"/>'
        f'</g>'
    )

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
    <linearGradient id="accent-bar" x1="{PAD}" y1="0" x2="{PAD + 144}" y2="0" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="{p['accent-cobalt']}"/>
      <stop offset="0.55" stop-color="{p['accent-indigo']}"/>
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
    <circle cx="1140" cy="40" r="340" fill="url(#glow-a)"/>
    <circle cx="180" cy="480" r="280" fill="url(#glow-b)"/>
    {"".join(grid_lines)}
    <rect width="{W}" height="{H}" fill="url(#dots)"/>
    <rect x="0" y="0" width="{W}" height="3" fill="url(#top-rail)"/>
  </g>
  <rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="14" fill="none" stroke="{p['border']}" stroke-width="1"/>

  <!-- Status Pill -->
  <g>
    <rect x="{PAD}" y="28" width="272" height="24" rx="12" fill="{p['pill-bg']}" stroke="{p['border-strong']}" stroke-width="1"/>
    <circle cx="{PAD + 16}" cy="40" r="6" fill="{p['status-live']}" opacity="0.22"/>
    <circle cx="{PAD + 16}" cy="40" r="3" fill="{p['status-live']}"/>
    <text x="{PAD + 30}" y="44" font-family="{MONO}" font-size="10.5" font-weight="600" letter-spacing="0.08em" fill="{p['pill-text']}">{escape(c['eyebrow'])}</text>
  </g>

  <!-- Identity + Manifesto + Unifying Systems Thesis -->
  <g font-family="{SANS}">
    <text x="{PAD}" y="98">
      <tspan font-size="44" font-weight="700" letter-spacing="-1" fill="{p['on-surface']}">Kai Yang</tspan>
      <tspan dx="12" font-size="17" fill="{p['on-surface-muted']}">{escape(c['name_sub'])}</tspan>
    </text>
    <text x="{PAD}" y="135">{c['manifesto'](p)}</text>
    <rect x="{PAD}" y="152" width="144" height="3" rx="1.5" fill="url(#accent-bar)"/>
    <text x="{PAD}" y="185" font-size="14.5" fill="{p['on-surface-secondary']}">{escape(c['thesis'][0])}</text>
    <text x="{PAD}" y="210" font-size="14.5" fill="{p['on-surface-secondary']}">{escape(c['thesis'][1])}</text>
  </g>

  <!-- Monogram Crest -->
  {reticles}
  <g transform="translate({cx},{cy})">
    <rect width="{cw}" height="{ch}" rx="22" fill="none" stroke="url(#accent-bar)" stroke-width="2"/>
    <rect x="8" y="8" width="{cw - 16}" height="{ch - 16}" rx="16" fill="{p['surface']}" opacity="{crest_fill_op}" stroke="{p['border']}" stroke-width="1"/>
    <text x="{cw / 2:.0f}" y="72" text-anchor="middle" font-size="42" font-weight="700" letter-spacing="-1" font-family="{MONO}" fill="{p['on-surface']}">KY</text>
    <text x="{cw / 2:.0f}" y="94" text-anchor="middle" font-size="9.5" font-weight="600" letter-spacing="0.16em" font-family="{MONO}" fill="{p['primary']}">LSKA367</text>
  </g>

  <!-- Internal Section Divider -->
  <line x1="{PAD}" y1="240" x2="{W - PAD}" y2="240" stroke="{p['border']}" stroke-width="1" opacity="0.85"/>

  <!-- 3-Column Single-Source Foundation Strip -->
  {render_exp_col(c['cols'], p)}
  {render_edu_col(c['cols'], p)}
  {render_focus_col(c['cols'], p)}
</svg>
"""


def main() -> None:
    themes = parse_design_colors(DESIGN_MD)
    OUT.mkdir(parents=True, exist_ok=True)
    for lang in ("zh", "en"):
        for theme in ("dark", "light"):
            svg = build_svg(lang, theme, themes[theme])
            path = OUT / f"hero-dossier-{lang}-{theme}.svg"
            path.write_text(svg, encoding="utf-8")
            print(f"wrote {path.relative_to(ROOT)} ({len(svg)} bytes)")


if __name__ == "__main__":
    main()
