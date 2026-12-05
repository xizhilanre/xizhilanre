#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate warm-sunset SVG assets for github.com/xizhilanre profile README."""
import json, base64, os, datetime, math

BASE = os.path.dirname(os.path.abspath(__file__))      # scripts/
ROOT = os.path.dirname(BASE)                            # repo root
OUT = os.path.join(ROOT, "assets")
os.makedirs(OUT, exist_ok=True)

# ---------------- palette ----------------
BG0, BG1, BG2 = "#170C14", "#2A1020", "#3A1526"
CORAL, ORANGE, AMBER, PINK = "#FF6B5A", "#FF8A3D", "#FFC15E", "#FF4D8D"
CREAM, MUTED = "#FFF1E0", "#C79A8E"
EMPTY_CELL = "#2E1A26"

FONT = "'Inter','PingFang SC','Hiragino Sans GB','Microsoft YaHei','Noto Sans SC',sans-serif"
MONO = "'JetBrains Mono','Fira Code','Cascadia Code',Consolas,monospace"

def esc(s):
    return (s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
             .replace('"', "&quot;"))

# ---------------- data ----------------
raw = json.load(open(os.path.join(BASE, "raw.json"), encoding="utf-8-sig"))
u = raw["data"]["user"]
cc = u["contributionsCollection"]
cal = cc["contributionCalendar"]
weeks = cal["weeks"]
total_contribs = cal["totalContributions"]
commits = cc["totalCommitContributions"]
prs = cc["totalPullRequestContributions"]
issues = cc["totalIssueContributions"]
repo_total = u["repositories"]["totalCount"]
stars = sum(n["stargazers"]["totalCount"] for n in u["repositories"]["nodes"])

# ---------------- 1. hero ----------------
def hero():
    W, H = 1200, 400
    av = base64.b64encode(open(os.path.join(BASE, "avatar.png"), "rb").read()).decode()

    dots = []
    pts = [(120, 300, 3), (208, 236, 2), (330, 330, 2.5), (880, 320, 3),
           (980, 250, 2), (1070, 300, 2.5), (760, 96, 2), (455, 108, 2)]
    for i, (x, y, r) in enumerate(pts):
        dots.append(
            f'<circle cx="{x}" cy="{y}" r="{r}" fill="{CREAM}" opacity="0.55">'
            f'<animate attributeName="cy" values="{y};{y-12};{y}" dur="{5+i*0.7:.1f}s" '
            f'begin="-{i*0.6:.1f}s" repeatCount="indefinite"/>'
            f'<animate attributeName="opacity" values="0.15;0.7;0.15" dur="{4+i*0.5:.1f}s" '
            f'begin="-{i*0.4:.1f}s" repeatCount="indefinite"/></circle>')

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" fill="none" role="img" aria-label="xizhilanre">
<defs>
  <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0%" stop-color="{BG0}"/><stop offset="55%" stop-color="{BG1}"/><stop offset="100%" stop-color="{BG2}"/>
  </linearGradient>
  <radialGradient id="sun" cx="50%" cy="50%" r="50%">
    <stop offset="0%" stop-color="{AMBER}" stop-opacity="0.55"/>
    <stop offset="45%" stop-color="{ORANGE}" stop-opacity="0.28"/>
    <stop offset="100%" stop-color="{CORAL}" stop-opacity="0"/>
  </radialGradient>
  <linearGradient id="ring" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0%" stop-color="{AMBER}"/><stop offset="50%" stop-color="{ORANGE}"/><stop offset="100%" stop-color="{PINK}"/>
  </linearGradient>
  <linearGradient id="route" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0%" stop-color="{AMBER}"/><stop offset="50%" stop-color="{ORANGE}"/><stop offset="100%" stop-color="{PINK}"/>
  </linearGradient>
  <linearGradient id="hline" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0%" stop-color="{ORANGE}" stop-opacity="0"/>
    <stop offset="50%" stop-color="{AMBER}" stop-opacity="0.8"/>
    <stop offset="100%" stop-color="{PINK}" stop-opacity="0"/>
  </linearGradient>
  <filter id="soft" x="-60%" y="-60%" width="220%" height="220%">
    <feGaussianBlur stdDeviation="46"/>
  </filter>
  <clipPath id="avclip"><circle cx="600" cy="117" r="55"/></clipPath>
  <clipPath id="card"><rect width="{W}" height="{H}" rx="26"/></clipPath>
  <linearGradient id="hill1" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0%" stop-color="{PINK}" stop-opacity="0.30"/><stop offset="100%" stop-color="{PINK}" stop-opacity="0.02"/>
  </linearGradient>
  <linearGradient id="hill2" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0%" stop-color="{CORAL}" stop-opacity="0.48"/><stop offset="100%" stop-color="{CORAL}" stop-opacity="0.05"/>
  </linearGradient>
  <linearGradient id="hill3" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0%" stop-color="{ORANGE}" stop-opacity="0.62"/><stop offset="100%" stop-color="{AMBER}" stop-opacity="0.10"/>
  </linearGradient>
