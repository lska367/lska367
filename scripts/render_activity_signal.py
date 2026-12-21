#!/usr/bin/env python3
"""Render the calm, native 920px "Activity Signal" SVG panel from DESIGN.md.

Usage:
    render_activity_signal.py --username lska367 --lang en --theme dark --out assets/activity-signal.svg

Refreshed daily by .github/workflows/activity-signal.yml. Exits non-zero when live
data is unavailable so the previously committed SVG stays intact.
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import math
import os
import re
import sys
import time
import urllib.error
import urllib.request
from collections import OrderedDict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DESIGN_MD = ROOT / "DESIGN.md"

API = "https://api.github.com"
CONTRIB_API = "https://github-contributions-api.jogruber.de/v4/{user}?y=1"

LANG_COLORS = {
    "Python": "#3572A5", "TypeScript": "#3178c6", "JavaScript": "#f1e05a",
    "HTML": "#e34c26", "CSS": "#663399", "Vue": "#41B883", "C": "#555555",
    "C++": "#f34b7d", "Go": "#00ADD8", "Rust": "#dea584", "Java": "#b07219",
    "Shell": "#89e051", "TeX": "#008060", "Dockerfile": "#384d54",
    "Makefile": "#427819", "Jupyter Notebook": "#DA5B0B", "Lua": "#000080",
    "CUDA": "#3A4E6A", "PowerShell": "#012456", "Ruby": "#701516",
    "PHP": "#4F5D95", "Swift": "#F05138", "Kotlin": "#A97BFF", "R": "#358a7b",
    "MATLAB": "#e16737", "Perl": "#0298c3", "Scala": "#c22d40", "Svelte": "#ff3e00",
}
FALLBACK_COLORS = ["#8b949e", "#60a5fa", "#94a3b8", "#64748b", "#cbd5e1"]

DEFAULT_THEMES = {
    "dark": {
        "canvas": "#11151C", "canvas-to": "#141B27", "surface-subtle": "#161C26",
        "border": "#232B38", "on-surface": "#F1F5F9", "on-surface-secondary": "#CBD5E1",
        "on-surface-muted": "#8B98AC", "accent": "#60A5FA", "accent-subtle": "#1A273D",
        "glow": "#3B82F6", "glow-secondary": "#6366F1",
    },
    "light": {
        "canvas": "#FFFFFF", "canvas-to": "#F4F7FC", "surface-subtle": "#F8FAFC",
        "border": "#E2E8F0", "on-surface": "#0F172A", "on-surface-secondary": "#334155",
        "on-surface-muted": "#64748B", "accent": "#2563EB", "accent-subtle": "#EFF6FF",
        "glow": "#3B82F6", "glow-secondary": "#6366F1",
    },
}

UI_FONT = (
    "'Segoe UI', -apple-system, 'PingFang SC', 'Hiragino Sans GB', "
    "'Microsoft YaHei', 'Noto Sans CJK SC', 'Droid Sans Fallback', "
    "Ubuntu, Helvetica, Arial, sans-serif"
)
MONO_FONT = "'JetBrains Mono', 'SFMono-Regular', Consolas, 'Liberation Mono', Menlo, monospace"

MONTHS_EN = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
MONTHS_ZH = ["1月", "2月", "3月", "4月", "5月", "6月", "7月", "8月", "9月", "10月", "11月", "12月"]

I18N = {
    "en": {
        "title": "GitHub Activity",
        "sub": "{n} contributions in the last 52 weeks",
        "stats_title": "Stats",
        "langs_title": "Languages",
        "stars": "Stars", "repos": "Public Repos",
        "followers": "Followers", "following": "Following",
    },
    "zh": {
        "title": "GitHub 动态",
        "sub": "近 52 周共 {n} 次贡献",
        "stats_title": "仓库统计",
        "langs_title": "常用语言",
        "stars": "Star 总数", "repos": "公开仓库",
        "followers": "关注者", "following": "正在关注",
    },
}

CTX: dict = {}
STAMP = ""
PAL: dict[str, str] = {}
THEME = "dark"


def load_palette(theme: str) -> dict[str, str]:
    pal = dict(DEFAULT_THEMES[theme])
    if not DESIGN_MD.exists():
        return pal
    text = DESIGN_MD.read_text(encoding="utf-8")
    sec_match = re.search(r"##\s+Colors\b.*?```yaml\s*\n(.*?)```", text, flags=re.DOTALL)
    if not sec_match:
        return pal
    current_group = None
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
        elif indent == 4 and current_group == theme:
            m = re.match(r'^([a-z0-9-]+):\s*"([^"]+)"\s*$', line)
            if m:
                pal[m.group(1)] = m.group(2)
    return pal


def http_json(url: str, *, timeout: int = 25, payload=None, attempts: int = 3):
    last: Exception = RuntimeError(f"no attempt made for {url}")
    for i in range(attempts):
        headers = {
            "User-Agent": "activity-signal-renderer",
            "Accept": "application/vnd.github+json",
        }
        token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN") or ""
        if token and url.startswith(API):
            headers["Authorization"] = f"Bearer {token}"
        body = None
        if payload is not None:
            body = json.dumps(payload).encode()
            headers["Content-Type"] = "application/json"
        req = urllib.request.Request(url, headers=headers, data=body)
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as exc:
            try:
                detail = exc.read()[:160].decode("utf-8", "replace").strip()
            except Exception:
                detail = ""
            last = RuntimeError(f"HTTP {exc.code} {url.split('?')[0]} {detail}".strip())
            if exc.code not in (403, 408, 429, 500, 502, 503, 504) or i == attempts - 1:
                raise last from None
            wait = int(exc.headers.get("Retry-After") or 0) or min(30, 3 * 2 ** i)
        except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as exc:
            last = RuntimeError(f"{url.split('?')[0]}: {exc}")
            if i == attempts - 1:
                raise last from None
            wait = 3 * (i + 1)
        time.sleep(wait)
    raise last


def _bucket_weeks(days, weeks):
    buckets: "OrderedDict[dt.date, int]" = OrderedDict()
    for d, c in days:
        monday = d - dt.timedelta(days=d.weekday())
        buckets[monday] = buckets.get(monday, 0) + c
    ordered = sorted(buckets)[-weeks:]
    return ordered, [buckets[m] for m in ordered], sum(buckets[m] for m in ordered)


def _weekly_graphql(user: str, weeks: int):
    now = dt.datetime.now(dt.timezone.utc)
    data = http_json(f"{API}/graphql", payload={
        "query": (
            "query($login:String!,$from:DateTime!,$to:DateTime!){"
            "user(login:$login){contributionsCollection(from:$from,to:$to){"
            "contributionCalendar{weeks{contributionDays{date contributionCount}}}}}}"
        ),
        "variables": {
            "login": user,
            "from": (now - dt.timedelta(days=364)).strftime("%Y-%m-%dT00:00:00Z"),
            "to": now.strftime("%Y-%m-%dT%H:%M:%SZ"),
        },
    })
    if data.get("errors"):
        raise RuntimeError(data["errors"][0].get("message", "graphql error"))
    cal = data["data"]["user"]["contributionsCollection"]["contributionCalendar"]
    days = [
        (dt.date.fromisoformat(item["date"]), int(item.get("contributionCount", 0) or 0))
        for week in cal["weeks"]
        for item in week["contributionDays"]
    ]
    if not days:
        raise RuntimeError("graphql returned an empty calendar")
    return _bucket_weeks(days, weeks)


def _weekly_jogruber(user: str, weeks: int):
    payload = http_json(CONTRIB_API.format(user=user))
    days = []
    for item in payload.get("contributions", []):
        try:
            d = dt.date.fromisoformat(item["date"])
        except (KeyError, ValueError):
            continue
        days.append((d, int(item.get("count", 0) or 0)))
    if not days:
        raise RuntimeError("contribution API returned no data")
    return _bucket_weeks(days, weeks)


def fetch_weekly(user: str, weeks: int = 52):
    has_tok = bool(os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN"))
    sources = ([("graphql", _weekly_graphql)] if has_tok else []) + [("contributions-api", _weekly_jogruber)]
    problems = []
    for name, fn in sources:
        try:
            mondays, series, total = fn(user, weeks)
            print(f"contributions from {name}: {len(series)} weeks, {total} total")
            return mondays, series, total
        except (urllib.error.URLError, RuntimeError, KeyError, ValueError, TypeError) as exc:
            problems.append(f"{name}: {exc}")
    raise RuntimeError("all contribution sources failed -> " + " | ".join(problems))


def fetch_stats(user: str):
    me = http_json(f"{API}/users/{user}")
    repos, page = [], 1
    while True:
        chunk = http_json(f"{API}/users/{user}/repos?per_page=100&page={page}&sort=updated")
        if not chunk:
            break
        repos.extend(chunk)
        if len(chunk) < 100 or page >= 10:
            break
        page += 1
    stars = sum(int(r.get("stargazers_count", 0)) for r in repos)
    langs: "dict[str, int]" = {}
    for r in repos:
        for name, size in http_json(r["languages_url"]).items():
            langs[name] = langs.get(name, 0) + int(size)
    return {
        "public_repos": int(me.get("public_repos", len(repos))),
        "followers": int(me.get("followers", 0)),
        "following": int(me.get("following", 0)),
        "stars": stars,
        "langs": sorted(langs.items(), key=lambda kv: -kv[1])[:6],
    }


def esc(s) -> str:
    return str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


def fmt_int(n: int) -> str:
    return f"{n:,}"


def nice_max(v: int) -> int:
    if v <= 0:
        return 4
    for cand in (4, 6, 10, 20, 30, 50, 100, 150, 200, 300, 500, 1000, 2000, 5000):
        if v <= cand:
            return cand
    return int(math.ceil(v / 5000.0) * 5000)


def text_w(s: str, size: float) -> float:
    return sum(size * (1.02 if ord(c) > 0x2E80 else 0.60) for c in s)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--username", default="lska367")
    ap.add_argument("--lang", choices=["en", "zh"], default="en")
    ap.add_argument("--theme", choices=["dark", "light"], default="dark")
    ap.add_argument("--out", required=True)
    ap.add_argument("--width", type=int, default=920)
    args = ap.parse_args()

    global CTX, STAMP, PAL, THEME
    CTX = I18N[args.lang]
    THEME = args.theme
    PAL = load_palette(args.theme)
    STAMP = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d")

    mondays, series, total = fetch_weekly(args.username)
    stats = fetch_stats(args.username)

    W, H = args.width, 496
    PAD = 44
    months = MONTHS_ZH if args.lang == "zh" else MONTHS_EN
    area_op = "0.18" if THEME == "dark" else "0.12"
    grid_op = "0.22" if THEME == "dark" else "0.32"
    glow1_op = "0.09" if THEME == "dark" else "0.07"
    glow2_op = "0.07" if THEME == "dark" else "0.05"
    uid = f"{THEME}-{args.lang}"

    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="GitHub Activity">',
        f'<defs>'
        f'<clipPath id="act-clip-{uid}"><rect x="0" y="0" width="{W}" height="{H}" rx="16"/></clipPath>'
        f'<linearGradient id="act-bg-{uid}" x1="0" y1="0" x2="0" y2="1">'
        f'<stop offset="0%" stop-color="{PAL["canvas"]}"/>'
        f'<stop offset="100%" stop-color="{PAL["canvas-to"]}"/>'
        f'</linearGradient>'
        f'<linearGradient id="act-rim-{uid}" x1="0" y1="0" x2="1" y2="0">'
        f'<stop offset="0%" stop-color="{PAL["accent"]}" stop-opacity="0"/>'
        f'<stop offset="50%" stop-color="{PAL["accent"]}" stop-opacity="0.45"/>'
        f'<stop offset="100%" stop-color="{PAL["accent"]}" stop-opacity="0"/>'
        f'</linearGradient>'
        f'<pattern id="act-grid-{uid}" width="48" height="48" patternUnits="userSpaceOnUse">'
        f'<path d="M 48 0 L 0 0 0 48" fill="none" stroke="{PAL["border"]}" stroke-width="0.7" opacity="{grid_op}"/>'
        f'</pattern>'
        f'<radialGradient id="act-glow1-{uid}" cx="{W - 100}" cy="40" r="320" gradientUnits="userSpaceOnUse">'
        f'<stop offset="0%" stop-color="{PAL["glow"]}" stop-opacity="{glow1_op}"/>'
        f'<stop offset="100%" stop-color="{PAL["glow"]}" stop-opacity="0"/>'
        f'</radialGradient>'
        f'<radialGradient id="act-glow2-{uid}" cx="120" cy="{H - 30}" r="280" gradientUnits="userSpaceOnUse">'
        f'<stop offset="0%" stop-color="{PAL["glow-secondary"]}" stop-opacity="{glow2_op}"/>'
        f'<stop offset="100%" stop-color="{PAL["glow-secondary"]}" stop-opacity="0"/>'
        f'</radialGradient>'
        f'<linearGradient id="area-{uid}" x1="0" y1="0" x2="0" y2="1">'
        f'<stop offset="0%" stop-color="{PAL["accent"]}" stop-opacity="{area_op}"/>'
        f'<stop offset="100%" stop-color="{PAL["accent"]}" stop-opacity="0"/>'
        f'</linearGradient>'
        f'</defs>',
        f'<g clip-path="url(#act-clip-{uid})">'
        f'<rect x="0" y="0" width="{W}" height="{H}" fill="url(#act-bg-{uid})"/>'
        f'<rect x="0" y="0" width="{W}" height="{H}" fill="url(#act-grid-{uid})"/>'
        f'<circle cx="{W - 100}" cy="40" r="320" fill="url(#act-glow1-{uid})"/>'
        f'<circle cx="120" cy="{H - 30}" r="280" fill="url(#act-glow2-{uid})"/>'
        f'<line x1="16" y1="1.2" x2="{W - 16}" y2="1.2" stroke="url(#act-rim-{uid})" stroke-width="1.5"/>'
        f'</g>',
        f'<rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="16" fill="none" stroke="{PAL["border"]}" stroke-width="1"/>',
        # Header
        f'<text x="{PAD}" y="48" font-family="{UI_FONT}" font-size="20" font-weight="700" fill="{PAL["on-surface"]}">{esc(CTX["title"])}</text>',
        f'<text x="{PAD + (138 if args.lang == "zh" else 160)}" y="47" font-family="{UI_FONT}" font-size="14" fill="{PAL["on-surface-muted"]}">{esc(CTX["sub"].format(n=fmt_int(total)))}</text>',
        f'<text x="{W - PAD}" y="47" text-anchor="end" font-family="{MONO_FONT}" font-size="13" fill="{PAL["on-surface-muted"]}">{esc(STAMP)}</text>',
    ]

    # Contribution curve
    pl, pr = PAD + 36, W - PAD
    pt, pb = 78, 224
    ymax = nice_max(max(series) if series else 0)

    def px(i: int) -> float:
        return pl + (pr - pl) * i / max(1, len(series) - 1)

    def py(v: float) -> float:
        return pb - (pb - pt) * (v / ymax)

    for t in range(3):
        val = ymax * t / 2
        yy = py(val)
        parts.append(
            f'<line x1="{pl}" y1="{yy:.1f}" x2="{pr}" y2="{yy:.1f}" stroke="{PAL["border"]}" stroke-width="1" opacity="{1 if t == 0 else 0.7}"/>'
            f'<text x="{pl - 12}" y="{yy + 4.5:.1f}" text-anchor="end" font-family="{MONO_FONT}" font-size="13" fill="{PAL["on-surface-muted"]}">{val:g}</text>'
        )

    pts = " ".join(f"{px(i):.1f},{py(v):.1f}" for i, v in enumerate(series))
    parts.append(f'<path d="M {pl},{pb} L {" L ".join(pts.split())} L {pr},{pb} Z" fill="url(#area-{uid})"/>')
    parts.append(f'<polyline points="{pts}" fill="none" stroke="{PAL["accent"]}" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round"/>')
    if series:
        max_v = max(series)
        if max_v > 0:
            mi = series.index(max_v)
            parts.append(f'<circle cx="{px(mi):.1f}" cy="{py(max_v):.1f}" r="4" fill="{PAL["accent"]}"/>')

    # Collision-free X-axis month labels (13px)
    last_key = None
    last_right = -1e9
    for i, m in enumerate(mondays):
        key = (m.year, m.month)
        if key == last_key:
            continue
        last_key = key
        lab = months[m.month - 1]
        lw = text_w(lab, 13)
        lx = max(pl, min(px(i), pr - lw))
        if lx < last_right + 24:
            continue
        last_right = lx + lw
        parts.append(f'<text x="{lx:.1f}" y="{pb + 24}" font-family="{MONO_FONT}" font-size="13" fill="{PAL["on-surface-muted"]}">{esc(lab)}</text>')

    # Horizontal divider separating chart from lower 2-column summary
    dy = 278
    parts.append(f'<line x1="{PAD}" y1="{dy}" x2="{W - PAD}" y2="{dy}" stroke="{PAL["border"]}" stroke-width="1"/>')

    # Lower Left: Stats (x = 44..444)
    parts.append(f'<text x="{PAD}" y="{dy + 38}" font-family="{UI_FONT}" font-size="16" font-weight="700" fill="{PAL["on-surface"]}">{esc(CTX["stats_title"])}</text>')
    cells = [
        (CTX["stars"], fmt_int(stats["stars"]), True),
        (CTX["repos"], fmt_int(stats["public_repos"]), False),
        (CTX["followers"], fmt_int(stats["followers"]), False),
        (CTX["following"], fmt_int(stats["following"]), False),
    ]
    for i, (lab, val, is_acc) in enumerate(cells):
        cx = PAD + (i % 2) * 204
        cy = dy + 82 + (i // 2) * 76
        parts.append(
            f'<text x="{cx}" y="{cy}" font-family="{MONO_FONT}" font-size="30" font-weight="700" letter-spacing="-0.02em" fill="{PAL["accent"] if is_acc else PAL["on-surface"]}">{esc(val)}</text>'
            f'<text x="{cx}" y="{cy + 24}" font-family="{UI_FONT}" font-size="13.5" fill="{PAL["on-surface-muted"]}">{esc(lab)}</text>'
        )

    # Vertical hairline divider
    parts.append(f'<line x1="468" y1="{dy + 24}" x2="468" y2="{H - 30}" stroke="{PAL["border"]}" stroke-width="1"/>')

    # Lower Right: Languages (x = 492..876)
    rx = 492
    bar_w = W - PAD - rx  # 384
    bar_y, bar_h = dy + 58, 12
    parts.append(f'<text x="{rx}" y="{dy + 38}" font-family="{UI_FONT}" font-size="16" font-weight="700" fill="{PAL["on-surface"]}">{esc(CTX["langs_title"])}</text>')

    langs = stats["langs"]
    total_sz = sum(sz for _, sz in langs) or 1
    clip = f"langClip-{THEME}-{args.lang}"
    parts.append(f'<clipPath id="{clip}"><rect x="{rx}" y="{bar_y}" width="{bar_w}" height="{bar_h}" rx="6"/></clipPath>')
    parts.append(f'<rect x="{rx}" y="{bar_y}" width="{bar_w}" height="{bar_h}" rx="6" fill="{PAL["surface-subtle"]}"/>')
    segs, cur = [], float(rx)
    for i, (name, sz) in enumerate(langs):
        seg_w = bar_w * sz / total_sz
        col = LANG_COLORS.get(name) or FALLBACK_COLORS[i % len(FALLBACK_COLORS)]
        segs.append(f'<rect x="{cur:.2f}" y="{bar_y}" width="{seg_w + 0.6:.2f}" height="{bar_h}" fill="{col}"/>')
        cur += seg_w
    parts.append(f'<g clip-path="url(#{clip})">{"".join(segs)}</g>')

    for i, (name, sz) in enumerate(langs):
        col = LANG_COLORS.get(name) or FALLBACK_COLORS[i % len(FALLBACK_COLORS)]
        cx = rx + (i % 2) * 200
        cy = dy + 106 + (i // 2) * 34
        pct = sz * 100.0 / total_sz
        parts.append(
            f'<circle cx="{cx + 5}" cy="{cy - 4.5}" r="4.5" fill="{col}"/>'
            f'<text x="{cx + 18}" y="{cy}" font-family="{UI_FONT}" font-size="13.5" font-weight="600" fill="{PAL["on-surface-secondary"]}">{esc(name)}</text>'
            f'<text x="{cx + 180}" y="{cy}" text-anchor="end" font-family="{MONO_FONT}" font-size="13" fill="{PAL["on-surface-muted"]}">{pct:.1f}%</text>'
        )

    parts.append("</svg>")
    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
    with open(args.out, "w", encoding="utf-8") as fh:
        fh.write("".join(parts))
    print(f"wrote {args.out} ({THEME}/{args.lang}): {len(series)} weeks, {total} contributions, {fmt_int(stats['stars'])} stars")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (urllib.error.URLError, RuntimeError, TimeoutError, KeyError, ValueError) as exc:
        print(f"error: data unavailable, previous image kept ({exc})", file=sys.stderr)
        sys.exit(1)
