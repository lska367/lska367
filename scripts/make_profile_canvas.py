#!/usr/bin/env python3
"""Generate unified, calm 920px 1:1 profile canvas SVGs from DESIGN.md tokens.

Combines Identity, StarLab, volta-t2iopt, Background, and Core Stack into ONE
continuous glare-free sheet separated only by 1px horizontal/vertical hairlines.

Usage:
    python3 scripts/make_profile_canvas.py
"""

from __future__ import annotations

import re
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent.parent
DESIGN_MD = ROOT / "DESIGN.md"
OUT = ROOT / "assets"

W, H = 920, 964
PAD = 44
INNER_W = W - 2 * PAD  # 832

SANS = (
    "'Segoe UI', -apple-system, 'PingFang SC', 'Hiragino Sans GB', "
    "'Microsoft YaHei', 'Noto Sans CJK SC', 'Droid Sans Fallback', "
    "Ubuntu, Helvetica, Arial, sans-serif"
)
MONO = (
    "'JetBrains Mono', 'SFMono-Regular', Consolas, 'Liberation Mono', "
    "Menlo, monospace"
)

REQUIRED_TOKENS = (
    "canvas",
    "canvas-to",
    "surface-subtle",
    "border",
    "on-surface",
    "on-surface-secondary",
    "on-surface-muted",
    "accent",
    "accent-subtle",
    "glow",
    "glow-secondary",
)

