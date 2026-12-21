#!/usr/bin/env python3
"""Generate dark/light Tech Stack Matrix blueprint SVGs from DESIGN.md tokens.

Usage:
    python3 scripts/make_stack_card.py

Outputs:
    assets/tech-stack-{zh,en}-{dark,light}.svg
"""

from __future__ import annotations

import re
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent.parent
DESIGN_MD = ROOT / "DESIGN.md"
OUT = ROOT / "assets"

W, H = 1280, 388
PAD = 40
COL_GAP = 18
ROW_GAP = 16
CARD_W = 388
CARD_H = 128
GRID_Y0 = 96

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

DOMAINS = [
    ("01", "primary", "数据工程", "Data Engineering", ["Spark", "Flink", "Hive", "Hadoop", "SQL"]),
    ("02", "primary", "LLM 推理优化", "LLM Inference", ["vLLM (Source)", "KV Cache", "Quant / Sched", "PyTorch", "Triton", "PEFT"]),
    ("03", "secondary", "分布式与 Agent", "Distributed & Agents", ["Ray Core/Train/Data", "Mooncake", "LangChain", "LangGraph", "Multi-Agent", "RAG"]),
    ("04", "status-live", "后端与云原生", "Backend & Cloud", ["Go", "TypeScript", "React 19", "AWS Go CDK", "K3s", "Nginx"]),
    ("05", "primary", "存储与运维", "Storage & Systems", ["MySQL", "PostgreSQL", "Redis", "Docker", "Kubernetes", "Prometheus"]),
    ("06", "secondary", "形式化与工程", "Formal & Craft", ["Lean 4", "HF Transformers", "LLM-as-Judge", "Context Eng.", "Linux", "Git"]),
]

HEADERS = {
    "zh": {
        "aria": "技术栈全景：数据工程、LLM 推理优化、分布式与 Agent、后端云原生、存储运维与 Lean 4 形式化验证",
        "eyebrow": "STACK  ·  TECHNICAL ARCHITECTURE MATRIX",
        "title": "技术栈全景",
        "pill": "6 大领域 · 35 项技术",
    },
    "en": {
        "aria": "Technical Stack Matrix: Data Engineering, LLM Inference, Distributed & Agents, Backend & Cloud, Storage & Systems, Formal & Craft",
        "eyebrow": "STACK  ·  TECHNICAL ARCHITECTURE MATRIX",
        "title": "Technical Stack Matrix",
        "pill": "6 DOMAINS · 35 TOOLS",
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


def chip_width(label: str) -> int:
    # Conservative width for 11.5px monospace labels + 20px horizontal padding
    return int(round(len(label) * 7.25 + 22))


def render_chips(items: list[str], x0: int, y0: int, max_w: int, p: dict[str, str]) -> str:
    parts = []
    cx, cy = x0, y0
    ch, gx, gy = 25, 7, 8
    for label in items:
        cw = chip_width(label)
        if cx > x0 and (cx - x0 + cw) > max_w:
            cx = x0
            cy += ch + gy
        parts.append(
            f'<rect x="{cx}" y="{cy}" width="{cw}" height="{ch}" rx="5" '
            f'fill="{p["pill-bg"]}" stroke="{p["border"]}" stroke-width="1"/>'
            f'<text x="{cx + cw / 2:.1f}" y="{cy + 16.5:.1f}" text-anchor="middle" '
            f'font-family="{MONO}" font-size="11.5" font-weight="600" '
            f'fill="{p["pill-text"]}">{escape(label)}</text>'
        )
        cx += cw + gx
    return "".join(parts)


def render_grid(lang: str, p: dict[str, str]) -> str:
    parts = []
    for idx, (num, accent_key, title_zh, title_en, items) in enumerate(DOMAINS):
        col = idx % 3
        row = idx // 3
        x = PAD + col * (CARD_W + COL_GAP)
        y = GRID_Y0 + row * (CARD_H + ROW_GAP)
        accent = p[accent_key]
        title = title_zh if lang == "zh" else title_en
        parts.append(
            f'<g>'
            f'<rect x="{x}" y="{y}" width="{CARD_W}" height="{CARD_H}" rx="10" '
            f'fill="{p["surface"]}" stroke="{p["border"]}" stroke-width="1"/>'
            f'<rect x="{x + 18}" y="{y}" width="26" height="2" rx="1" fill="{accent}"/>'
            f'<text x="{x + 18}" y="{y + 30}" font-family="{MONO}" font-size="11.5" '
            f'font-weight="700" fill="{accent}">{escape(num)}</text>'
            f'<text x="{x + 42}" y="{y + 30.5}" font-family="{SANS}" font-size="15" '
            f'font-weight="700" fill="{p["on-surface"]}">{escape(title)}</text>'
            f'<line x1="{x + 18}" y1="{y + 44}" x2="{x + CARD_W - 18}" y2="{y + 44}" '
            f'stroke="{p["border"]}" stroke-width="1" opacity="0.65"/>'
            f'{render_chips(items, x + 18, y + 56, CARD_W - 36, p)}'
            f'</g>'
        )
    return "\n  ".join(parts)


def build_svg(lang: str, theme: str, p: dict[str, str]) -> str:
    h = HEADERS[lang]
    dot_op = "0.045" if theme == "dark" else "0.05"
    glow_op = "0.20" if theme == "dark" else "0.14"
    pill_w = 166

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{escape(h['aria'])}">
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
    <circle cx="180" cy="370" r="260" fill="url(#glow-b)"/>
    <rect width="{W}" height="{H}" fill="url(#dots)"/>
    <rect x="0" y="0" width="{W}" height="3" fill="url(#top-rail)"/>
  </g>
  <rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="14" fill="none" stroke="{p['border']}" stroke-width="1"/>

  <g>
    <circle cx="46" cy="31" r="7.5" fill="{p['status-live']}" opacity="0.20"/>
    <circle cx="46" cy="31" r="3.5" fill="{p['status-live']}"/>
    <text x="60" y="35" font-family="{MONO}" font-size="11" font-weight="600" letter-spacing="0.08em" fill="{p['on-surface-muted']}">{escape(h['eyebrow'])}</text>
    <text x="{PAD}" y="69" font-family="{SANS}" font-size="22" font-weight="700" letter-spacing="-0.01em" fill="{p['on-surface']}">{escape(h['title'])}</text>
    <rect x="{W - PAD - pill_w}" y="42" width="{pill_w}" height="28" rx="6" fill="{p['pill-bg']}" stroke="{p['border-strong']}" stroke-width="1"/>
    <text x="{W - PAD - pill_w / 2:.1f}" y="60.5" text-anchor="middle" font-family="{MONO}" font-size="11.5" font-weight="600" fill="{p['pill-text']}">{escape(h['pill'])}</text>
  </g>

  {render_grid(lang, p)}
</svg>
"""


def main() -> None:
    themes = parse_design_colors(DESIGN_MD)
    OUT.mkdir(parents=True, exist_ok=True)
    for lang in ("zh", "en"):
        for theme in ("dark", "light"):
            svg = build_svg(lang, theme, themes[theme])
            path = OUT / f"tech-stack-{lang}-{theme}.svg"
            path.write_text(svg, encoding="utf-8")
            print(f"wrote {path.relative_to(ROOT)} ({len(svg)} bytes)")


if __name__ == "__main__":
    main()