</defs>

<g clip-path="url(#card)">
<rect width="{W}" height="{H}" fill="url(#bg)"/>

<g filter="url(#soft)">
  <ellipse cx="600" cy="150" rx="300" ry="150" fill="url(#sun)"/>
  <ellipse cx="190" cy="360" rx="240" ry="90" fill="{PINK}" opacity="0.16"/>
  <ellipse cx="1010" cy="345" rx="260" ry="100" fill="{ORANGE}" opacity="0.16"/>
</g>

{"".join(dots)}

<circle cx="600" cy="418" r="168" fill="url(#sun)" opacity="0.75"/>
<path d="M0 330 C 160 300, 280 344, 440 328 S 700 296, 880 328 S 1080 344, 1200 322 L1200 400 L0 400 Z" fill="url(#hill1)"/>
<path d="M0 356 C 180 332, 320 368, 500 350 S 760 324, 940 352 S 1100 368, 1200 348 L1200 400 L0 400 Z" fill="url(#hill2)"/>
<path d="M0 378 C 200 360, 360 392, 560 374 S 820 354, 1000 376 S 1120 388, 1200 374 L1200 400 L0 400 Z" fill="url(#hill3)"/>

<!-- avatar -->
<circle cx="600" cy="117" r="62" fill="none" stroke="url(#ring)" stroke-opacity="0.35" stroke-width="1.5"/>
<circle cx="600" cy="117" r="64" fill="none" stroke="url(#ring)" stroke-width="3.5" stroke-linecap="round"
        stroke-dasharray="46 24">
  <animateTransform attributeName="transform" type="rotate" from="0 600 117" to="360 600 117" dur="24s" repeatCount="indefinite"/>
</circle>
<image href="data:image/png;base64,{av}" x="545" y="62" width="110" height="110" clip-path="url(#avclip)" preserveAspectRatio="xMidYMid slice"/>

<!-- name -->
<text x="600" y="228" text-anchor="middle" font-family="{FONT}" font-size="54" font-weight="800"
      letter-spacing="1.5" fill="{CREAM}">xizhilanre</text>

<!-- route -->
<text x="600" y="268" text-anchor="middle" font-family="{FONT}" font-size="23" font-weight="600"
      letter-spacing="2.5" fill="url(#route)">前端 &#8594; Agent &#8594; 售前 &#8594; 猎头</text>

<!-- sub -->
<text x="600" y="302" text-anchor="middle" font-family="{FONT}" font-size="16.5"
      letter-spacing="1.2" fill="{MUTED}">AI 头部猎头实习中 · 持续寻找新可能</text>
</g>

