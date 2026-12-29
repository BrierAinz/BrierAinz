#!/usr/bin/env python3
"""Generate the retro dark-fantasy pixel SVG assets for the BrierAinz profile README.

All art is original and procedural: a 5x7 pixel font, Elder Futhark-inspired runes,
a world-tree silhouette, stars, embers and a small lantern-bearer sprite.
Usage: python3 gen.py OUTDIR
"""
import math
import os
import random
import sys

OUT = sys.argv[1] if len(sys.argv) > 1 else "out/assets"
os.makedirs(OUT, exist_ok=True)

# Palette: BrierAinz tokens + two dark-fantasy extensions (ember, night violet)
VOID = "#05080D"
SLATE = "#0A1119"
PANEL = "#0E1620"
FROST = "#8FD8E8"
MFROST = "#6FAFC1"
GOLD = "#D5B96D"
EMBER = "#C2413A"
NIGHT = "#140E24"
BONE = "#F3F6F8"
ASH = "#A8B7C2"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, 'Liberation Mono', 'Courier New', monospace"

# ---------------------------------------------------------------- pixel font 5x7
F = {
    "A": ["01110", "10001", "10001", "11111", "10001", "10001", "10001"],
    "B": ["11110", "10001", "10001", "11110", "10001", "10001", "11110"],
    "C": ["01111", "10000", "10000", "10000", "10000", "10000", "01111"],
    "D": ["11110", "10001", "10001", "10001", "10001", "10001", "11110"],
    "E": ["11111", "10000", "10000", "11110", "10000", "10000", "11111"],
    "F": ["11111", "10000", "10000", "11110", "10000", "10000", "10000"],
    "G": ["01111", "10000", "10000", "10011", "10001", "10001", "01111"],
    "H": ["10001", "10001", "10001", "11111", "10001", "10001", "10001"],
    "I": ["11111", "00100", "00100", "00100", "00100", "00100", "11111"],
    "J": ["00111", "00010", "00010", "00010", "00010", "10010", "01100"],
    "K": ["10001", "10010", "10100", "11000", "10100", "10010", "10001"],
    "L": ["10000", "10000", "10000", "10000", "10000", "10000", "11111"],
    "M": ["10001", "11011", "10101", "10101", "10001", "10001", "10001"],
    "N": ["10001", "11001", "10101", "10011", "10001", "10001", "10001"],
    "O": ["01110", "10001", "10001", "10001", "10001", "10001", "01110"],
    "Ö": ["01010", "00000", "01110", "10001", "10001", "10001", "10001", "10001", "01110"],
    "P": ["11110", "10001", "10001", "11110", "10000", "10000", "10000"],
    "Q": ["01110", "10001", "10001", "10001", "10101", "10010", "01101"],
    "R": ["11110", "10001", "10001", "11110", "10100", "10010", "10001"],
    "S": ["01111", "10000", "10000", "01110", "00001", "00001", "11110"],
    "T": ["11111", "00100", "00100", "00100", "00100", "00100", "00100"],
    "U": ["10001", "10001", "10001", "10001", "10001", "10001", "01110"],
    "V": ["10001", "10001", "10001", "10001", "10001", "01010", "00100"],
    "W": ["10001", "10001", "10001", "10101", "10101", "10101", "01010"],
    "X": ["10001", "10001", "01010", "00100", "01010", "10001", "10001"],
    "Y": ["10001", "10001", "01010", "00100", "00100", "00100", "00100"],
    "Z": ["11111", "00001", "00010", "00100", "01000", "10000", "11111"],
    "0": ["01110", "10011", "10101", "10101", "10101", "11001", "01110"],
    "1": ["00100", "01100", "00100", "00100", "00100", "00100", "01110"],
    "2": ["01110", "10001", "00001", "00110", "01000", "10000", "11111"],
    "3": ["11110", "00001", "00001", "01110", "00001", "00001", "11110"],
    "4": ["00010", "00110", "01010", "10010", "11111", "00010", "00010"],
    "5": ["11111", "10000", "11110", "00001", "00001", "10001", "01110"],
    "6": ["00110", "01000", "10000", "11110", "10001", "10001", "01110"],
    "7": ["11111", "00001", "00010", "00100", "01000", "01000", "01000"],
    "8": ["01110", "10001", "10001", "01110", "10001", "10001", "01110"],
    "9": ["01110", "10001", "10001", "01111", "00001", "00010", "01100"],
    " ": ["00000"] * 7,
    ".": ["00000", "00000", "00000", "00000", "00000", "01100", "01100"],
    "·": ["00000", "00000", "00000", "00100", "00000", "00000", "00000"],
    "-": ["00000", "00000", "00000", "11111", "00000", "00000", "00000"],
    "/": ["00001", "00010", "00010", "00100", "01000", "01000", "10000"],
    ">": ["01000", "00100", "00010", "00001", "00010", "00100", "01000"],
    ":": ["00000", "01100", "01100", "00000", "01100", "01100", "00000"],
    "+": ["00000", "00100", "00100", "11111", "00100", "00100", "00000"],
    "&": ["01100", "10010", "10100", "01000", "10101", "10010", "01101"],
}

