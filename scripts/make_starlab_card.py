#!/usr/bin/env python3
"""Generate dark/light StarLab blueprint showcase SVGs from DESIGN.md tokens.

Usage:
    python3 scripts/make_starlab_card.py

Outputs:
    assets/starlab-card-zh-dark.svg
    assets/starlab-card-zh-light.svg
    assets/starlab-card-en-dark.svg
    assets/starlab-card-en-light.svg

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

W, H = 1280, 560
PAD = 40
GAP = 16
KPI_W, KPI_H, KPI_Y = 288, 88, 118
PILLAR_W, PILLAR_H, PILLAR_Y0 = 592, 128, 224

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

PILLS = ("Go", "K3s", "AWS CDK", "Lean 4")

CONTENT = {
    "zh": {
        "aria": "StarLab 灵鹿 AI 聚合平台 — 双轨云原生架构、高并发媒体链路、弹性 CI/CD 与 Lean 4 形式化验证总览",
        "title": "StarLab · 灵鹿 AI 聚合平台",
        "subtitle": "国内外双轨云原生 AI 模型聚合与创意工作台  ·  2026.09 – 2026.12",
        "kpis": [
            ("SCALE · 工程规模", "1,000+", "10+ 仓库工程提交", "primary"),
            ("GATEWAY · 模型聚合", "36+", "上游供应商 · 多协议兼容", "primary"),
            ("FINOPS · 成本优化", "-44.3%", "海外 0-NAT 架构降本", "status-live"),
            ("PROOF · 形式化验证", "58 / 0", "Lean 4 定理 · 零 sorry", "secondary"),
        ],
        "pillars": [
            (
                "01",
                "cloud",
                "双轨云原生底座与 IaC",
                [
                    "国内：多节点 K3s 高可用集群 + COS/CDN 无状态大媒体存储",
                    "海外：AWS Go CDK 多环境隔离栈，0-NAT 降本 44.3%",
                ],
            ),
            (
                "02",
                "gateway",
                "Go 核心网关与高并发媒体链路",
                [
                    "统一 OpenAI/Claude/Gemini 路由、分层鉴权、计费与内容安全",
                    "无状态 file-edge + 跨区中转直传，压测调优面向 1000 RPS",
                ],
            ),
            (
                "03",
                "cicd",
                "弹性 CI/CD 与多 Agent 研发体系",
                [
                    "自建 Forgejo 精准门禁与弹性沙箱、双轨隔离零停机发版晋级",
                    "跨仓 Coding Agent Swarm 审校合并流 + 移动托管研发台",
                ],
            ),
            (
                "04",
                "proof",
                "Lean 4 形式化验证与全栈交付",
                [
                    "四大核心域状态机机检证明：18 项安全不变量、定位 19 项缺陷",
                    "React 19 无限画布、客户端直传、账单导出与跨云监控大盘",
                ],
            ),
        ],
        "footer_left": "团队闭源生产项目  ·  内部拓扑与数据已脱敏",
    },
    "en": {
        "aria": "StarLab AI Aggregation Platform — Dual-Track Cloud Infra, High-Concurrency Media Pipeline, Elastic CI/CD, and Lean 4 Formal Verification",
        "title": "StarLab · Linglu AI Aggregation Platform",
        "subtitle": "Dual-Track Cloud-Native AI Model Gateway & Creative Studio  ·  2026.09 – 2026.12",
        "kpis": [
            ("ENGINEERING VOLUME", "1,000+", "Commits across 10+ repos", "primary"),
            ("MODEL COVERAGE", "36+", "Upstream AI providers", "primary"),
            ("AWS COST CUT", "-44.3%", "0-NAT & right-sizing", "status-live"),
            ("FORMAL PROOFS", "58 / 0", "Lean 4 theorems · 0 sorry", "secondary"),
        ],
        "pillars": [
            (
                "01",
                "cloud",
                "Dual-Track Cloud Infra & IaC",
                [
                    "CN: Multi-node HA K3s cluster + stateless COS/CDN media storage",
                    "Global: AWS Go CDK isolated stacks; 0-NAT architecture (-44.3% cost)",
                ],
            ),
            (
                "02",
                "gateway",
                "Go Gateway & High-Concurrency Media",
                [
                    "OpenAI/Claude/Gemini routing, RBAC, billing ledger & LLM safety guard",
                    "Stateless file-edge + relay direct-to-storage, tuned toward 1000 RPS",
                ],
            ),
            (
                "03",
                "cicd",
                "Elastic CI/CD & Agentic DevOps",
                [
                    "Self-hosted Forgejo selective CI, sandbox runners & zero-downtime releases",
                    "Multi-agent Swarm PR review/merge skills + mobile-hosted dev studio",
                ],
            ),
            (
                "04",
                "proof",
                "Lean 4 Formal Proofs & Full-Stack",
                [
                    "Machine-checked models across 4 core domains (18 invariants, 19 bugs)",
                    "React 19 infinite canvas, direct uploads, exports & unified ops UI",
                ],
            ),
        ],
        "footer_left": "CLOSED-SOURCE PRODUCTION  ·  SANITIZED ARCHITECTURE OVERVIEW",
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
            if line in ("dark:", "light:"):
                current_group = line[:-1]
            else:
                current_group = None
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
    if kind == "cloud":
        return (
            f'<g transform="translate(6,6)" fill="none" stroke="{stroke}" '
            f'stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">'
            f'<path d="M4.5 11.5h7.2a2.6 2.6 0 0 0 .3-5.18A3.8 3.8 0 0 0 4.8 5.2a2.9 2.9 0 0 0-.3 6.3Z"/>'
            f'<line x1="6" y1="14" x2="10.5" y2="14"/>'
            f'</g>'
        )
    if kind == "gateway":
        return (
            f'<g transform="translate(6,6)" fill="none" stroke="{stroke}" '
            f'stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">'
            f'<polyline points="1 8.5 4 8.5 6 3 9.5 13 11.5 8.5 15 8.5"/>'
            f'</g>'
        )
    if kind == "cicd":
        return (
            f'<g transform="translate(6,6)" fill="none" stroke="{stroke}" '
            f'stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">'
            f'<circle cx="4" cy="4" r="1.8"/>'
            f'<circle cx="4" cy="12" r="1.8"/>'
            f'<circle cx="12.5" cy="8" r="1.8"/>'
            f'<line x1="4" y1="5.8" x2="4" y2="10.2"/>'
            f'<path d="M5.8 4c3 0 2.5 4 4.9 4"/>'
            f'<path d="M5.8 12c3 0 2.5-4 4.9-4"/>'
            f'</g>'
        )
    return (
        f'<g transform="translate(6,6)" fill="none" stroke="{stroke}" '
        f'stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">'
        f'<path d="M8 1.5 13.5 3.8v4.1c0 3.2-2.2 5.4-5.5 6.6-3.3-1.2-5.5-3.4-5.5-6.6V3.8L8 1.5Z"/>'
        f'<polyline points="5.5 8.2 7.2 9.9 10.7 6.4"/>'
        f'</g>'
    )


def render_pills(p: dict[str, str]) -> str:
    widths = [48, 52, 82, 74]
    gap = 8
    total_w = sum(widths) + gap * (len(widths) - 1)
    x = W - PAD - total_w
    y = 40
    h = 28
    parts: list[str] = []
    for label, pw in zip(PILLS, widths):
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


def render_kpis(kpis: list[tuple[str, str, str, str]], p: dict[str, str]) -> str:
    parts: list[str] = []
    for idx, (eyebrow, metric, caption, accent_key) in enumerate(kpis):
        x = PAD + idx * (KPI_W + GAP)
        accent = p[accent_key]
        parts.append(
            f'<g>'
            f'<rect x="{x}" y="{KPI_Y}" width="{KPI_W}" height="{KPI_H}" rx="10" '
            f'fill="{p["surface"]}" stroke="{p["border"]}" stroke-width="1"/>'
            f'<rect x="{x + 18}" y="{KPI_Y}" width="28" height="2" rx="1" fill="{accent}"/>'
            f'<text x="{x + 18}" y="{KPI_Y + 25}" font-family="{MONO}" '
            f'font-size="11" font-weight="600" letter-spacing="0.06em" '
            f'fill="{p["on-surface-muted"]}">{escape(eyebrow)}</text>'
            f'<text x="{x + 18}" y="{KPI_Y + 56}" font-family="{MONO}" '
            f'font-size="27" font-weight="700" letter-spacing="-0.02em" '
            f'fill="{accent if accent_key != "primary" else p["on-surface"]}">{escape(metric)}</text>'
            f'<text x="{x + 18}" y="{KPI_Y + 75}" font-family="{SANS}" '
            f'font-size="12" fill="{p["on-surface-muted"]}">{escape(caption)}</text>'
            f'</g>'
        )
    return "\n  ".join(parts)


def render_pillars(
    pillars: list[tuple[str, str, str, list[str]]],
    p: dict[str, str],
) -> str:
    parts: list[str] = []
    for idx, (num, icon_kind, title, bullets) in enumerate(pillars):
        col = idx % 2
        row = idx // 2
        x = PAD + col * (PILLAR_W + GAP)
        y = PILLAR_Y0 + row * (PILLAR_H + GAP)
        b1, b2 = bullets
        parts.append(
            f'<g>'
            f'<rect x="{x}" y="{y}" width="{PILLAR_W}" height="{PILLAR_H}" rx="10" '
            f'fill="{p["surface"]}" stroke="{p["border"]}" stroke-width="1"/>'
            f'<g transform="translate({x + 20},{y + 18})">'
            f'<rect width="28" height="28" rx="7" fill="{p["surface-elevated"]}" '
            f'stroke="{p["border"]}" stroke-width="1"/>'
            f'{icon_svg(icon_kind, p["primary"])}'
            f'</g>'
            f'<text x="{x + 60}" y="{y + 37.5}" font-family="{MONO}" '
            f'font-size="12" font-weight="700" letter-spacing="0.04em" '
            f'fill="{p["primary"]}">{escape(num)}</text>'
            f'<text x="{x + 86}" y="{y + 38}" font-family="{SANS}" '
            f'font-size="16" font-weight="700" '
            f'fill="{p["on-surface"]}">{escape(title)}</text>'
            f'<line x1="{x + 20}" y1="{y + 56}" x2="{x + PILLAR_W - 20}" y2="{y + 56}" '
            f'stroke="{p["border"]}" stroke-width="1" opacity="0.65"/>'
            f'<circle cx="{x + 26}" cy="{y + 77}" r="2.6" fill="{p["primary"]}"/>'
            f'<text x="{x + 38}" y="{y + 82}" font-family="{SANS}" '
            f'font-size="13.5" fill="{p["on-surface-secondary"]}">{escape(b1)}</text>'
            f'<circle cx="{x + 26}" cy="{y + 104}" r="2.6" fill="{p["primary"]}"/>'
            f'<text x="{x + 38}" y="{y + 109}" font-family="{SANS}" '
            f'font-size="13.5" fill="{p["on-surface-secondary"]}">{escape(b2)}</text>'
            f'</g>'
        )
    return "\n  ".join(parts)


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
    <circle cx="1140" cy="40" r="320" fill="url(#glow-a)"/>
    <circle cx="220" cy="540" r="280" fill="url(#glow-b)"/>
    <rect width="{W}" height="{H}" fill="url(#dots)"/>
    <rect x="0" y="0" width="{W}" height="3" fill="url(#top-rail)"/>
  </g>
  <rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="14" fill="none" stroke="{p['border']}" stroke-width="1"/>

  <!-- Header -->
  <g>
    <circle cx="48" cy="52" r="9" fill="{p['status-live']}" opacity="0.20"/>
    <circle cx="48" cy="52" r="4" fill="{p['status-live']}"/>
    <text x="66" y="60" font-family="{SANS}" font-size="25" font-weight="700" letter-spacing="-0.01em" fill="{p['on-surface']}">{escape(c['title'])}</text>
    <text x="40" y="88" font-family="{SANS}" font-size="14.5" fill="{p['on-surface-muted']}">{escape(c['subtitle'])}</text>
  </g>
  {render_pills(p)}

  <!-- KPI Telemetry Strip -->
  {render_kpis(c['kpis'], p)}

  <!-- 2x2 Engineering Pillars -->
  {render_pillars(c['pillars'], p)}

  <!-- Footer -->
  <g>
    <line x1="{PAD}" y1="514" x2="{W - PAD}" y2="514" stroke="{p['border']}" stroke-width="1"/>
    <text x="{PAD}" y="538" font-family="{MONO}" font-size="11.5" letter-spacing="0.03em" fill="{p['on-surface-muted']}">{escape(c['footer_left'])}</text>
    <text x="{W - PAD}" y="538" text-anchor="end" font-family="{MONO}" font-size="11.5" letter-spacing="0.02em" fill="{p['on-surface-muted']}">CN  <tspan font-weight="600" fill="{p['primary']}">linglulink.com</tspan>   ·   GLOBAL  <tspan font-weight="600" fill="{p['primary']}">linglulink.cn</tspan></text>
  </g>
</svg>
"""


def main() -> None:
    themes = parse_design_colors(DESIGN_MD)
    OUT.mkdir(parents=True, exist_ok=True)
    for lang in ("zh", "en"):
        for theme in ("dark", "light"):
            svg = build_svg(lang, theme, themes[theme])
            path = OUT / f"starlab-card-{lang}-{theme}.svg"
            path.write_text(svg, encoding="utf-8")
            print(f"wrote {path.relative_to(ROOT)} ({len(svg)} bytes)")


if __name__ == "__main__":
    main()
