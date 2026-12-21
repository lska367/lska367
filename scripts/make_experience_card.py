#!/usr/bin/env python3
"""Generate dark/light Focus, Experience & Honors blueprint SVGs from DESIGN.md.

Usage:
    python3 scripts/make_experience_card.py

Outputs:
    assets/focus-experience-{zh,en}-{dark,light}.svg
"""

from __future__ import annotations

import re
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent.parent
DESIGN_MD = ROOT / "DESIGN.md"
OUT = ROOT / "assets"

W, H = 1280, 376
PAD = 40
GAP = 16
CARD_Y = 96
CARD_W = 592
CARD_H = 256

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

PILLS = [("Research", 82), ("Production", 94), ("Honors", 72)]

CONTENT = {
    "zh": {
        "aria": "研究聚焦、字节跳动与益普索实习经历及国家励志奖学金",
        "eyebrow": "FOCUS  ·  EXPERIENCE  ·  HONORS",
        "title": "研究聚焦、实习经历与荣誉",
        "left_title": "目前聚焦",
        "focus_items": [
            ("01", "广告转化归因与数据链路", "TikTok 广告业务归因算法迭代与数据链路优化（字节跳动实习）"),
            ("02", "KV Cache 量化与分层调度", "面向长上下文的可复现 LLM 推理系统设计与压测"),
            ("03", "分布式 LLM 推理与容器化", "Ray / vLLM 源码调优，K8s + Mooncake 跨节点 KV 传输"),
            ("04", "双轨云原生与形式化验证", "K3s / AWS Go CDK 多云基础设施与 Lean 4 不变量机检证明"),
        ],
        "right_title": "工作经历与荣誉",
        "exp_items": [
            (
                True,
                "字节跳动 · 国际化广告与交易部门",
                "2026.11 –",
                "status-live",
                "大数据开发实习生 · TikTok 广告转化归因算法与数据链路优化",
            ),
            (
                False,
                "益普索（中国）咨询有限公司 · AI Lab",
                "2025.12 – 2026.02",
                "on-surface-muted",
                "AI 算法实习生 · 大模型应用与算法工程实践",
            ),
        ],
        "honor_tag": "HONOR · 2025",
        "honor_text": "东北林业大学 · 国家励志奖学金",
    },
    "en": {
        "aria": "Current focus, internships at ByteDance and Ipsos, and National Inspirational Scholarship",
        "eyebrow": "FOCUS  ·  EXPERIENCE  ·  HONORS",
        "title": "Current Focus, Experience & Honors",
        "left_title": "Current Focus",
        "focus_items": [
            ("01", "Ads Attribution & Data Pipelines", "TikTok Ads conversion attribution & pipeline optimization (ByteDance)"),
            ("02", "KV Cache Quantization & Scheduling", "Reproducible layer-wise KV cache system design & benchmarking"),
            ("03", "Distributed LLM Inference & K8s", "Ray / vLLM source-level tuning; containerized vLLM + Mooncake"),
            ("04", "Cloud-Native AI & Formal Proofs", "Dual-track K3s / AWS Go CDK infra & Lean 4 invariant verification"),
        ],
        "right_title": "Experience & Honors",
        "exp_items": [
            (
                True,
                "ByteDance · International Ads & Transactions",
                "2026.11 –",
                "status-live",
                "Big Data Dev Intern · TikTok Ads conversion attribution & pipelines",
            ),
            (
                False,
                "Ipsos (China) · AI Lab",
                "2025.12 – 2026.02",
                "on-surface-muted",
                "AI Algorithm Intern · LLM application & algorithm engineering",
            ),
        ],
        "honor_tag": "HONOR · 2025",
        "honor_text": "Northeast Forestry University · National Inspirational Scholarship",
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
    if kind == "compass":
        body = (
            '<circle cx="8" cy="8" r="6"/>'
            '<polygon points="10.8 5.2 9.1 9.1 5.2 10.8 6.9 6.9 10.8 5.2"/>'
        )
    elif kind == "briefcase":
        body = (
            '<rect x="2" y="5" width="12" height="8.5" rx="1.5"/>'
            '<path d="M5.5 5V3.7A1.2 1.2 0 0 1 6.7 2.5h2.6a1.2 1.2 0 0 1 1.2 1.2V5"/>'
            '<line x1="2" y1="8.7" x2="14" y2="8.7"/>'
        )
    else:  # award
        body = (
            '<circle cx="8" cy="6" r="3.8"/>'
            '<path d="M5.8 9.2 4.8 14.5 8 12.8 11.2 14.5 10.2 9.2"/>'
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
    y = 42
    h = 28
    parts = []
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
    rows = []
    for idx, (tag, title, sub) in enumerate(c["focus_items"]):
        ry = y + 76 + idx * 46
        rows.append(
            f'<rect x="{x + 20}" y="{ry - 12}" width="24" height="19" rx="4" '
            f'fill="{p["pill-bg"]}" stroke="{p["border"]}" stroke-width="1"/>'
            f'<text x="{x + 32}" y="{ry + 1.5}" text-anchor="middle" '
            f'font-family="{MONO}" font-size="10.5" font-weight="700" '
            f'fill="{p["primary"]}">{escape(tag)}</text>'
            f'<text x="{x + 56}" y="{ry + 2}" font-family="{SANS}" font-size="14" '
            f'font-weight="700" fill="{p["on-surface"]}">{escape(title)}</text>'
            f'<text x="{x + 56}" y="{ry + 21}" font-family="{SANS}" font-size="12.5" '
            f'fill="{p["on-surface-secondary"]}">{escape(sub)}</text>'
        )
    return (
        f'<g>'
        f'<rect x="{x}" y="{y}" width="{CARD_W}" height="{CARD_H}" rx="10" '
        f'fill="{p["surface"]}" stroke="{p["border"]}" stroke-width="1"/>'
        f'<rect x="{x + 20}" y="{y}" width="28" height="2" rx="1" fill="{p["primary"]}"/>'
        f'<g transform="translate({x + 20},{y + 15})">'
        f'<rect width="28" height="28" rx="7" fill="{p["surface-elevated"]}" '
        f'stroke="{p["border"]}" stroke-width="1"/>'
        f'{icon_svg("compass", p["primary"])}'
        f'</g>'
        f'<text x="{x + 60}" y="{y + 34.5}" font-family="{MONO}" font-size="12" '
        f'font-weight="700" letter-spacing="0.04em" fill="{p["primary"]}">01</text>'
        f'<text x="{x + 86}" y="{y + 35}" font-family="{SANS}" font-size="16" '
        f'font-weight="700" fill="{p["on-surface"]}">{escape(c["left_title"])}</text>'
        f'<line x1="{x + 20}" y1="{y + 52}" x2="{x + CARD_W - 20}" y2="{y + 52}" '
        f'stroke="{p["border"]}" stroke-width="1" opacity="0.65"/>'
        f'{"".join(rows)}'
        f'</g>'
    )


def render_right_card(c: dict, p: dict[str, str]) -> str:
    x, y = PAD + CARD_W + GAP, CARD_Y
    items = [
        f'<line x1="{x + 28}" y1="{y + 84}" x2="{x + 28}" y2="{y + 132}" '
        f'stroke="{p["border-strong"]}" stroke-width="1.5" stroke-dasharray="3 3"/>'
    ]
    for idx, (is_current, org, period, date_key, desc) in enumerate(c["exp_items"]):
        iy = y + 80 + idx * 60
        if is_current:
            node = (
                f'<circle cx="{x + 28}" cy="{iy - 4}" r="7" fill="{p["status-live"]}" opacity="0.18"/>'
                f'<circle cx="{x + 28}" cy="{iy - 4}" r="3.6" fill="{p["status-live"]}"/>'
            )
        else:
            node = (
                f'<circle cx="{x + 28}" cy="{iy - 4}" r="4.2" fill="{p["surface"]}" '
                f'stroke="{p["secondary"]}" stroke-width="2"/>'
            )
        items.append(
            f'{node}'
            f'<text x="{x + 46}" y="{iy}" font-family="{SANS}" font-size="14.5" '
            f'font-weight="700" fill="{p["on-surface"]}">{escape(org)}</text>'
            f'<text x="{x + CARD_W - 22}" y="{iy - 0.5}" text-anchor="end" '
            f'font-family="{MONO}" font-size="11.5" font-weight="600" '
            f'fill="{p[date_key]}">{escape(period)}</text>'
            f'<text x="{x + 46}" y="{iy + 22}" font-family="{SANS}" font-size="12.5" '
            f'fill="{p["on-surface-secondary"]}">{escape(desc)}</text>'
        )

    # Inset Honors strip
    hx, hy, hw, hh = x + 20, y + 186, CARD_W - 40, 50
    honor = (
        f'<g>'
        f'<rect x="{hx}" y="{hy}" width="{hw}" height="{hh}" rx="8" '
        f'fill="{p["surface-elevated"]}" stroke="{p["border"]}" stroke-width="1"/>'
        f'<g transform="translate({hx + 12},{hy + 11})">'
        f'{icon_svg("award", p["secondary"])}'
        f'</g>'
        f'<text x="{hx + 46}" y="{hy + 22}" font-family="{MONO}" font-size="10.5" '
        f'font-weight="700" letter-spacing="0.06em" fill="{p["secondary"]}">{escape(c["honor_tag"])}</text>'
        f'<text x="{hx + 46}" y="{hy + 39}" font-family="{SANS}" font-size="13.5" '
        f'font-weight="700" fill="{p["on-surface"]}">{escape(c["honor_text"])}</text>'
        f'</g>'
    )

    return (
        f'<g>'
        f'<rect x="{x}" y="{y}" width="{CARD_W}" height="{CARD_H}" rx="10" '
        f'fill="{p["surface"]}" stroke="{p["border"]}" stroke-width="1"/>'
        f'<rect x="{x + 20}" y="{y}" width="28" height="2" rx="1" fill="{p["status-live"]}"/>'
        f'<g transform="translate({x + 20},{y + 15})">'
        f'<rect width="28" height="28" rx="7" fill="{p["surface-elevated"]}" '
        f'stroke="{p["border"]}" stroke-width="1"/>'
        f'{icon_svg("briefcase", p["primary"])}'
        f'</g>'
        f'<text x="{x + 60}" y="{y + 34.5}" font-family="{MONO}" font-size="12" '
        f'font-weight="700" letter-spacing="0.04em" fill="{p["primary"]}">02</text>'
        f'<text x="{x + 86}" y="{y + 35}" font-family="{SANS}" font-size="16" '
        f'font-weight="700" fill="{p["on-surface"]}">{escape(c["right_title"])}</text>'
        f'<line x1="{x + 20}" y1="{y + 52}" x2="{x + CARD_W - 20}" y2="{y + 52}" '
        f'stroke="{p["border"]}" stroke-width="1" opacity="0.65"/>'
        f'{"".join(items)}'
        f'{honor}'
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
    <circle cx="1140" cy="30" r="280" fill="url(#glow-a)"/>
    <circle cx="180" cy="360" r="260" fill="url(#glow-b)"/>
    <rect width="{W}" height="{H}" fill="url(#dots)"/>
    <rect x="0" y="0" width="{W}" height="3" fill="url(#top-rail)"/>
  </g>
  <rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="14" fill="none" stroke="{p['border']}" stroke-width="1"/>

  <g>
    <circle cx="46" cy="31" r="7.5" fill="{p['status-live']}" opacity="0.20"/>
    <circle cx="46" cy="31" r="3.5" fill="{p['status-live']}"/>
    <text x="60" y="35" font-family="{MONO}" font-size="11" font-weight="600" letter-spacing="0.08em" fill="{p['on-surface-muted']}">{escape(c['eyebrow'])}</text>
    <text x="{PAD}" y="69" font-family="{SANS}" font-size="22" font-weight="700" letter-spacing="-0.01em" fill="{p['on-surface']}">{escape(c['title'])}</text>
  </g>
  {render_pills(p)}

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
            path = OUT / f"focus-experience-{lang}-{theme}.svg"
            path.write_text(svg, encoding="utf-8")
            print(f"wrote {path.relative_to(ROOT)} ({len(svg)} bytes)")


if __name__ == "__main__":
    main()