<rect width="{W}" height="{H}" rx="26" fill="none" stroke="{ORANGE}" stroke-opacity="0.22"/>
<text x="34" y="34" font-family="{MONO}" font-size="11" letter-spacing="2.4" fill="{AMBER}" opacity="0.55">PROFILE · 2026</text>
<text x="{W-34}" y="34" text-anchor="end" font-family="{MONO}" font-size="11" letter-spacing="2.4" fill="{AMBER}" opacity="0.55">CN / EN</text>
</svg>'''

# ---------------- 2. roadmap ----------------
def roadmap():
    W, H = 1200, 320
    nodes = [
        ("01", "前端", "写代码的人", AMBER, ORANGE),
        ("02", "Agent", "造工具的人", ORANGE, CORAL),
        ("03", "售前", "讲方案的人", CORAL, PINK),
        ("04", "猎头", "见人的人", PINK, "#B14A8F"),
    ]
    xs = [170, 456, 742, 1028]
    y = 150

    g = []
    # flowing wave path
    d = (f'M {xs[0]} {y} Q {(xs[0]+xs[1])/2} 96 {xs[1]} {y} '
         f'Q {(xs[1]+xs[2])/2} 96 {xs[2]} {y} Q {(xs[2]+xs[3])/2} 96 {xs[3]} {y}')
    g.append(f'<path d="{d}" stroke="url(#flow)" stroke-width="3" stroke-linecap="round" fill="none" stroke-dasharray="10 12" opacity="0.85">'
             f'<animate attributeName="stroke-dashoffset" from="0" to="-44" dur="1.6s" repeatCount="indefinite"/></path>')

    for i, ((num, title, sub, c1, c2), x) in enumerate(zip(nodes, xs)):
        g.append(f'''<g>
  <circle cx="{x}" cy="{y}" r="46" fill="{c1}" opacity="0.14"/>
  <circle cx="{x}" cy="{y}" r="38" fill="url(#n{i})"/>
  <circle cx="{x}" cy="{y}" r="31" fill="{BG1}"/>
  <text x="{x}" y="{y+6}" text-anchor="middle" font-family="{MONO}" font-size="18" font-weight="700" fill="{c1}">{num}</text>
  <circle cx="{x}" cy="{y}" r="38" fill="none" stroke="{c1}" stroke-width="1.6" opacity="0.9">
    <animate attributeName="r" values="38;43;38" dur="{3.4+i*0.35:.1f}s" begin="-{i*0.5:.1f}s" repeatCount="indefinite"/>
    <animate attributeName="opacity" values="0.9;0.25;0.9" dur="{3.4+i*0.35:.1f}s" begin="-{i*0.5:.1f}s" repeatCount="indefinite"/>
  </circle>
  <text x="{x}" y="{y+78}" text-anchor="middle" font-family="{FONT}" font-size="25" font-weight="700" fill="{CREAM}">{esc(title)}</text>
  <text x="{x}" y="{y+104}" text-anchor="middle" font-family="{FONT}" font-size="14" fill="{MUTED}">{esc(sub)}</text>
</g>''')
    defs = "".join(
        f'<linearGradient id="n{i}" x1="0" y1="0" x2="1" y2="1">'
        f'<stop offset="0%" stop-color="{c1}"/><stop offset="100%" stop-color="{c2}"/></linearGradient>'
        for i, (_, _, _, c1, c2) in enumerate(nodes))

    now_tag = f'''<g>
  <rect x="{xs[3]-46}" y="{y-92}" width="92" height="27" rx="13.5" fill="{PINK}" opacity="0.16"/>
  <rect x="{xs[3]-46}" y="{y-92}" width="92" height="27" rx="13.5" fill="none" stroke="{PINK}" stroke-opacity="0.5"/>
  <text x="{xs[3]}" y="{y-73}" text-anchor="middle" font-family="{FONT}" font-size="12.5" font-weight="600" fill="{PINK}">现在这里</text>
</g>'''

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" fill="none" role="img" aria-label="前端 to Agent to 售前 to 猎头">
<defs>
  <linearGradient id="flow" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0%" stop-color="{AMBER}"/><stop offset="55%" stop-color="{CORAL}"/><stop offset="100%" stop-color="{PINK}"/>
  </linearGradient>
  <linearGradient id="cardbg" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0%" stop-color="#1E0F1A"/><stop offset="100%" stop-color="#170C14"/>
  </linearGradient>
  {defs}
</defs>
<rect width="{W}" height="{H}" rx="24" fill="url(#cardbg)"/>
<rect width="{W}" height="{H}" rx="24" fill="none" stroke="{ORANGE}" stroke-opacity="0.18"/>
<text x="60" y="58" font-family="{MONO}" font-size="12.5" letter-spacing="2.2" fill="{AMBER}" opacity="0.8">THE ROUTE / 我的路径</text>
<line x1="60" y1="70" x2="240" y2="70" stroke="{ORANGE}" stroke-opacity="0.4"/>
{now_tag}
{"".join(g)}
</svg>'''