# Runes drawn as original 5x7 pixel glyphs (Elder Futhark letterforms are public domain)
RUNES = [
    ["10100", "10100", "11000", "10110", "11000", "10000", "10000"],  # fehu
    ["11100", "10010", "10010", "10001", "10001", "10001", "10001"],  # uruz
    ["10000", "11000", "10100", "10010", "10100", "11000", "10000"],  # thurisaz
    ["10100", "11010", "10101", "10010", "10100", "10000", "10000"],  # ansuz
    ["11100", "10010", "10010", "11100", "10100", "10010", "10001"],  # raidho
    ["00010", "00100", "01000", "10000", "01000", "00100", "00010"],  # kenaz
    ["10001", "01010", "00100", "00100", "01010", "10001", "00000"],  # gebo
    ["11100", "10010", "11100", "10000", "10000", "10000", "10000"],  # wunjo
    ["10001", "11011", "10101", "10101", "11011", "10001", "00000"],  # dagaz
    ["00100", "01110", "10101", "00100", "00100", "00100", "00100"],  # algiz
    ["00100", "01010", "10001", "01010", "00100", "01010", "10001"],  # othala-ish
]


def text_cells(s):
    """Return list of (col,row) pixels for string s, 6 columns per glyph."""
    out = []
    for i, ch in enumerate(s.upper()):
        g = F.get(ch, F[" "])
        off = 7 - len(g)  # tall glyphs (accented) rise above the cap line
        for r, row in enumerate(g):
            for c, v in enumerate(row):
                if v == "1":
                    out.append((i * 6 + c, r + off))
    return out


def text_width(s, px):
    return (len(s) * 6 - 1) * px


def ptext(s, x, y, px, fill, cls="", extra=""):
    """Pixel text as a single path (crisp, small)."""
    d = "".join(f"M{x + c * px} {y + r * px}h{px}v{px}h-{px}z" for c, r in text_cells(s))
    c = f' class="{cls}"' if cls else ""
    return f'<path{c} fill="{fill}" d="{d}" {extra}/>'


def glyph_path(g, x, y, px):
    return "".join(
        f"M{x + c * px} {y + r * px}h{px}v{px}h-{px}z"
        for r, row in enumerate(g)
        for c, v in enumerate(row)
        if v == "1"
    )


def svg(w, h, body, style, title, desc):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
        f'role="img" aria-labelledby="t d" shape-rendering="crispEdges">\n'
        f"<title id=\"t\">{title}</title><desc id=\"d\">{desc}</desc>\n"
        f"<style>{style}</style>\n{body}\n</svg>\n"
    )


def write(name, data):
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as fh:
        fh.write(data)
    print(name, len(data), "bytes")


SCAN = (
    '<pattern id="scan" width="4" height="4" patternUnits="userSpaceOnUse">'
    f'<rect width="4" height="2" fill="{VOID}" opacity=".28"/></pattern>'
)

