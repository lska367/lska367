#!/usr/bin/env python3
"""Render the "Activity Signal" section of the profile README as static SVGs.

Styled under DESIGN.md (Obsidian Telemetry Blueprint): matched dark/light
1280px frames, cobalt-to-violet top rail, crisp tabular metrics, and
collision-free X-axis month labels. The committed SVGs are refreshed daily by
.github/workflows/activity-signal.yml.

Usage:
    render_activity_signal.py --username lska367 --lang en --theme dark --out assets/activity-signal.svg

Exit code is non-zero when live data is unavailable, keeping the previous SVG intact.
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
FALLBACK_COLORS = ["#8b949e", "#a5d6ff", "#d2a8ff", "#ffa657", "#7ee787", "#ff7b72"]

DEFAULT_THEMES = {
    "dark": {
        "bg-from": "#0B1220", "bg-to": "#101C33", "surface": "#111B2E",
        "surface-elevated": "#16233B", "border": "#1E3050", "border-strong": "#2B436E",
        "on-surface": "#F1F5F9", "on-surface-secondary": "#CBD5E1", "on-surface-muted": "#94A3B8",
        "primary": "#38BDF8", "secondary": "#818CF8",
        "accent-cobalt": "#2563EB", "accent-indigo": "#4F46E5", "accent-violet": "#8B5CF6",
        "status-live": "#34D399", "pill-bg": "#13223A", "pill-text": "#93C5FD", "dot": "#FFFFFF",
    },
    "light": {
        "bg-from": "#F8FAFF", "bg-to": "#EBF2FF", "surface": "#FFFFFF",
        "surface-elevated": "#F1F5FD", "border": "#CBD5E1", "border-strong": "#94A3B8",
        "on-surface": "#0F172A", "on-surface-secondary": "#334155", "on-surface-muted": "#475569",
        "primary": "#1D4ED8", "secondary": "#4F46E5",
        "accent-cobalt": "#2563EB", "accent-indigo": "#4F46E5", "accent-violet": "#7C3AED",
        "status-live": "#047857", "pill-bg": "#EFF6FF", "pill-text": "#1E40AF", "dot": "#0B1220",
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
        "eyebrow": "TELEMETRY  ·  GITHUB ACTIVITY SIGNAL",
        "header_title": "52-Week Contribution & Repository Telemetry",
        "chart_title": "Contribution Signal",
        "chart_sub": "{n} contributions across the last 52 weeks",
        "stats_title": "{user}'s GitHub Stats",
        "stats_title_short": "GitHub Stats",
        "langs_title": "Most Used Languages",
        "stars": "Total Stars", "repos": "Public Repos",
        "followers": "Followers", "following": "Following",
    },
    "zh": {
        "eyebrow": "TELEMETRY  ·  GITHUB 活跃度信号",
        "header_title": "近 52 周贡献曲线与仓库统计",
        "chart_title": "贡献信号",
        "chart_sub": "近 52 周共 {n} 次贡献",
        "stats_title": "{user} 的 GitHub 统计",
        "stats_title_short": "GitHub 统计",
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


# --------------------------------------------------------------------------- #
# HTTP
# --------------------------------------------------------------------------- #
def http_json(url: str, *, timeout: int = 25, payload=None, attempts: int = 3):
    last: Exception = RuntimeError(f"no attempt made for {url}")
    for i in range(attempts):
        headers = {
            "User-Agent": "activity-signal-renderer",
            "Accept": "application/vnd.github+json",
        }
        token = github_token()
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


def github_token():
    return os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN") or ""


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
    sources = ([] if not github_token() else [("graphql", _weekly_graphql)]) + [
        ("contributions-api", _weekly_jogruber)
    ]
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
        "langs": sorted(langs.items(), key=lambda kv: -kv[1])[:8],
    }


# --------------------------------------------------------------------------- #
# SVG Helpers
# --------------------------------------------------------------------------- #
def esc(s) -> str:
    return (
        str(s).replace("&", "&amp;").replace("<", "&lt;")
        .replace(">", "&gt;").replace('"', "&quot;")
    )


def fmt_int(n: int) -> str:
    return f"{n:,}"


def nice_max(v: int) -> int:
    if v <= 0:
        return 4
    for cand in (4, 6, 10, 20, 30, 50, 100, 150, 200, 300, 500, 1000, 1500, 2000, 3000, 5000):
        if v <= cand:
            return cand
    return int(math.ceil(v / 5000.0) * 5000)


def panel(x: float, y: float, w: float, h: float, accent: str) -> str:
    return (
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" '
        f'fill="{PAL["surface"]}" stroke="{PAL["border"]}" stroke-width="1"/>'
        f'<rect x="{x + 20}" y="{y}" width="28" height="2" rx="1" fill="{accent}"/>'
    )


def text_w(s: str, size: float) -> float:
    return sum(size * (1.02 if ord(c) > 0x2E80 else 0.58) for c in s)


# --------------------------------------------------------------------------- #
# Sections
# --------------------------------------------------------------------------- #
def build_chart(x: float, y: float, w: float, h: float, mondays, series, total, lang: str) -> str:
    months = MONTHS_ZH if lang == "zh" else MONTHS_EN
    pad = 24
    out = [panel(x, y, w, h, PAL["primary"])]
    out.append(
        f'<text x="{x + pad}" y="{y + 34}" font-family="{UI_FONT}" font-size="16" '
        f'font-weight="700" fill="{PAL["on-surface"]}">{esc(CTX["chart_title"])}</text>'
    )
    out.append(
        f'<text x="{x + pad}" y="{y + 55}" font-family="{UI_FONT}" font-size="13" '
        f'fill="{PAL["on-surface-muted"]}">{esc(CTX["chart_sub"].format(n=fmt_int(total)))}</text>'
    )
    out.append(
        f'<text x="{x + w - pad}" y="{y + 34}" text-anchor="end" font-family="{MONO_FONT}" '
        f'font-size="11" fill="{PAL["on-surface-muted"]}">{esc(STAMP)}</text>'
    )

    pl, pr = x + 64, x + w - pad
    pt, pb = y + 80, y + h - 42
    ymax = nice_max(max(series) if series else 0)
    ticks = 2

    def px(i: int) -> float:
        return pl + (pr - pl) * i / max(1, len(series) - 1)

    def py(v: float) -> float:
        return pb - (pb - pt) * (v / ymax)

    for t in range(ticks + 1):
        val = ymax * t / ticks
        yy = py(val)
        out.append(
            f'<line x1="{pl}" y1="{yy:.1f}" x2="{pr}" y2="{yy:.1f}" '
            f'stroke="{PAL["border"]}" stroke-width="1" '
            f'stroke-dasharray="{"" if t == 0 else "3 4"}" opacity="{1 if t == 0 else 0.7}"/>'
        )
        out.append(
            f'<text x="{pl - 12}" y="{yy + 4:.1f}" text-anchor="end" '
            f'font-family="{MONO_FONT}" font-size="11" fill="{PAL["on-surface-muted"]}">{val:g}</text>'
        )

    pts = " ".join(f"{px(i):.1f},{py(v):.1f}" for i, v in enumerate(series))
    out.append(
        f'<path d="M {pl},{pb} L ' + " L ".join(pts.split()) + f' L {pr},{pb} Z" '
        f'fill="url(#areaGrad)"/>'
    )
    out.append(
        f'<polyline points="{pts}" fill="none" stroke="{PAL["primary"]}" stroke-width="2.2" '
        f'stroke-linejoin="round" stroke-linecap="round"/>'
    )
    # Highlight dots only on non-zero peaks or last point to keep chart clean
    for i, v in enumerate(series):
        if v > 0 or i == len(series) - 1:
            r = "3.4" if v == max(series) and v > 0 else "2.4"
            fill = PAL["status-live"] if v == max(series) and v > 0 else PAL["primary"]
            out.append(f'<circle cx="{px(i):.1f}" cy="{py(v):.1f}" r="{r}" fill="{fill}"/>')

    # Collision-free X-axis month labels
    last_key = None
    last_right_x = -1e9
    for i, m in enumerate(mondays):
        key = (m.year, m.month)
        if key == last_key:
            continue
        last_key = key
        lab = months[m.month - 1]
        if m.month == 1:
            lab = f"{m.year} {lab}" if lang == "zh" else f"{lab} {m.year}"
        lw = text_w(lab, 11)
        lx = max(pl, min(px(i), pr - lw))
        if lx < last_right_x + 18:
            continue
        last_right_x = lx + lw
        out.append(
            f'<text x="{lx:.1f}" y="{pb + 22}" font-family="{MONO_FONT}" '
            f'font-size="11" fill="{PAL["on-surface-muted"]}">{esc(lab)}</text>'
        )
    return "".join(out)


def build_stats(x: float, y: float, w: float, h: float, stats: dict, user: str) -> str:
    pad = 24
    out = [panel(x, y, w, h, PAL["status-live"])]
    full = CTX["stats_title"].format(user=user)
    short = CTX["stats_title_short"]
    head = full if text_w(full, 16) + text_w(STAMP, 10.5) + 28 <= w - 2 * pad else short
    out.append(
        f'<text x="{x + pad}" y="{y + 34}" font-family="{UI_FONT}" font-size="16" '
        f'font-weight="700" fill="{PAL["on-surface"]}">{esc(head)}</text>'
    )
    out.append(
        f'<text x="{x + w - pad}" y="{y + 34}" text-anchor="end" font-family="{MONO_FONT}" '
        f'font-size="10.5" fill="{PAL["on-surface-muted"]}">{esc(STAMP)}</text>'
    )
    out.append(
        f'<line x1="{x + pad}" y1="{y + 48}" x2="{x + w - pad}" y2="{y + 48}" '
        f'stroke="{PAL["border"]}" stroke-width="1" opacity="0.65"/>'
    )

    cells = [
        (CTX["stars"], fmt_int(stats["stars"]), PAL["primary"]),
        (CTX["repos"], fmt_int(stats["public_repos"]), PAL["on-surface"]),
        (CTX["followers"], fmt_int(stats["followers"]), PAL["status-live"]),
        (CTX["following"], fmt_int(stats["following"]), PAL["secondary"]),
    ]
    col_w = (w - 2 * pad) / 2
    for i, (lab, val, col) in enumerate(cells):
        cx = x + pad + (i % 2) * col_w
        cy = y + 80 + (i // 2) * 80
        out.append(f'<circle cx="{cx + 5}" cy="{cy - 4}" r="3.5" fill="{col}"/>')
        out.append(
            f'<text x="{cx + 16}" y="{cy}" font-family="{UI_FONT}" font-size="12.5" '
            f'fill="{PAL["on-surface-muted"]}">{esc(lab)}</text>'
        )
        out.append(
            f'<text x="{cx + 16}" y="{cy + 36}" font-family="{MONO_FONT}" font-size="30" '
            f'font-weight="700" letter-spacing="-0.02em" fill="{col}">{esc(val)}</text>'
        )
    return "".join(out)


def build_langs(x: float, y: float, w: float, h: float, langs: list) -> str:
    pad = 24
    out = [panel(x, y, w, h, PAL["secondary"])]
    out.append(
        f'<text x="{x + pad}" y="{y + 34}" font-family="{UI_FONT}" font-size="16" '
        f'font-weight="700" fill="{PAL["on-surface"]}">{esc(CTX["langs_title"])}</text>'
    )
    out.append(
        f'<text x="{x + w - pad}" y="{y + 34}" text-anchor="end" font-family="{MONO_FONT}" '
        f'font-size="10.5" fill="{PAL["on-surface-muted"]}">{esc(STAMP)}</text>'
    )
    out.append(
        f'<line x1="{x + pad}" y1="{y + 48}" x2="{x + w - pad}" y2="{y + 48}" '
        f'stroke="{PAL["border"]}" stroke-width="1" opacity="0.65"/>'
    )

    bar_y, bar_h = y + 66, 12
    bar_w = w - 2 * pad
    total = sum(sz for _, sz in langs) or 1
    clip = f"langClip-{THEME}-{int(x)}"
    out.append(
        f'<clipPath id="{clip}"><rect x="{x + pad}" y="{bar_y}" width="{bar_w}" '
        f'height="{bar_h}" rx="6"/></clipPath>'
    )
    out.append(
        f'<rect x="{x + pad}" y="{bar_y}" width="{bar_w}" height="{bar_h}" rx="6" '
        f'fill="{PAL["surface-elevated"]}"/>'
    )
    segs, cursor = [], float(x + pad)
    for i, (name, size) in enumerate(langs):
        width = bar_w * size / total
        color = LANG_COLORS.get(name) or FALLBACK_COLORS[i % len(FALLBACK_COLORS)]
        segs.append(
            f'<rect x="{cursor:.2f}" y="{bar_y}" width="{width + 0.6:.2f}" '
            f'height="{bar_h}" fill="{color}"/>'
        )
        cursor += width
    out.append(f'<g clip-path="url(#{clip})">{"".join(segs)}</g>')

    col_w = bar_w / 2
    for i, (name, size) in enumerate(langs):
        color = LANG_COLORS.get(name) or FALLBACK_COLORS[i % len(FALLBACK_COLORS)]
        cx = x + pad + (i % 2) * col_w
        cy = y + 112 + (i // 2) * 32
        pct = size * 100.0 / total
        out.append(f'<circle cx="{cx + 5}" cy="{cy - 4}" r="4.5" fill="{color}"/>')
        out.append(
            f'<text x="{cx + 18}" y="{cy}" font-family="{UI_FONT}" font-size="13" '
            f'font-weight="600" fill="{PAL["on-surface-secondary"]}">{esc(name)}</text>'
        )
        out.append(
            f'<text x="{cx + col_w - 18}" y="{cy}" text-anchor="end" font-family="{MONO_FONT}" '
            f'font-size="12" fill="{PAL["on-surface-muted"]}">{pct:.1f}%</text>'
        )
    return "".join(out)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--username", default="lska367")
    ap.add_argument("--lang", choices=["en", "zh"], default="en")
    ap.add_argument("--theme", choices=["dark", "light"], default="dark")
    ap.add_argument("--out", required=True)
    ap.add_argument("--width", type=int, default=1280)
    args = ap.parse_args()

    global CTX, STAMP, PAL, THEME
    CTX = I18N[args.lang]
    THEME = args.theme
    PAL = load_palette(args.theme)
    STAMP = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")

    mondays, series, total = fetch_weekly(args.username)
    stats = fetch_stats(args.username)

    W = args.width
    pad = 40
    inner = W - 2 * pad
    gap = 16
    left_w = (inner - gap) / 2
    right_w = inner - left_w - gap
    header_h = 84
    chart_h, cards_h = 264, 232
    H = header_h + chart_h + gap + cards_h + 24

    dot_op = "0.045" if THEME == "dark" else "0.05"
    glow_op = "0.20" if THEME == "dark" else "0.14"
    area_top_op = "0.34" if THEME == "dark" else "0.22"

    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
        f'viewBox="0 0 {W} {H}" role="img" aria-label="Activity signal">',
        "<defs>",
        f'<clipPath id="frame-clip"><rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="14"/></clipPath>',
        f'<linearGradient id="bg" x1="0" y1="0" x2="{W}" y2="{H}" gradientUnits="userSpaceOnUse">'
        f'<stop offset="0" stop-color="{PAL["bg-from"]}"/>'
        f'<stop offset="1" stop-color="{PAL["bg-to"]}"/></linearGradient>',
        f'<linearGradient id="top-rail" x1="0" y1="0" x2="{W}" y2="0" gradientUnits="userSpaceOnUse">'
        f'<stop offset="0" stop-color="{PAL["accent-cobalt"]}"/>'
        f'<stop offset="0.5" stop-color="{PAL["accent-indigo"]}"/>'
        f'<stop offset="1" stop-color="{PAL["accent-violet"]}"/></linearGradient>',
        f'<radialGradient id="glow-a" cx="0.5" cy="0.5" r="0.5">'
        f'<stop offset="0" stop-color="{PAL["accent-cobalt"]}" stop-opacity="{glow_op}"/>'
        f'<stop offset="1" stop-color="{PAL["accent-cobalt"]}" stop-opacity="0"/></radialGradient>',
        f'<radialGradient id="glow-b" cx="0.5" cy="0.5" r="0.5">'
        f'<stop offset="0" stop-color="{PAL["accent-violet"]}" stop-opacity="{glow_op}"/>'
        f'<stop offset="1" stop-color="{PAL["accent-violet"]}" stop-opacity="0"/></radialGradient>',
        f'<pattern id="dots" width="26" height="26" patternUnits="userSpaceOnUse">'
        f'<circle cx="1.5" cy="1.5" r="1.15" fill="{PAL["dot"]}" opacity="{dot_op}"/></pattern>',
        '<linearGradient id="areaGrad" x1="0" y1="0" x2="0" y2="1">'
        f'<stop offset="0%" stop-color="{PAL["primary"]}" stop-opacity="{area_top_op}"/>'
        f'<stop offset="100%" stop-color="{PAL["primary"]}" stop-opacity="0.01"/>'
        '</linearGradient>',
        "</defs>",
        '<g clip-path="url(#frame-clip)">',
        f'<rect width="{W}" height="{H}" fill="url(#bg)"/>',
        f'<circle cx="{W - 140}" cy="30" r="320" fill="url(#glow-a)"/>',
        f'<circle cx="200" cy="{H - 20}" r="280" fill="url(#glow-b)"/>',
        f'<rect width="{W}" height="{H}" fill="url(#dots)"/>',
        f'<rect x="0" y="0" width="{W}" height="3" fill="url(#top-rail)"/>',
        "</g>",
        f'<rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="14" fill="none" stroke="{PAL["border"]}" stroke-width="1"/>',
        '<g>',
        f'<circle cx="46" cy="31" r="7.5" fill="{PAL["status-live"]}" opacity="0.20"/>',
        f'<circle cx="46" cy="31" r="3.5" fill="{PAL["status-live"]}"/>',
        f'<text x="60" y="35" font-family="{MONO_FONT}" font-size="11" font-weight="600" letter-spacing="0.08em" fill="{PAL["on-surface-muted"]}">{esc(CTX["eyebrow"])}</text>',
        f'<text x="{pad}" y="68" font-family="{UI_FONT}" font-size="22" font-weight="700" letter-spacing="-0.01em" fill="{PAL["on-surface"]}">{esc(CTX["header_title"])}</text>',
        '</g>',
        build_chart(pad, header_h, inner, chart_h, mondays, series, total, args.lang),
        build_stats(pad, header_h + chart_h + gap, left_w, cards_h, stats, args.username),
        build_langs(pad + left_w + gap, header_h + chart_h + gap, right_w, cards_h, stats["langs"]),
        "</svg>",
    ]
    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
    with open(args.out, "w", encoding="utf-8") as fh:
        fh.write("".join(svg))
    print(
        f"wrote {args.out} ({THEME}/{args.lang}): {len(series)} weeks, {total} contributions, "
        f"{fmt_int(stats['stars'])} stars, {len(stats['langs'])} languages"
    )
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (urllib.error.URLError, RuntimeError, TimeoutError, KeyError, ValueError) as exc:
        print(f"error: data unavailable, previous image kept ({exc})", file=sys.stderr)
        sys.exit(1)