CONTENT = {
    "zh": {
        "aria": "杨锴（Kai Yang · lska367）个人主页：做一个有思考的奶龙 · StarLab · volta-t2iopt · 经历与技术栈",
        "name_sub": "杨锴 · lska367",
        "tagline_lead": "做一个有思考的奶龙",
        "tagline_sub": "Make AI usable everywhere",
        "role_1_bold": "字节跳动",
        "role_1_rest": " · 大数据开发实习生",
        "role_2_bold": "华东师范大学",
        "role_2_rest": " · 人工智能硕士在读",
        "projects": [
            {
                "idx": "01",
                "title": "StarLab · 灵鹿多模态 MaaS 平台",
                "meta": "双轨云原生 MaaS · 2026.09–2026.12",
                "kpis": [
                    ("254万+", "单日请求量 · 生产实测", True),
                    ("569 QPS", "入口实测峰值 · 400M 双活", True),
                    ("230+ GB", "单日多模态分发 · COS+CDN", False),
                    ("0 5xx", "滚动零中断 · 693/693 OK", False),
                ],
                "bullets": [
                    ("双轨 MaaS 云底座", "国内跨 AZ 双活 LB + 3 对等 K3s/隔离节点；海外 AWS CDK 编排全托管多可用区隔离栈"),
                    ("多模态服务网关", "Go 无状态统一 MaaS 接入（文本 SSE/图像/视频），含多租户隔离、流控熔断与计费账本"),
                    ("异步调度与存储链路", "Redis HA 租约缓存 + 跨 AZ MySQL 无锁队列；私有 COS/S3 签名 CDN 与隔离 Agent 沙箱"),
                ],
            },
            {
                "idx": "02",
                "title": "volta-t2iopt · 文生图推理优化引擎",
                "meta": "开源 · Volta / Turing GPU",
                "kpis": [
                    ("6.83×", "V100 1024² 端到端加速", True),
                    ("95%", "cuBLAS GEMM 上限", False),
                    ("0.991", "SSIM 保真 · 逐位等价", True),
                    ("-10 GiB", "显存直降 · 4-bit TE", False),
                ],
                "bullets": [
                    ("安全精度迁移", "在线自适应 2 的幂预缩放（HybridLinear），释放 V100 FP16 张量核且零溢出"),
                    ("4 档可回滚 Pass", "硬件探针自动决策，串联 CUTLASS FMHA、VAE FP16 与逐位等价 Triton 融合"),
                    ("防 OOM 推理服务", "双模型实测（6B 6.28× / 7B 6.83×），内置 LRU 缓存、OpenAI API 与 151 单测"),
                ],
            },
        ],
        "bg_title": "经历与学历",
        "bg_items": [
            ("字节跳动", "大数据开发实习生", "2026.11–至今", True),
            ("益普索（中国）", "AI 算法实习生", "2025.12–2026.02", False),
            ("华东师范大学", "人工智能硕士（保研）", "2026.09–至今", True),
            ("东北林业大学", "数据科学与大数据技术", "2022–2026", False),
        ],
        "stack_title": "核心技术栈",
        "stack_groups": [
            ("云原生与验证", "StarLab", "Go · K3s · AWS CDK · Docker · Nginx · Lean 4"),
            ("数据与分布式", "ByteDance", "Spark · Flink · Hive · SQL · Ray · MySQL · Redis"),
            ("推理与大模型", "volta-t2iopt", "PyTorch · Triton · vLLM · KV Cache · Mooncake"),
        ],
    },
    "en": {
        "aria": "Kai Yang (lska367) Profile: Be a thinking Nailong · StarLab · volta-t2iopt · Background & Stack",
        "name_sub": "杨锴 · lska367",
        "tagline_lead": "Be a thinking Nailong",
        "tagline_sub": "Make AI usable everywhere",
        "role_1_bold": "ByteDance",
        "role_1_rest": " · Big Data Dev Intern",
        "role_2_bold": "ECNU",
        "role_2_rest": " · M.S. in AI Candidate",
        "projects": [
            {
                "idx": "01",
                "title": "StarLab · Multimodal MaaS Platform",
                "meta": "Dual-Track Cloud MaaS · 2026.09–2026.12",
                "kpis": [
                    ("2.54M+", "Daily Requests · Live", True),
                    ("569 QPS", "Live Peak · 400M Dual-LB", True),
                    ("230+ GB", "Daily Media · COS+CDN", False),
                    ("0 5xx", "Rolling Deploy · 693/693", False),
                ],
                "bullets": [
                    ("Dual-Track MaaS Cloud", "CN dual-AZ LB + 3-node peer K3s & isolated workers; Global AWS CDK multi-AZ stacks"),
                    ("Multimodal MaaS API", "Stateless Go serving gateway (SSE text, image, video) with multi-tenant RBAC & billing"),
                    ("Async Jobs & Storage", "Redis HA leases + MySQL lock-free queues; COS/S3 signed CDN & Agent sandboxes"),
                ],
            },
            {
                "idx": "02",
                "title": "volta-t2iopt · Pre-Ampere T2I Engine",
                "meta": "Open Source · Volta / Turing GPU",
                "kpis": [
                    ("6.83×", "V100 1024² Speedup", True),
                    ("95%", "cuBLAS GEMM Ceiling", False),
                    ("0.991", "SSIM · Bit-Exact S5", True),
                    ("-10 GiB", "VRAM Cut · 4-bit TE", False),
                ],
                "bullets": [
                    ("Adaptive Porting", "Online power-of-2 prescaling unlocks V100 FP16 Tensor Cores with zero NaN"),
                    ("4 Reversible Passes", "Hardware probe + HybridLinear, CUTLASS FMHA, VAE FP16 & bit-exact Triton"),
                    ("OOM-Safe Serving", "Verified 6B (6.28×) & 7B (6.83×); 4-bit TE, LRU cache, OpenAI API & 151 tests"),
                ],
            },
        ],
        "bg_title": "Background",
        "bg_items": [
            ("ByteDance", "Big Data Dev Intern", "2026.11–Now", True),
            ("Ipsos China", "AI Algorithm Intern", "2025.12–2026.02", False),
            ("ECNU", "M.S. in AI (Recommended)", "2026.09–Now", True),
            ("NEFU", "B.S. in Data Science", "2022–2026", False),
        ],
        "stack_title": "Core Stack",
        "stack_groups": [
            ("Cloud & Proofs", "StarLab", "Go · K3s · AWS CDK · Docker · Nginx · Lean 4"),
            ("Data & Distributed", "ByteDance", "Spark · Flink · Hive · SQL · Ray · MySQL · Redis"),
            ("Inference & LLMs", "volta-t2iopt", "PyTorch · Triton · vLLM · KV Cache · Mooncake"),
        ],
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
        missing = [k for k in REQUIRED_TOKENS if k not in themes[theme]]
        if missing:
            raise ValueError(f"Missing DESIGN.md colors.{theme} tokens: {missing}")
    return themes


def render_kpi_strip(y0: int, p: dict[str, str], theme: str) -> str:
    strip_op = "0.72" if theme == "dark" else "0.90"
    col_w = INNER_W // 4  # 208
    parts = [
        f'<rect x="{PAD}" y="{y0 + 68}" width="{INNER_W}" height="76" rx="10" fill="{p["surface-subtle"]}" fill-opacity="{strip_op}" stroke="{p["border"]}" stroke-opacity="0.55" stroke-width="1"/>'
    ]
    for i in (1, 2, 3):
        dx = PAD + i * col_w
        parts.append(
            f'<line x1="{dx}" y1="{y0 + 82}" x2="{dx}" y2="{y0 + 130}" stroke="{p["border"]}" stroke-opacity="0.65" stroke-width="1"/>'
        )
    return "".join(parts)


def render_project(proj: dict, y0: int, p: dict[str, str], theme: str) -> str:
    col_w = INNER_W // 4  # 208
    parts = [
        # Title row
        f'<text x="{PAD}" y="{y0 + 42}" font-family="{MONO}" font-size="15" font-weight="700" fill="{p["accent"]}">{escape(proj["idx"])}</text>',
        f'<text x="{PAD + 32}" y="{y0 + 42}" font-family="{SANS}" font-size="22" font-weight="700" letter-spacing="-0.01em" fill="{p["on-surface"]}">{escape(proj["title"])}</text>',
        f'<text x="{W - PAD}" y="{y0 + 41}" text-anchor="end" font-family="{MONO}" font-size="13" fill="{p["on-surface-muted"]}">{escape(proj["meta"])}</text>',
        render_kpi_strip(y0, p, theme),
    ]
    # 4 bold KPIs inside soft recessed tonal strip
    for i, (val, label, is_accent) in enumerate(proj["kpis"]):
        kx = PAD + 18 + i * col_w
        parts.append(
            f'<text x="{kx}" y="{y0 + 106}" font-family="{MONO}" font-size="30" font-weight="700" letter-spacing="-0.02em" fill="{p["accent"] if is_accent else p["on-surface"]}">{escape(val)}</text>'
            f'<text x="{kx}" y="{y0 + 130}" font-family="{SANS}" font-size="13.5" fill="{p["on-surface-muted"]}">{escape(label)}</text>'
        )
    # 3 crisp 15px highlight bullets
    for i, (lead, body) in enumerate(proj["bullets"]):
        by = y0 + 174 + i * 34
        parts.append(
            f'<circle cx="{PAD + 5}" cy="{by - 5}" r="3.2" fill="{p["accent"]}"/>'
            f'<text x="{PAD + 20}" y="{by}" font-family="{SANS}" font-size="15">'
            f'<tspan font-weight="700" fill="{p["on-surface"]}">{escape(lead)}：</tspan>'
            f'<tspan fill="{p["on-surface-secondary"]}">{escape(body)}</tspan>'
            f'</text>'
        )
    return "".join(parts)


def render_project_en(proj: dict, y0: int, p: dict[str, str], theme: str) -> str:
    col_w = INNER_W // 4
    parts = [
        f'<text x="{PAD}" y="{y0 + 42}" font-family="{MONO}" font-size="15" font-weight="700" fill="{p["accent"]}">{escape(proj["idx"])}</text>',
        f'<text x="{PAD + 32}" y="{y0 + 42}" font-family="{SANS}" font-size="22" font-weight="700" letter-spacing="-0.01em" fill="{p["on-surface"]}">{escape(proj["title"])}</text>',
        f'<text x="{W - PAD}" y="{y0 + 41}" text-anchor="end" font-family="{MONO}" font-size="13" fill="{p["on-surface-muted"]}">{escape(proj["meta"])}</text>',
        render_kpi_strip(y0, p, theme),
    ]
    for i, (val, label, is_accent) in enumerate(proj["kpis"]):
        kx = PAD + 18 + i * col_w
        parts.append(
            f'<text x="{kx}" y="{y0 + 106}" font-family="{MONO}" font-size="30" font-weight="700" letter-spacing="-0.02em" fill="{p["accent"] if is_accent else p["on-surface"]}">{escape(val)}</text>'
            f'<text x="{kx}" y="{y0 + 130}" font-family="{SANS}" font-size="13.5" fill="{p["on-surface-muted"]}">{escape(label)}</text>'
        )
    for i, (lead, body) in enumerate(proj["bullets"]):
        by = y0 + 174 + i * 34
        parts.append(
            f'<circle cx="{PAD + 5}" cy="{by - 5}" r="3.2" fill="{p["accent"]}"/>'
            f'<text x="{PAD + 20}" y="{by}" font-family="{SANS}" font-size="14.5">'
            f'<tspan font-weight="700" fill="{p["on-surface"]}">{escape(lead)}: </tspan>'
            f'<tspan fill="{p["on-surface-secondary"]}">{escape(body)}</tspan>'
            f'</text>'
        )
    return "".join(parts)


def render_bottom_band(c: dict, p: dict[str, str]) -> str:
    y0 = 688
    parts = [
        # Left column: Background (x = 44..444)
        f'<text x="{PAD}" y="{y0 + 40}" font-family="{SANS}" font-size="16" font-weight="700" fill="{p["on-surface"]}">{escape(c["bg_title"])}</text>',
    ]
    for i, (org, role, period, active) in enumerate(c["bg_items"]):
        iy = y0 + 82 + i * 40
        dot_fill = p["accent"] if active else p["on-surface-muted"]
        date_fill = p["accent"] if active else p["on-surface-muted"]
        parts.append(
            f'<circle cx="{PAD + 5}" cy="{iy - 5}" r="3.2" fill="{dot_fill}"/>'
            f'<text x="{PAD + 18}" y="{iy}" font-family="{SANS}" font-size="14">'
            f'<tspan font-weight="700" fill="{p["on-surface"]}">{escape(org)}</tspan>'
            f'<tspan fill="{p["on-surface-secondary"]}"> · {escape(role)}</tspan>'
            f'</text>'
            f'<text x="444" y="{iy - 0.5}" text-anchor="end" font-family="{MONO}" font-size="13" fill="{date_fill}">{escape(period)}</text>'
        )

    # Vertical hairline divider
    parts.append(
        f'<line x1="468" y1="{y0 + 26}" x2="468" y2="{y0 + 228}" stroke="{p["border"]}" stroke-width="1"/>'
    )

    # Right column: Core Stack (x = 492..876)
    rx = 492
    parts.append(
        f'<text x="{rx}" y="{y0 + 40}" font-family="{SANS}" font-size="16" font-weight="700" fill="{p["on-surface"]}">{escape(c["stack_title"])}</text>'
    )
    for i, (group, origin, items) in enumerate(c["stack_groups"]):
        gy = y0 + 82 + i * 56
        parts.append(
            f'<text x="{rx}" y="{gy}" font-family="{SANS}" font-size="14.5">'
            f'<tspan font-weight="700" fill="{p["on-surface"]}">{escape(group)}</tspan>'
            f'</text>'
            f'<text x="{W - PAD}" y="{gy - 0.5}" text-anchor="end" font-family="{MONO}" font-size="13" fill="{p["accent"]}">{escape(origin)}</text>'
            f'<text x="{rx}" y="{gy + 23}" font-family="{MONO}" font-size="13" fill="{p["on-surface-secondary"]}">{escape(items)}</text>'
        )
    return "".join(parts)


def build_svg(lang: str, theme: str, p: dict[str, str]) -> str:
    c = CONTENT[lang]
    proj_fn = render_project if lang == "zh" else render_project_en
    grid_op = "0.22" if theme == "dark" else "0.32"
    arc_op = "0.08" if theme == "dark" else "0.07"
    glow1_op = "0.11" if theme == "dark" else "0.08"
    glow2_op = "0.08" if theme == "dark" else "0.06"
    clip_id = f"frame-clip-{lang}-{theme}"

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{escape(c['aria'])}">
  <defs>
    <clipPath id="{clip_id}">
      <rect x="0" y="0" width="{W}" height="{H}" rx="16"/>
    </clipPath>
    <linearGradient id="bg-grad-{lang}-{theme}" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="{p['canvas']}"/>
      <stop offset="100%" stop-color="{p['canvas-to']}"/>
    </linearGradient>
    <linearGradient id="rim-grad-{lang}-{theme}" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{p['accent']}" stop-opacity="0"/>
      <stop offset="50%" stop-color="{p['accent']}" stop-opacity="0.45"/>
      <stop offset="100%" stop-color="{p['accent']}" stop-opacity="0"/>
    </linearGradient>
    <pattern id="draft-grid-{lang}-{theme}" width="48" height="48" patternUnits="userSpaceOnUse">
      <path d="M 48 0 L 0 0 0 48" fill="none" stroke="{p['border']}" stroke-width="0.7" opacity="{grid_op}"/>
    </pattern>
    <radialGradient id="glow-tr-{lang}-{theme}" cx="820" cy="40" r="360" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="{p['glow']}" stop-opacity="{glow1_op}"/>
      <stop offset="100%" stop-color="{p['glow']}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="glow-bl-{lang}-{theme}" cx="120" cy="920" r="320" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="{p['glow-secondary']}" stop-opacity="{glow2_op}"/>
      <stop offset="100%" stop-color="{p['glow-secondary']}" stop-opacity="0"/>
    </radialGradient>
  </defs>

  <!-- Architectural Glass Backdrop -->
  <g clip-path="url(#{clip_id})">
    <rect x="0" y="0" width="{W}" height="{H}" fill="url(#bg-grad-{lang}-{theme})"/>
    <rect x="0" y="0" width="{W}" height="{H}" fill="url(#draft-grid-{lang}-{theme})"/>
    <circle cx="820" cy="40" r="360" fill="url(#glow-tr-{lang}-{theme})"/>
    <circle cx="120" cy="920" r="320" fill="url(#glow-bl-{lang}-{theme})"/>
    <g fill="none" stroke="{p['accent']}" stroke-opacity="{arc_op}" stroke-width="1">
      <circle cx="890" cy="24" r="110"/>
      <circle cx="890" cy="24" r="142" stroke-dasharray="4 6"/>
      <circle cx="890" cy="24" r="175"/>
      <circle cx="890" cy="24" r="240"/>
    </g>
    <line x1="16" y1="1.2" x2="{W - 16}" y2="1.2" stroke="url(#rim-grad-{lang}-{theme})" stroke-width="1.5"/>
  </g>
  <rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="16" fill="none" stroke="{p['border']}" stroke-width="1"/>

  <!-- Band 1: Identity -->
  <g>
    <text x="{PAD}" y="68" font-family="{SANS}">
      <tspan font-size="36" font-weight="700" letter-spacing="-0.02em" fill="{p['on-surface']}">Kai Yang</tspan>
      <tspan dx="12" font-size="16" fill="{p['on-surface-muted']}">{escape(c['name_sub'])}</tspan>
    </text>
    <text x="{PAD}" y="106" font-family="{SANS}">
      <tspan font-size="18" font-weight="700" fill="{p['on-surface']}">{escape(c['tagline_lead'])}</tspan>
      <tspan font-size="16" fill="{p['border']}">  ·  </tspan>
      <tspan font-size="16" font-weight="600" fill="{p['accent']}">{escape(c['tagline_sub'])}</tspan>
    </text>
    <text x="{W - PAD}" y="64" text-anchor="end" font-family="{SANS}" font-size="14.5">
      <tspan font-weight="700" fill="{p['on-surface']}">{escape(c['role_1_bold'])}</tspan>
      <tspan fill="{p['on-surface-secondary']}">{escape(c['role_1_rest'])}</tspan>
    </text>
    <text x="{W - PAD}" y="94" text-anchor="end" font-family="{SANS}" font-size="14.5">
      <tspan font-weight="700" fill="{p['on-surface']}">{escape(c['role_2_bold'])}</tspan>
      <tspan fill="{p['on-surface-secondary']}">{escape(c['role_2_rest'])}</tspan>
    </text>
  </g>
  <line x1="{PAD}" y1="136" x2="{W - PAD}" y2="136" stroke="{p['border']}" stroke-width="1"/>

  <!-- Band 2: StarLab -->
  {proj_fn(c['projects'][0], 136, p, theme)}
  <line x1="{PAD}" y1="412" x2="{W - PAD}" y2="412" stroke="{p['border']}" stroke-width="1"/>

  <!-- Band 3: volta-t2iopt -->
  {proj_fn(c['projects'][1], 412, p, theme)}
  <line x1="{PAD}" y1="688" x2="{W - PAD}" y2="688" stroke="{p['border']}" stroke-width="1"/>

  <!-- Band 4: Background & Core Stack -->
  {render_bottom_band(c, p)}
</svg>
"""


def main() -> None:
    themes = parse_design_colors(DESIGN_MD)
    OUT.mkdir(parents=True, exist_ok=True)
    for lang in ("zh", "en"):
        for theme in ("dark", "light"):
            svg = build_svg(lang, theme, themes[theme])
            path = OUT / f"profile-canvas-{lang}-{theme}.svg"
            path.write_text(svg, encoding="utf-8")
            print(f"wrote {path.relative_to(ROOT)} ({len(svg)} bytes)")


if __name__ == "__main__":
    main()