COMMON_CSS = """
@media (prefers-reduced-motion: reduce){*{animation:none!important}}
.tw{animation:tw 3.2s steps(2) infinite}
@keyframes tw{0%,100%{opacity:.25}50%{opacity:1}}
.flick{animation:flick 6s infinite}
@keyframes flick{0%,94%,100%{opacity:1}95%{opacity:.82}96%{opacity:1}97%{opacity:.9}}
"""


def frame(w, h, color, inset=6, px=4):
    """Stepped pixel frame with notched corners."""
    s = px
    i = inset
    d = (
        f"M{i + 2 * s} {i}H{w - i - 2 * s}v{s}h{s}v{s}h{s}V{h - i - 2 * s}h-{s}v{s}h-{s}v{s}"
        f"H{i + 2 * s}v-{s}h-{s}v-{s}h-{s}V{i + 2 * s}h{s}v-{s}h{s}z"
    )
    return f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{s}"/>'


# ---------------------------------------------------------------- HERO
def hero():
    W, H = 1200, 400
    rnd = random.Random(7)
    b = []
    b.append(
        f'<defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">'
        f'<stop offset="0" stop-color="{VOID}"/><stop offset=".62" stop-color="{NIGHT}"/>'
        f'<stop offset="1" stop-color="{SLATE}"/></linearGradient>'
        f'<radialGradient id="mglow" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="{GOLD}" stop-opacity=".35"/>'
        f'<stop offset="1" stop-color="{GOLD}" stop-opacity="0"/></radialGradient>'
        f'<radialGradient id="tglow" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="{FROST}" stop-opacity=".22"/>'
        f'<stop offset="1" stop-color="{FROST}" stop-opacity="0"/></radialGradient>{SCAN}</defs>'
    )
    b.append(f'<rect width="{W}" height="{H}" fill="url(#sky)"/>')
    # stars
    for _ in range(90):
        x, y = rnd.randrange(12, W - 12, 4), rnd.randrange(12, 250, 4)
        s = rnd.choice([2, 2, 2, 4])
        col = rnd.choice([BONE, BONE, FROST, GOLD])
        dl = rnd.random() * 3.2
        b.append(f'<rect class="tw" style="animation-delay:-{dl:.2f}s" x="{x}" y="{y}" width="{s}" height="{s}" fill="{col}"/>')
    # moon (pixel disc) top-left area behind title
    mx, my, mr, mp = 1035, 86, 9, 6
    b.append(f'<circle cx="{mx}" cy="{my}" r="120" fill="url(#mglow)"/>')
    cells = []
    for cy in range(-mr, mr + 1):
        for cx in range(-mr, mr + 1):
            if cx * cx + cy * cy <= mr * mr:
                cells.append((cx, cy))
    moon = "".join(f"M{mx + cx * mp} {my + cy * mp}h{mp}v{mp}h-{mp}z" for cx, cy in cells)
    b.append(f'<path d="{moon}" fill="#E9DDB4"/>')
    crat = [(-3, -2), (-2, -2), (2, 3), (3, 3), (3, 2), (-4, 4), (4, -4), (0, 1)]
    b.append('<path d="' + "".join(f"M{mx + cx * mp} {my + cy * mp}h{mp}v{mp}h-{mp}z" for cx, cy in crat) + '" fill="#C9B98A"/>')
    # world tree on a pixel grid (right side)
    tp = 6
    ox, oy = 840, 330  # trunk base
    grid = set()

    def line(x0, y0, x1, y1, w=1):
        n = max(abs(x1 - x0), abs(y1 - y0)) or 1
        for i in range(n + 1):
            x = round(x0 + (x1 - x0) * i / n)
            y = round(y0 + (y1 - y0) * i / n)
            for dx in range(-(w // 2), w - w // 2):
                grid.add((x + dx, y))

    tips = []

    def branch(x, y, ang, ln, w, depth):
        x1 = x + math.cos(ang) * ln
        y1 = y - math.sin(ang) * ln
        line(round(x), round(y), round(x1), round(y1), max(1, w))
        if depth == 0:
            tips.append((round(x1), round(y1)))
            return
        branch(x1, y1, ang + 0.42 + rnd.uniform(-.1, .1), ln * 0.72, w - 1, depth - 1)
        branch(x1, y1, ang - 0.46 + rnd.uniform(-.1, .1), ln * 0.7, w - 1, depth - 1)

    branch(0, 0, math.pi / 2, 14, 5, 5)
    # roots
    for a, ln in [(-0.25, 12), (-2.9, 12), (-0.8, 8), (-2.35, 8)]:
        line(0, 0, round(math.cos(a) * ln), round(-math.sin(a) * ln), 2)
    canopy = set()
    for tx, ty in tips:
        for _ in range(22):
            canopy.add((tx + rnd.randint(-3, 3), ty + rnd.randint(-3, 2)))
    b.append(f'<circle cx="{ox}" cy="{oy - 110}" r="170" fill="url(#tglow)"/>')
    b.append('<path d="' + "".join(f"M{ox + x * tp} {oy + y * tp}h{tp}v{tp}h-{tp}z" for x, y in canopy) + f'" fill="#1C2A3A"/>')
    b.append('<path d="' + "".join(f"M{ox + x * tp} {oy + y * tp}h{tp}v{tp}h-{tp}z" for x, y in grid) + f'" fill="#0B121B"/>')
    # rim light on trunk (right edge pixels)
    rim = [(x, y) for (x, y) in grid if (x + 1, y) not in grid and y > -40]
    b.append('<path d="' + "".join(f"M{ox + x * tp} {oy + y * tp}h{tp}v{tp}h-{tp}z" for x, y in rim) + f'" fill="{MFROST}" opacity=".55"/>')
    # nine realm nodes pulsing on chosen tips
    rnd.shuffle(tips)
    for i, (tx, ty) in enumerate(tips[:9]):
        col = GOLD if i % 3 == 0 else FROST
        b.append(
            f'<rect class="node" style="animation-delay:{i * .45:.2f}s" x="{ox + tx * tp}" y="{oy + ty * tp}" '
            f'width="{tp}" height="{tp}" fill="{col}"/>'
        )
    # ground silhouette (stepped hills)
    gy = []
    h = 0
    pts = f"M0 {H}"
    for x in range(0, W + 8, 8):
        h += rnd.choice([-4, 0, 0, 4])
        h = max(-28, min(10, h))
        pts += f"V{oy + 6 + h}H{x + 8}"
    pts += f"V{H}z"
    b.append(f'<path d="{pts}" fill="{VOID}"/>')
    # embers
    for i in range(22):
        x = rnd.randrange(40, W - 40, 4)
        y = rnd.randrange(300, 390, 4)
        col = rnd.choice([EMBER, EMBER, GOLD])
        dur = rnd.uniform(5, 9)
        dl = rnd.uniform(0, 9)
        b.append(
            f'<rect class="em" style="animation-duration:{dur:.1f}s;animation-delay:-{dl:.1f}s" '
            f'x="{x}" y="{y}" width="4" height="4" fill="{col}"/>'
        )
    # title block
    tx, ty, px = 64, 92, 9
    title = "BRIERAINZ"
    b.append('<g class="flick">')
    b.append(ptext(title, tx + px, ty + px, px, EMBER, extra='opacity=".85"'))
    b.append(ptext(title, tx, ty, px, GOLD))
    b.append("</g>")
    b.append(ptext("AI AGENT ENGINEER", tx, ty + 7 * px + 34, 4, FROST))
    b.append(ptext("LOCAL-FIRST AGENTS · SIGNED APPROVALS · AUDITABLE STATE", tx, ty + 7 * px + 84, 2, ASH))
    b.append(ptext("RUST · PYTHON · MCP · TEXTUAL · BLENDER · AFTER EFFECTS", tx, ty + 7 * px + 108, 2, MFROST))
    b.append(ptext("CDMX / REMOTE", tx, ty + 7 * px + 132, 2, GOLD))
    # blinking cursor after AI AGENT ENGINEER
    cx = tx + text_width("AI AGENT ENGINEER", 4) + 12
    b.append(f'<rect class="cur" x="{cx}" y="{ty + 7 * px + 34}" width="16" height="28" fill="{FROST}"/>')
    b.append(ptext("PRESS START", tx, 352, 2, BONE, cls="cur"))
    b.append(f'<rect width="{W}" height="{H}" fill="url(#scan)"/>')
    b.append(frame(W, H, GOLD, inset=6, px=4))
    b.append(frame(W, H, EMBER, inset=16, px=2).replace('stroke-width="2"', 'stroke-width="2" opacity=".55"'))
    css = COMMON_CSS + """
.node{animation:node 4s steps(4) infinite}
@keyframes node{0%,100%{opacity:.35}40%{opacity:1}}
.em{animation-name:em;animation-iteration-count:infinite;animation-timing-function:steps(24)}
@keyframes em{0%{transform:translateY(0);opacity:0}15%{opacity:1}100%{transform:translateY(-190px);opacity:0}}
.cur{animation:cur 1.1s steps(1) infinite}
@keyframes cur{0%,50%{opacity:1}51%,100%{opacity:0}}
"""
    write("hero.svg", svg(W, H, "\n".join(b), css, "BrierAinz - AI agent engineer",
                          "Animated pixel-art banner: night sky, moon, a world tree with nine glowing realm nodes, rising embers and the title BrierAinz, AI agent engineer."))


# ---------------------------------------------------------------- TERMINAL TYPING
def terminal():
    W, H = 1200, 96
    phrases = [
        "building local-first AI agents that ask before they act",
        "vor commander: rust MCP gateway, signed approvals, hash-chained audit",
        "lilith cli: terminal AI workspace, textual IDE, durable missions, memory",
        "7 years of animation, 3D and VTuber art, now shipping agent tooling",
    ]
    fs, cw = 20, 12.0  # font-size, forced char advance
    prompt = "ainz@yggdrasil:~$ "
    px0 = 40
    tx0 = px0 + len(prompt) * cw
    T = 6.0 * len(phrases)
    b = [f"<defs>{SCAN}</defs>", f'<rect width="{W}" height="{H}" fill="{PANEL}"/>']
    # title bar dots
    for i, c in enumerate([EMBER, GOLD, MFROST]):
        b.append(f'<rect x="{24 + i * 16}" y="14" width="8" height="8" fill="{c}"/>')
    b.append(ptext("SEIDR TERMINAL", 84, 14, 1 if False else 1, ASH) if False else "")
    b.append(f'<text x="80" y="22" font-family="{MONO}" font-size="11" fill="{ASH}" letter-spacing="2">SEIDR // TTY0</text>')
    b.append(f'<text x="{px0}" y="66" font-family="{MONO}" font-size="{fs}" fill="{FROST}" '
             f'textLength="{len(prompt) * cw - cw}" lengthAdjust="spacingAndGlyphs">{prompt.strip()}</text>')
    css = COMMON_CSS
    for i, p in enumerate(phrases):
        n = len(p)
        w = n * cw
        t0 = i * 6.0
        pct = lambda s: f"{(t0 + s) / T * 100:.3f}%"
        css += (
            f".g{i}{{opacity:0;animation:g{i} {T}s infinite}}"
            f"@keyframes g{i}{{0%,{pct(0)}{{opacity:0}}{pct(0.01)},{pct(5.8)}{{opacity:1}}{pct(5.81)},100%{{opacity:0}}}}"
            f".c{i}{{animation:c{i} {T}s infinite}}"
            f"@keyframes c{i}{{0%,{pct(0)}{{transform:translateX(0);animation-timing-function:steps({n},end)}}"
            f"{pct(2.6)},{pct(4.7)}{{transform:translateX({w}px);animation-timing-function:steps({n},end)}}"
            f"{pct(5.6)},100%{{transform:translateX(0)}}}}"
        )
        b.append(f'<g class="g{i}">')
        b.append(f'<text x="{tx0}" y="66" font-family="{MONO}" font-size="{fs}" fill="{BONE}" '
                 f'textLength="{w}" lengthAdjust="spacingAndGlyphs">{p}</text>')
        b.append(f'<g class="c{i}"><rect x="{tx0}" y="40" width="{W}" height="36" fill="{PANEL}"/>'
                 f'<rect class="blink" x="{tx0 + 1}" y="48" width="{cw - 2}" height="24" fill="{GOLD}"/></g>')
        b.append("</g>")
    css += ".blink{animation:bl 1s steps(1) infinite}@keyframes bl{0%,50%{opacity:1}51%,100%{opacity:.15}}"
    b.append(f'<rect width="{W}" height="{H}" fill="url(#scan)"/>')
    b.append(frame(W, H, MFROST, inset=3, px=3))
    write("terminal.svg", svg(W, H, "\n".join(b), css, "Terminal",
                              "Animated terminal typing what BrierAinz builds: local-first AI agents, Vor Commander, Lilith CLI, and a background in animation and 3D."))


# ---------------------------------------------------------------- RUNE DIVIDER
def divider():
    W, H, px = 1200, 44, 3
    n = len(RUNES)
    gap = 20
    total = n * 5 * px + (n - 1) * gap
    x0 = (W - total) // 2
    b = []
    b.append(f'<path d="M24 22H{x0 - 24}M{x0 + total + 24} 22H{W - 24}" stroke="{GOLD}" stroke-width="2" stroke-dasharray="6 6" opacity=".5"/>')
    b.append(f'<rect x="{x0 - 18}" y="19" width="6" height="6" fill="{EMBER}"/><rect x="{x0 + total + 12}" y="19" width="6" height="6" fill="{EMBER}"/>')
    for i, g in enumerate(RUNES):
        x = x0 + i * (5 * px + gap)
        b.append(f'<path class="ru" style="animation-delay:{i * .22:.2f}s" fill="{FROST}" d="{glyph_path(g, x, 12, px)}"/>')
    css = COMMON_CSS + ".ru{opacity:.3;animation:ru 3.6s steps(3) infinite}@keyframes ru{0%,100%{opacity:.3;fill:#6FAFC1}20%{opacity:1;fill:#D5B96D}}"
    write("divider.svg", svg(W, H, "\n".join(b), css, "Rune divider", "A row of pixel runes that light up in a wave."))


# ---------------------------------------------------------------- QUEST CARDS
SHIELD = ["11111111111", "11011011011", "11101010111", "11110001111", "11111011111", "11111011111",
          "01111011110", "00111011100", "00011111000", "00001110000", "00000100000"]
MOONEYE = ["00011111000", "00111000000", "01110000000", "01100000000", "11100000100", "11100001110",
           "11100000100", "01100000000", "01110000000", "00111000000", "00011111000"]


def card(fname, kind, title, tags, bullets, foot, icon, accent):
    W, H = 580, 250
    b = [f"<defs>{SCAN}</defs>", f'<rect width="{W}" height="{H}" fill="{PANEL}"/>']
    b.append(f'<rect x="12" y="12" width="{W - 24}" height="34" fill="{SLATE}"/>')
    b.append(ptext(kind, 28, 22, 2, EMBER))
    b.append(ptext("SELECT", W - 28 - text_width("SELECT", 2) - 16, 22, 2, ASH, cls="sel"))
    b.append(f'<path class="sel" d="M{W - 36} 22h4v4h4v4h-4v4h-4z" fill="{GOLD}"/>')
    b.append(ptext(title, 28, 64, 4, GOLD))
    b.append(ptext(tags, 28, 104, 2, accent))
    y = 140
    for line in bullets:
        b.append(f'<rect x="30" y="{y - 9}" width="6" height="6" fill="{accent}"/>')
        b.append(f'<text x="46" y="{y}" font-family="{MONO}" font-size="14" fill="{BONE}">{line}</text>')
        y += 24
    b.append(f'<text x="28" y="{H - 20}" font-family="{MONO}" font-size="12" fill="{ASH}" letter-spacing="1">{foot}</text>')
    ip = 7
    ix, iy = W - 28 - 11 * ip, 58
    b.append(f'<g class="float"><path d="{glyph_path(icon, ix, iy, ip)}" fill="{accent}" opacity=".9"/></g>')
    b.append(f'<rect width="{W}" height="{H}" fill="url(#scan)"/>')
    b.append(f'<g class="pulse">{frame(W, H, accent, inset=3, px=3)}</g>')
    css = COMMON_CSS + (
        ".float{animation:fl 3s steps(3) infinite}@keyframes fl{0%,100%{transform:translateY(0)}50%{transform:translateY(-6px)}}"
        ".pulse{animation:pu 2.8s steps(2) infinite}@keyframes pu{0%,100%{opacity:.55}50%{opacity:1}}"
        ".sel{animation:se 1.4s steps(1) infinite}@keyframes se{0%,60%{opacity:1}61%,100%{opacity:.2}}"
    )
    write(fname, svg(W, H, "\n".join(b), css, title, f"{title}: {tags}. " + " ".join(bullets)))


# ---------------------------------------------------------------- REALM MAP
def realms():
    W, H = 1200, 300
    names = [
        ("ASGARD", "CORE / LILITH"), ("VANAHEIM", "AGENTS"), ("ALFHEIM", "INTERFACES"),
        ("MIDGARD", "TOOLS"), ("MUSPELHEIM", "FORGE"), ("NIFLHEIM", "ASSETS / MODELS"),
        ("SVARTALFHEIM", "DOCS / KNOWLEDGE"), ("JOTUNHEIM", "LARGE PROJECTS"), ("HELHEIM", "ARCHIVE"),
    ]
    b = [f"<defs>{SCAN}</defs>", f'<rect width="{W}" height="{H}" fill="{SLATE}"/>']
    cx = W // 2
    b.append(f'<rect x="{cx - 6}" y="40" width="12" height="220" fill="#16222F"/>')
    b.append(ptext("YGGDRASIL", cx - text_width("YGGDRASIL", 3) // 2, 18, 3, GOLD))
    b.append(ptext("NINE REALMS · CLEAR BOUNDARIES · LOCAL-FIRST", cx - text_width("NINE REALMS · CLEAR BOUNDARIES · LOCAL-FIRST", 2) // 2, 270, 2, ASH))
    rows = [(70, [0]), (125, [1, 2]), (180, [3, 4, 5, 6]), (235, [7, 8])]
    rows = [(62, [0, 1, 2]), (132, [3, 4, 5]), (202, [6, 7, 8])]
    for y, idx in rows:
        b.append(f'<path class="ln" d="M{cx - 380} {y + 22}H{cx + 380}" stroke="{MFROST}" stroke-width="2" stroke-dasharray="4 4"/>')
    k = 0
    for y, idx in rows:
        xs = [cx - 380, cx, cx + 380]
        for j, ni in enumerate(idx):
            x = xs[j]
            nm, role = names[ni]
            bw = max(text_width(nm, 2), text_width(role, 1) if False else 0) + 40
            bw = 220
            b.append(f'<rect x="{x - bw // 2}" y="{y}" width="{bw}" height="44" fill="{PANEL}" stroke="#1F3242" stroke-width="2"/>')
            b.append(f'<rect class="nd" style="animation-delay:{k * .3:.1f}s" x="{x - bw // 2 + 10}" y="{y + 18}" width="8" height="8" fill="{GOLD if ni in (0, 4) else FROST}"/>')
            b.append(ptext(nm, x - bw // 2 + 28, y + 9, 2, BONE))
            b.append(f'<text x="{x - bw // 2 + 28}" y="{y + 37}" font-family="{MONO}" font-size="11" fill="{ASH}" letter-spacing="1">{role}</text>')
            k += 1
    b.append(f'<rect width="{W}" height="{H}" fill="url(#scan)"/>')
    b.append(frame(W, H, "#1F3242", inset=3, px=3))
    css = COMMON_CSS + (
        ".nd{animation:nd 2.7s steps(2) infinite}@keyframes nd{0%,100%{opacity:.35}50%{opacity:1}}"
        ".ln{animation:ln 2.7s steps(2) infinite}@keyframes ln{0%,100%{opacity:.25}50%{opacity:.8}}"
    )
    write("realms.svg", svg(W, H, "\n".join(b), css, "Yggdrasil realms",
                            "Map of the nine Yggdrasil realms that organise BrierAinz systems: core, agents, interfaces, tools, forge, assets, docs, large projects and archive."))


# ---------------------------------------------------------------- FOOTER WALKER
WALK = [
    ["0001110000", "0011111000", "0011011000", "0001110000", "0011111101", "0111111111",
     "0011111001", "0011111000", "0010001000", "0110001100"],
    ["0001110000", "0011111000", "0011011000", "0001110000", "0011111101", "0111111111",
     "0011111001", "0011111000", "0001010000", "0001101000"],
]


def footer():
    W, H = 1200, 120
    b = [f"<defs>{SCAN}</defs>", f'<rect width="{W}" height="{H}" fill="{VOID}"/>']
    rnd = random.Random(3)
    for _ in range(40):
        x, y = rnd.randrange(8, W - 8, 4), rnd.randrange(8, 70, 4)
        b.append(f'<rect class="tw" style="animation-delay:-{rnd.random() * 3:.2f}s" x="{x}" y="{y}" width="2" height="2" fill="{BONE}"/>')
    b.append(f'<rect x="0" y="96" width="{W}" height="24" fill="{SLATE}"/>')
    msg = "ROOTS BEFORE BRANCHES · SYSTEMS BEFORE SPECTACLE"
    b.append(ptext(msg, (W - text_width(msg, 2)) // 2, 36, 2, GOLD))
    p = 4
    b.append('<g class="walk">')
    for i, fr in enumerate(WALK):
        b.append(f'<path class="f{i}" d="{glyph_path(fr, 0, 56, p)}" fill="{ASH}"/>')
    # lantern glow
    b.append(f'<rect class="lan" x="{9 * p + 2}" y="{56 + 6 * p}" width="6" height="6" fill="{GOLD}"/>')
    b.append(f'<circle class="lan" cx="{9 * p + 5}" cy="{56 + 6 * p + 3}" r="16" fill="{GOLD}" opacity=".18"/>')
    b.append("</g>")
    b.append(f'<rect width="{W}" height="{H}" fill="url(#scan)"/>')
    css = COMMON_CSS + (
        ".walk{animation:wk 22s steps(300) infinite}@keyframes wk{0%{transform:translateX(-60px)}100%{transform:translateX(1240px)}}"
        ".f0{animation:fa .5s steps(1) infinite}.f1{animation:fb .5s steps(1) infinite}"
        "@keyframes fa{0%,49%{opacity:1}50%,100%{opacity:0}}@keyframes fb{0%,49%{opacity:0}50%,100%{opacity:1}}"
        ".lan{animation:la 1.3s steps(2) infinite}@keyframes la{0%,100%{opacity:.9}50%{opacity:.5}}"
    )
    write("footer.svg", svg(W, H, "\n".join(b), css, "Roots before branches",
                            "A small hooded lantern-bearer walks across a starry pixel night under the motto Roots before branches, systems before spectacle."))


hero()
terminal()
divider()
card("quest-vor.svg", "QUEST I · FLAGSHIP", "VÖR COMMANDER", "RUST · MCP GATEWAY · WINDOWS",
     ["Ed25519 one-shot approvals for writes and terminal",
      "hash-chained audit log: SQLite + JSONL mirror",
      "outbound mTLS tunnel, no inbound ports",
      "rooted folders, reparse points rejected"],
     "MPL-2.0  ·  v0.1.0-beta.4  ·  PRIVATE PILOT", SHIELD, FROST)
card("quest-lilith.svg", "QUEST II · ACTIVE", "LILITH CLI", "PYTHON · TEXTUAL TUI · AGENTS",
     ["agent REPL + TUI IDE: LSP, git, diff preview",
      "capability-scoped tools, fail-closed review",
      "vector memory and durable delegation",
      "multi-agent missions with operator gates"],
     "MIT  ·  PYTHON 3.11+  ·  v4.6.0", MOONEYE, GOLD)
realms()
footer()
