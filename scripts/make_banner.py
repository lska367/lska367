#!/usr/bin/env python3
"""Generate dark/light Obsidian Telemetry hero banners from DESIGN.md tokens.

Usage:
    python3 scripts/make_banner.py

Outputs:
    assets/banner-dark.svg
    assets/banner-light.svg
"""

from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DESIGN_MD = ROOT / "DESIGN.md"
OUT = ROOT / "assets"

W, H = 1280, 268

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
    "accent-cobalt",
    "accent-indigo",
    "accent-violet",
    "status-live",
    "pill-bg",
    "pill-text",
    "dot",
)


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


def build_svg(theme: str, p: dict[str, str]) -> str:
    dot_op = "0.05" if theme == "dark" else "0.055"
    glow_op = "0.26" if theme == "dark" else "0.18"
    grid_op = "0.18" if theme == "dark" else "0.35"
    crest_fill_op = "0.78" if theme == "dark" else "0.86"
    reticle_op = "0.85"

    # Subtle architectural cross-grid behind the right monogram
    grid_lines = []
    for gx in (1000, 1060, 1120, 1180, 1240):
        grid_lines.append(
            f'<line x1="{gx}" y1="0" x2="{gx}" y2="{H}" stroke="{p["border"]}" stroke-width="1" opacity="{grid_op}"/>'
        )
    for gy in (54, 134, 214):
        grid_lines.append(
            f'<line x1="940" y1="{gy}" x2="{W}" y2="{gy}" stroke="{p["border"]}" stroke-width="1" opacity="{grid_op}"/>'
        )

    # Corner HUD reticle ticks framing the 124x124 crest at (1080, 72)
    cx, cy, cw, ch, tick = 1080, 72, 124, 124, 14
    pad = 12
    rx1, ry1 = cx - pad, cy - pad
    rx2, ry2 = cx + cw + pad, cy + ch + pad
    reticles = (
        f'<g fill="none" stroke="{p["primary"]}" stroke-width="1.5" stroke-linecap="round" opacity="{reticle_op}">'
        f'<path d="M{rx1},{ry1 + tick} V{ry1} H{rx1 + tick}"/>'
        f'<path d="M{rx2 - tick},{ry1} H{rx2} V{ry1 + tick}"/>'
        f'<path d="M{rx1},{ry2 - tick} V{ry2} H{rx1 + tick}"/>'
        f'<path d="M{rx2 - tick},{ry2} H{rx2} V{ry2 - tick}"/>'
        f'</g>'
    )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Kai Yang — Big Data Development Intern at ByteDance; M.S. in AI at ECNU">
  <defs>
    <clipPath id="frame-clip">
      <rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="14"/>
    </clipPath>
    <linearGradient id="bg" x1="0" y1="0" x2="{W}" y2="{H}" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="{p['bg-from']}"/>
      <stop offset="1" stop-color="{p['bg-to']}"/>
    </linearGradient>
    <linearGradient id="accent" x1="0" y1="0" x2="{W}" y2="0" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="{p['accent-cobalt']}"/>
      <stop offset="0.5" stop-color="{p['accent-indigo']}"/>
      <stop offset="1" stop-color="{p['accent-violet']}"/>
    </linearGradient>
    <linearGradient id="accent-bar" x1="64" y1="0" x2="232" y2="0" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="{p['accent-cobalt']}"/>
      <stop offset="0.55" stop-color="{p['accent-indigo']}"/>
      <stop offset="1" stop-color="{p['accent-violet']}"/>
    </linearGradient>
    <radialGradient id="blobA" cx="0.5" cy="0.5" r="0.5">
      <stop offset="0" stop-color="{p['accent-cobalt']}" stop-opacity="{glow_op}"/>
      <stop offset="1" stop-color="{p['accent-cobalt']}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="blobB" cx="0.5" cy="0.5" r="0.5">
      <stop offset="0" stop-color="{p['accent-violet']}" stop-opacity="{glow_op}"/>
      <stop offset="1" stop-color="{p['accent-violet']}" stop-opacity="0"/>
    </radialGradient>
    <pattern id="dots" width="26" height="26" patternUnits="userSpaceOnUse">
      <circle cx="1.5" cy="1.5" r="1.15" fill="{p['dot']}" opacity="{dot_op}"/>
    </pattern>
  </defs>

  <g clip-path="url(#frame-clip)">
    <rect width="{W}" height="{H}" fill="url(#bg)"/>
    <circle cx="1142" cy="18" r="320" fill="url(#blobA)"/>
    <circle cx="1010" cy="252" r="260" fill="url(#blobB)"/>
    {"".join(grid_lines)}
    <rect width="{W}" height="{H}" fill="url(#dots)"/>
    <rect x="0" y="0" width="{W}" height="3" fill="url(#accent)"/>
  </g>
  <rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="14" fill="none" stroke="{p['border']}" stroke-width="1"/>

  <!-- Live Telemetry Status Pill -->
  <g>
    <rect x="64" y="28" width="236" height="24" rx="12" fill="{p['pill-bg']}" stroke="{p['border-strong']}" stroke-width="1"/>
    <circle cx="80" cy="40" r="6" fill="{p['status-live']}" opacity="0.22"/>
    <circle cx="80" cy="40" r="3" fill="{p['status-live']}"/>
    <text x="94" y="44" font-family="{MONO}" font-size="10.5" font-weight="600" letter-spacing="0.08em" fill="{p['pill-text']}">ONLINE  ·  AI INFRA &amp; BIG DATA</text>
  </g>

  <!-- Primary Typography -->
  <g font-family="{SANS}">
    <text x="64" y="106" font-size="52" font-weight="700" letter-spacing="-1.2" fill="{p['on-surface']}">Kai Yang</text>
    <text x="64" y="136" font-size="18" fill="{p['on-surface-muted']}">杨锴 · lska367 · M.S. in AI, ECNU</text>

    <rect x="64" y="156" width="168" height="3" rx="1.5" fill="url(#accent-bar)"/>

    <text x="64" y="196" font-size="20" fill="{p['on-surface-secondary']}">Big Data Development Intern @ <tspan font-weight="700" fill="{p['on-surface']}">ByteDance</tspan> · International Ads &amp; Transactions</text>
    <text x="64" y="226" font-size="16.5" fill="{p['on-surface-muted']}">TikTok Ads conversion attribution · LLM inference optimization · cloud-native systems</text>
  </g>

  <!-- Right Monogram Crest + Corner Reticles -->
  {reticles}
  <g transform="translate({cx},{cy})">
    <rect width="{cw}" height="{ch}" rx="24" fill="none" stroke="url(#accent-bar)" stroke-width="2"/>
    <rect x="8" y="8" width="{cw - 16}" height="{ch - 16}" rx="18" fill="{p['surface']}" opacity="{crest_fill_op}" stroke="{p['border']}" stroke-width="1"/>
    <text x="{cw / 2:.0f}" y="76" text-anchor="middle" font-size="44" font-weight="700" letter-spacing="-1" font-family="{MONO}" fill="{p['on-surface']}">KY</text>
    <text x="{cw / 2:.0f}" y="99" text-anchor="middle" font-size="10" font-weight="600" letter-spacing="0.16em" font-family="{MONO}" fill="{p['primary']}">LSKA367</text>
  </g>
</svg>
"""


def main() -> None:
    themes = parse_design_colors(DESIGN_MD)
    OUT.mkdir(parents=True, exist_ok=True)
    for theme in ("dark", "light"):
        svg = build_svg(theme, themes[theme])
        path = OUT / f"banner-{theme}.svg"
        path.write_text(svg, encoding="utf-8")
        print(f"wrote {path.relative_to(ROOT)} ({len(svg)} bytes)")


if __name__ == "__main__":
    main()