# ---------------- 3. heatmap ----------------
def heatmap():
    W, H = 1200, 430
    cell, gap = 15.5, 4.5
    pitch = cell + gap
    left, top = 74, 206
    rows = 7

    # weekday rows: Sunday(0) .. Saturday(6)
    grid = {}
    for w, week in enumerate(weeks):
        for day in week["contributionDays"]:
            dt = datetime.date.fromisoformat(day["date"])
            r = dt.isoweekday() % 7
            grid[(w, r)] = day["contributionCount"]

    def color(c):
        if c == 0: return EMPTY_CELL
        if c == 1: return "#6B2B31"
        if c == 2: return "#A93A38"
        if c <= 4: return CORAL
        if c <= 7: return ORANGE
        return AMBER

    cells = []
    for (w, r), c in sorted(grid.items()):
        x = left + w * pitch
        y = top + r * pitch
        delay = 0.02 * w + 0.03 * r
        glow = (f'<circle cx="{x+cell/2}" cy="{y+cell/2}" r="{cell*0.95}" fill="{color(c)}" opacity="0.16"/>'
                if c >= 3 else "")
        cells.append(
            f'<g opacity="0"><animate attributeName="opacity" from="0" to="1" '
            f'dur="0.45s" begin="{delay:.2f}s" fill="freeze"/>{glow}'
            f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" rx="4" fill="{color(c)}"/></g>')

    # month labels
    months = ["1月","2月","3月","4月","5月","6月","7月","8月","9月","10月","11月","12月"]
    labels, seen = [], set()
    for w, week in enumerate(weeks):
        if not week["contributionDays"]: continue
        dt = datetime.date.fromisoformat(week["contributionDays"][0]["date"])
        if dt.month not in seen and dt.day <= 7:
            seen.add(dt.month)
            labels.append(f'<text x="{left + w*pitch}" y="{top-12}" font-family="{FONT}" '
                          f'font-size="12" fill="{MUTED}">{months[dt.month-1]}</text>')

    wd = []
    for r, name in [(1, "一"), (3, "三"), (5, "五")]:
        wd.append(f'<text x="{left-16}" y="{top + r*pitch + cell*0.78}" text-anchor="end" '
                  f'font-family="{FONT}" font-size="11.5" fill="{MUTED}">{name}</text>')

    # stat tiles
    tiles = [(f"{total_contribs}", "近一年贡献", AMBER), (f"{commits}", "Commits", ORANGE),
             (f"{prs}", "Pull Requests", CORAL), (f"{repo_total}", "公开仓库", PINK),
             (f"{stars}", "Stars", "#C97BD8")]
    tw, tgap, ty = 196, 18, 92
    tile_svg = []
    for i, (val, lab, col) in enumerate(tiles):
        x = left + i * (tw + tgap)
        tile_svg.append(f'''<g>
  <rect x="{x}" y="{ty}" width="{tw}" height="72" rx="14" fill="{col}" opacity="0.09"/>
  <rect x="{x}" y="{ty}" width="{tw}" height="72" rx="14" fill="none" stroke="{col}" stroke-opacity="0.28"/>
  <text x="{x+18}" y="{ty+34}" font-family="{MONO}" font-size="24" font-weight="700" fill="{col}">{val}</text>
  <text x="{x+18}" y="{ty+56}" font-family="{FONT}" font-size="12" fill="{MUTED}">{lab}</text>
</g>''')

    # legend
    leg = []
    for i, c in enumerate([EMPTY_CELL, "#6B2B31", "#A93A38", CORAL, ORANGE, AMBER]):
        leg.append(f'<rect x="{W-300+i*22}" y="{H-42}" width="15" height="15" rx="4" fill="{c}"/>')
    legend = ("".join(leg) +
              f'<text x="{W-300-14}" y="{H-30}" text-anchor="end" font-family="{FONT}" font-size="11.5" fill="{MUTED}">少</text>'
              f'<text x="{W-300+6*22+6}" y="{H-30}" font-family="{FONT}" font-size="11.5" fill="{MUTED}">多</text>')

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" fill="none" role="img" aria-label="GitHub 近一年贡献热力图">
<defs>
  <linearGradient id="hbg" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0%" stop-color="#1E0F1A"/><stop offset="100%" stop-color="#150A12"/>
  </linearGradient>
</defs>
<rect width="{W}" height="{H}" rx="24" fill="url(#hbg)"/>
<rect width="{W}" height="{H}" rx="24" fill="none" stroke="{ORANGE}" stroke-opacity="0.18"/>
<text x="{left}" y="52" font-family="{FONT}" font-size="16" font-weight="600" fill="{CREAM}">贡献热力图</text>
<text x="{left+96}" y="52" font-family="{MONO}" font-size="12.5" fill="{MUTED}">last 365 days</text>
{"".join(tile_svg)}
{"".join(labels)}
{"".join(wd)}
{"".join(cells)}
{legend}
</svg>'''

# ---------------- 4. ziwei ----------------
def ziwei():
    S = 460
    cx = cy = S / 2
    palaces = ["命宫","兄弟","夫妻","子女","财帛","疾厄","迁移","交友","官禄","田宅","福德","父母"]
    labels = []
    for i, p in enumerate(palaces):
        a = math.radians(i * 30 - 90)
        r = 152
        x, y = cx + r * math.cos(a), cy + r * math.sin(a)
        labels.append(f'<text x="{x:.1f}" y="{y+4:.1f}" text-anchor="middle" font-family="{FONT}" '
                      f'font-size="13" font-weight="600" fill="{CREAM}" opacity="0.78">{p}</text>')

    ticks = []
    for i in range(72):
        a = math.radians(i * 5)
        r1, r2 = (196, 206) if i % 6 == 0 else (200, 206)
        x1, y1 = cx + r1*math.cos(a), cy + r1*math.sin(a)
        x2, y2 = cx + r2*math.cos(a), cy + r2*math.sin(a)
        ticks.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
                     f'stroke="{AMBER}" stroke-opacity="{0.75 if i%6==0 else 0.3}" stroke-width="1.4"/>')

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{S}" height="{S}" viewBox="0 0 {S} {S}" fill="none" role="img" aria-label="紫微斗数盘">
<defs>
  <linearGradient id="zbg" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0%" stop-color="#1E0F1A"/><stop offset="100%" stop-color="#140A11"/>
  </linearGradient>
  <radialGradient id="zcore" cx="50%" cy="50%" r="50%">
    <stop offset="0%" stop-color="{AMBER}" stop-opacity="0.95"/>
    <stop offset="45%" stop-color="{ORANGE}" stop-opacity="0.6"/>
    <stop offset="100%" stop-color="{PINK}" stop-opacity="0.08"/>
  </radialGradient>
  <radialGradient id="zglow" cx="50%" cy="50%" r="50%">
    <stop offset="0%" stop-color="{CORAL}" stop-opacity="0.35"/>
    <stop offset="65%" stop-color="{PINK}" stop-opacity="0.08"/>
    <stop offset="100%" stop-color="{PINK}" stop-opacity="0"/>
  </radialGradient>
  <linearGradient id="zring" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0%" stop-color="{AMBER}"/><stop offset="60%" stop-color="{CORAL}"/><stop offset="100%" stop-color="{PINK}"/>
  </linearGradient>
</defs>
<rect width="{S}" height="{S}" rx="28" fill="url(#zbg)"/>
<rect width="{S}" height="{S}" rx="28" fill="none" stroke="{ORANGE}" stroke-opacity="0.22"/>
<circle cx="{cx}" cy="{cy}" r="196" fill="url(#zglow)"/>

<g>
  {"".join(ticks)}
  <animateTransform attributeName="transform" type="rotate" from="0 {cx} {cy}" to="360 {cx} {cy}" dur="120s" repeatCount="indefinite"/>
</g>

<circle cx="{cx}" cy="{cy}" r="186" fill="none" stroke="url(#zring)" stroke-opacity="0.75" stroke-width="1.8"/>
<circle cx="{cx}" cy="{cy}" r="184" fill="none" stroke="url(#zring)" stroke-width="2.4" stroke-dasharray="3 17" stroke-linecap="round">
  <animateTransform attributeName="transform" type="rotate" from="360 {cx} {cy}" to="0 {cx} {cy}" dur="80s" repeatCount="indefinite"/>
</circle>
<circle cx="{cx}" cy="{cy}" r="118" fill="none" stroke="{CORAL}" stroke-opacity="0.35" stroke-width="1"/>
<circle cx="{cx}" cy="{cy}" r="118" fill="none" stroke="{AMBER}" stroke-opacity="0.22" stroke-dasharray="1 11" stroke-linecap="round">
  <animateTransform attributeName="transform" type="rotate" from="0 {cx} {cy}" to="-360 {cx} {cy}" dur="140s" repeatCount="indefinite"/>
</circle>
{"".join(labels)}

<circle cx="{cx}" cy="{cy}" r="82" fill="url(#zcore)" opacity="0.42"/>
<circle cx="{cx}" cy="{cy}" r="82" fill="none" stroke="url(#zring)" stroke-opacity="0.55" stroke-width="1.2"/>
<circle cx="{cx}" cy="{cy}" r="70" fill="#1B0E19" fill-opacity="0.72" stroke="url(#zring)" stroke-opacity="0.9" stroke-width="1.6"/>
<text x="{cx}" y="{cy-2}" text-anchor="middle" font-family="{FONT}" font-size="23" font-weight="800" fill="{CREAM}" letter-spacing="3">命由己造</text>
<text x="{cx}" y="{cy+25}" text-anchor="middle" font-family="{MONO}" font-size="10.5" letter-spacing="2" fill="{AMBER}">ZI WEI DOU SHU</text>
</svg>'''

# ---------------- 5. footer ----------------
def footer():
    W, H = 1200, 150
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" fill="none" role="img" aria-label="footer">
<defs>
  <linearGradient id="fw3" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0%" stop-color="{PINK}" stop-opacity="0.55"/>
    <stop offset="100%" stop-color="{PINK}" stop-opacity="0.06"/>
  </linearGradient>
  <linearGradient id="fw2" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0%" stop-color="{CORAL}" stop-opacity="0.85"/>
    <stop offset="100%" stop-color="{CORAL}" stop-opacity="0.18"/>
  </linearGradient>
  <linearGradient id="fw1" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0%" stop-color="{ORANGE}" stop-opacity="0.95"/>
    <stop offset="100%" stop-color="{AMBER}" stop-opacity="0.35"/>
  </linearGradient>
  <radialGradient id="fsun" cx="50%" cy="50%" r="50%">
    <stop offset="0%" stop-color="{AMBER}" stop-opacity="0.9"/>
    <stop offset="60%" stop-color="{ORANGE}" stop-opacity="0.35"/>
    <stop offset="100%" stop-color="{ORANGE}" stop-opacity="0"/>
  </radialGradient>
  <filter id="fblur"><feGaussianBlur stdDeviation="14"/></filter>
</defs>

<circle cx="600" cy="150" r="120" fill="url(#fsun)" opacity="0.55"/>
<path d="M0 106 C 170 74, 300 128, 470 104 S 730 68, 900 102 S 1080 126, 1200 98 L1200 150 L0 150 Z" fill="url(#fw3)"/>
<path d="M0 118 C 190 92, 320 140, 500 116 S 760 86, 930 114 S 1090 136, 1200 112 L1200 150 L0 150 Z" fill="url(#fw2)"/>
<path d="M0 132 C 210 112, 350 152, 540 132 S 800 108, 970 130 S 1110 146, 1200 128 L1200 150 L0 150 Z" fill="url(#fw1)"/>

<text x="60" y="42" font-family="{MONO}" font-size="15" font-weight="700" letter-spacing="1.8" fill="{CREAM}" opacity="0.9">xizhilanre</text>
<line x1="60" y1="54" x2="176" y2="54" stroke="{AMBER}" stroke-opacity="0.55"/>
<text x="{W-60}" y="42" text-anchor="end" font-family="{FONT}" font-size="13" letter-spacing="0.8" fill="{MUTED}">2026 · 持续寻找新可能</text>
</svg>'''

files = {"hero.svg": hero(), "roadmap.svg": roadmap(), "heatmap.svg": heatmap(),
         "ziwei.svg": ziwei(), "footer.svg": footer()}
for name, content in files.items():
    p = os.path.join(OUT, name)
    open(p, "w", encoding="utf-8").write(content)
    print(f"{name:14s} {len(content.encode('utf-8')):>8,d} bytes")
print(f"data: contribs={total_contribs} commits={commits} prs={prs} issues={issues} repos={repo_total} stars={stars}")
