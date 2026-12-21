#!/usr/bin/env python3
"""Generate dark/light 3-Layer Systems Stack SVGs mapped to real engineering work.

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

W, H = 1280, 368
PAD = 40
ROW_W = 1200
ROW_H = 78
ROW_GAP = 12
ROW_Y0 = 92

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

LAYERS = [
    (
        "L3",
        "status-live",
        "生产平台、云原生与形式化验证",
        "Production Platform, Cloud-Native & Formal Proofs",
        "← StarLab",
        ["Go", "TypeScript", "React 19", "AWS Go CDK", "K3s", "Docker", "Kubernetes", "Nginx", "Prometheus", "Lean 4"],
    ),
    (
        "L2",
        "primary",
        "大规模数据工程与分布式系统",
        "Large-Scale Data Engineering & Distributed Systems",
        "← ByteDance",
        ["Spark", "Flink", "Hive", "Hadoop", "SQL", "Ray Core/Train/Data", "MySQL", "PostgreSQL", "Redis", "Linux", "Git"],
    ),
    (
        "L1",
        "secondary",
        "GPU 推理优化与大模型应用",
        "GPU Inference Optimization & LLM Applications",
        "← volta-t2iopt · ECNU",
        ["PyTorch", "Triton", "vLLM", "KV Cache", "Quant / FP16", "Mooncake", "PEFT", "HF Transformers", "LangGraph", "Multi-Agent · RAG", "LLM-as-Judge"],
    ),
]

HEADERS = {
    "zh": {
        "aria": "三层技术栈全景：L3 生产平台与形式化验证（StarLab）、L2 大规模数据与分布式（ByteDance）、L1 GPU 推理与大模型应用（volta-t2iopt · ECNU）",
        "eyebrow": "SYSTEMS ARCHITECTURE  ·  THREE-LAYER CAPABILITY MAP",
        "title": "三层技术栈全景 · 与工程实践一一对应",
    },
    "en": {
        "aria": "Three-Layer Technical Stack: L3 Platform & Proofs (StarLab), L2 Data & Distributed (ByteDance), L1 GPU Inference & LLM Apps (volta-t2iopt · ECNU)",
        "eyebrow": "SYSTEMS ARCHITECTURE  ·  THREE-LAYER CAPABILITY MAP",
        "title": "Three-Layer Technical Stack · Mapped to Real Systems",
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
    return int(round(len(label) * 7.1 + 20))


def render_layers(lang: str, p: dict[str, str]) -> str:
    parts = []
    for idx, (layer_id, accent_key, title_zh, title_en, origin, items) in enumerate(LAYERS):
        y = ROW_Y0 + idx * (ROW_H + ROW_GAP)
        accent = p[accent_key]
        title = title_zh if lang == "zh" else title_en
        origin_w = int(round(len(origin) * 7.1 + 20))

        # Horizontal chip strip across full inner width
        cx = PAD + 22
        cy = y + 42
        ch = 24
        chip_svg = []
        for label in items:
            cw = chip_width(label)
            chip_svg.append(
                f'<rect x="{cx}" y="{cy}" width="{cw}" height="{ch}" rx="5" '
                f'fill="{p["pill-bg"]}" stroke="{p["border"]}" stroke-width="1"/>'
                f'<text x="{cx + cw / 2:.1f}" y="{cy + 16:.1f}" text-anchor="middle" '
                f'font-family="{MONO}" font-size="11.2" font-weight="600" '
                f'fill="{p["pill-text"]}">{escape(label)}</text>'
            )
            cx += cw + 8

        parts.append(
            f'<g>'
            f'<rect x="{PAD}" y="{y}" width="{ROW_W}" height="{ROW_H}" rx="10" '
            f'fill="{p["surface"]}" stroke="{p["border"]}" stroke-width="1"/>'
            f'<rect x="{PAD}" y="{y + 14}" width="3" height="{ROW_H - 28}" rx="1.5" fill="{accent}"/>'
            f'<text x="{PAD + 22}" y="{y + 27}" font-family="{MONO}" font-size="11.5" '
            f'font-weight="700" letter-spacing="0.06em" fill="{accent}">{escape(layer_id)}</text>'
            f'<text x="{PAD + 50}" y="{y + 27.5}" font-family="{SANS}" font-size="14" '
            f'font-weight="700" fill="{p["on-surface"]}">{escape(title)}</text>'
            f'<rect x="{PAD + ROW_W - 18 - origin_w}" y="{y + 12}" width="{origin_w}" height="21" rx="5" '
            f'fill="{p["surface-elevated"]}" stroke="{p["border"]}" stroke-width="1"/>'
            f'<text x="{PAD + ROW_W - 18 - origin_w / 2:.1f}" y="{y + 26}" text-anchor="middle" '
            f'font-family="{MONO}" font-size="10.5" font-weight="600" fill="{accent}">{escape(origin)}</text>'
            f'{"".join(chip_svg)}'
            f'</g>'
        )
    return "\n  ".join(parts)


def build_svg(lang: str, theme: str, p: dict[str, str]) -> str:
    h = HEADERS[lang]
    dot_op = "0.035" if theme == "dark" else "0.04"

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{escape(h['aria'])}">
  <defs>
    <clipPath id="frame-clip">
      <rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="14"/>
    </clipPath>
    <linearGradient id="bg" x1="0" y1="0" x2="{W}" y2="{H}" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="{p['bg-from']}"/>
      <stop offset="1" stop-color="{p['bg-to']}"/>
    </linearGradient>
    <pattern id="dots" width="26" height="26" patternUnits="userSpaceOnUse">
      <circle cx="1.5" cy="1.5" r="1.1" fill="{p['dot']}" opacity="{dot_op}"/>
    </pattern>
  </defs>

  <g clip-path="url(#frame-clip)">
    <rect width="{W}" height="{H}" fill="url(#bg)"/>
    <rect width="{W}" height="{H}" fill="url(#dots)"/>
  </g>
  <rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="14" fill="none" stroke="{p['border']}" stroke-width="1"/>

  <g>
    <text x="{PAD}" y="35" font-family="{MONO}" font-size="11" font-weight="600" letter-spacing="0.08em" fill="{p['on-surface-muted']}">{escape(h['eyebrow'])}</text>
    <text x="{PAD}" y="67" font-family="{SANS}" font-size="21" font-weight="700" letter-spacing="-0.01em" fill="{p['on-surface']}">{escape(h['title'])}</text>
  </g>

  {render_layers(lang, p)}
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
