#!/usr/bin/env python3
"""Draw the profile README's images in the style of devpatel122003.com.

The site is a pixel desktop ("DEV-OS"): a blue desktop, folder icons, window
title bars like C:\\DEV\\PROJECTS, an amber sticky note and a taskbar. This
script redraws those pieces as SVG files in ../assets, using the site's own
colors, its two fonts (Pixelify Sans and VT323, both SIL OFL 1.1, embedded
unmodified) and the pixel icons copied from the site's pixel-icons.tsx.

GitHub shows README images with <img>, which cannot load web fonts, so each
SVG embeds the fonts it uses. Animations stop for visitors who ask for
reduced motion.

Run:  python3 tools/make_svgs.py      (needs: pip install fonttools brotli)
"""

import base64
import html
import re
from pathlib import Path

from fontTools.ttLib import TTFont

ROOT = Path(__file__).resolve().parent.parent
FONTS = ROOT / "tools" / "fonts"
OUT = ROOT / "assets"

# ---- the site's palette (app/globals.css and pixel-icons.tsx) ---------------
DEEP, BG, PANEL, PANEL2, LINE = "#040b1c", "#071430", "#0c1d40", "#12284f", "#24467e"
INK, TEXT, MUTED = "#020814", "#e6f2ff", "#8fa8cf"
BLUE, BLUE_LT, BLUE_DK, ICE, AMBER = "#4cc9ff", "#9ae6ff", "#2a7bb0", "#cfe4ff", "#ffc56b"
MINT = "#6ef2b1"
NOTE, NOTE_INK = "#ffe08a", "#2a2410"
DESK_HI, DESK_LO = "#4487e6", "#1d4fae"

PALETTE = {
    "k": "#030a1c", "p": "#4cc9ff", "P": "#9ae6ff", "d": "#2a7bb0", "m": "#6ef2b1",
    "M": "#2f8f69", "w": "#efe6ff", "g": "#8fa8cf", "l": "#cfe4ff", "v": "#26457d", "a": "#ffc56b",
}

# ---- fonts --------------------------------------------------------------------
FONT_FILES = {
    "px": ("Pixelify Sans", 400, "pixelify-sans-latin-400-normal.woff2"),
    "pxb": ("Pixelify Sans", 700, "pixelify-sans-latin-700-normal.woff2"),
    "vt": ("VT323", 400, "vt323-latin-400-normal.woff2"),
}
_metrics = {}


def advance(key, text, size):
    """Width of text in px, from the font's own advance widths."""
    if key not in _metrics:
        f = TTFont(FONTS / FONT_FILES[key][2])
        _metrics[key] = (f.getBestCmap(), f["hmtx"].metrics, f["head"].unitsPerEm)
    cmap, hmtx, upem = _metrics[key]
    units = 0
    for ch in text:
        g = cmap.get(ord(ch)) or cmap.get(ord("?"))
        units += hmtx[g][0]
    return units * size / upem


def wrap(key, text, size, width):
    lines, cur = [], ""
    for word in text.split():
        trial = f"{cur} {word}".strip()
        if advance(key, trial, size) <= width or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def font_css(keys):
    rules = []
    for key in keys:
        family, weight, name = FONT_FILES[key]
        data = base64.b64encode((FONTS / name).read_bytes()).decode()
        rules.append(
            f"@font-face{{font-family:'{family}';font-weight:{weight};"
            f"src:url(data:font/woff2;base64,{data}) format('woff2');}}"
        )
    return "".join(rules)


FAM = {"px": "'Pixelify Sans',monospace", "pxb": "'Pixelify Sans',monospace", "vt": "VT323,monospace"}


def t(x, y, s, key="vt", size=20, fill=TEXT, anchor="start", extra=""):
    weight = ' font-weight="700"' if key == "pxb" else ""
    return (
        f'<text x="{x:.1f}" y="{y:.1f}" font-family="{FAM[key]}"{weight} font-size="{size}" '
        f'fill="{fill}" text-anchor="{anchor}" {extra}>{html.escape(s)}</text>'
    )


def shadow_text(x, y, s, key, size, fill, offset, shade=INK, anchor="start"):
    return t(x + offset, y + offset, s, key, size, shade, anchor) + t(x, y, s, key, size, fill, anchor)


def svg(w, h, label, body, fonts, css=""):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
        f'role="img" aria-label="{html.escape(label)}">'
        f"<title>{html.escape(label)}</title>"
        f"<style>{font_css(fonts)}{css}"
        "@media (prefers-reduced-motion:reduce){*{animation:none!important}}</style>"
        f"{body}</svg>"
    )


# ---- pixel icons from the site ------------------------------------------------
SRC = (ROOT / "tools" / "pixel-icons.source.tsx").read_text()


def icon_rows(name):
    m = re.search(rf"(?:const {name} =|\b{name}: )\s*\[(.*?)\]", SRC, re.S)
    if not m:
        raise SystemExit(f"icon {name} not found")
    return re.findall(r'"([^"]+)"', m.group(1))


def pixels(rows, x, y, scale):
    out = [f'<g shape-rendering="crispEdges" transform="translate({x},{y}) scale({scale})">']
    for ry, row in enumerate(rows):
        for rx, ch in enumerate(row):
            if ch != ".":
                out.append(f'<rect x="{rx}" y="{ry}" width="1" height="1" fill="{PALETTE[ch]}"/>')
    out.append("</g>")
    return "".join(out)


# ---- shared pieces ------------------------------------------------------------
def desktop_bg(w, h, pid="dots"):
    return (
        f'<defs><radialGradient id="desk" cx="50%" cy="38%" r="75%">'
        f'<stop offset="0" stop-color="{DESK_HI}"/><stop offset="1" stop-color="{DESK_LO}"/></radialGradient>'
        f'<pattern id="{pid}" width="16" height="16" patternUnits="userSpaceOnUse">'
        f'<rect x="7" y="7" width="2" height="2" fill="#ffffff" opacity="0.10"/></pattern></defs>'
        f'<rect width="{w}" height="{h}" fill="url(#desk)"/><rect width="{w}" height="{h}" fill="url(#{pid})"/>'
    )


def window_bar(x, y, w, title, h=36):
    """The site's window title bar: light-blue gradient, path title, - [] x buttons."""
    gid = f"bar{x}{y}{w}"
    parts = [
        f'<defs><linearGradient id="{gid}" x1="0" x2="1"><stop offset="0" stop-color="{BLUE}"/>'
        f'<stop offset="1" stop-color="{BLUE_DK}"/></linearGradient></defs>',
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="url(#{gid})"/>',
        t(x + 14, y + h / 2 + 6, title, "pxb", 16, INK),
    ]
    for i, glyph in enumerate(["×", "□", "_"]):
        bx = x + w - 34 - i * 30
        parts.append(f'<rect x="{bx}" y="{y + 7}" width="24" height="{h - 14}" fill="{BG}" stroke="{ICE}" stroke-width="1"/>')
        parts.append(t(bx + 12, y + h / 2 + 5, glyph, "vt", 18, TEXT, "middle"))
    return "".join(parts)


# ---- 1. hero: the DEV-OS desktop ---------------------------------------------
def hero():
    W, H = 880, 460
    b = [desktop_bg(W, H)]
    # top bar
    b.append(f'<rect width="{W}" height="34" fill="{BG}"/><rect y="34" width="{W}" height="2" fill="{BLUE}"/>')
    b.append(t(16, 23, "DEV PATEL", "pxb", 16, BLUE_LT))
    b.append(t(W - 16, 24, "C:\\DEV  ·  MS CS @ Northeastern '27", "vt", 20, MUTED, "end"))
    # title
    b.append(shadow_text(W / 2, 140, "DEV PATEL", "pxb", 76, "#ffffff", 5, anchor="middle"))
    sub = "software & applied AI engineer"
    b.append(t(W / 2, 182, sub, "vt", 26, ICE, "middle"))
    cx = W / 2 + advance("vt", sub, 26) / 2 + 6
    b.append(f'<rect class="cur" x="{cx:.1f}" y="164" width="11" height="22" fill="{BLUE_LT}"/>')
    # folders
    folder, term = icon_rows("FOLDER"), icon_rows("TERMINAL")
    names = ["about", "projects", "experience", "education", "contact", "resume", "terminal"]
    step, scale = 112, 4
    x0 = (W - step * len(names)) / 2 + (step - 16 * scale) / 2
    for i, name in enumerate(names):
        x = x0 + i * step
        b.append(pixels(term if name == "terminal" else folder, x, 214, scale))
        if name == "projects":
            b.append(f'<rect x="{x + 50}" y="214" width="24" height="22" fill="{AMBER}" stroke="{INK}" stroke-width="2"/>')
            b.append(t(x + 62, 231, "6", "pxb", 14, INK, "middle"))
        b.append(shadow_text(x + 32, 306, name, "px", 17, "#ffffff", 2, anchor="middle"))
    b.append(t(300, 372, "the folders open below  ↓", "vt", 22, ICE, "middle"))
    # sticky note
    b.append('<g transform="translate(588,338) rotate(2)">')
    b.append(f'<rect x="4" y="4" width="266" height="70" fill="{INK}" opacity="0.6"/>')
    b.append(f'<rect width="266" height="70" fill="{NOTE}" stroke="{INK}" stroke-width="2"/>')
    b.append(t(12, 22, "OPEN TO WORK", "pxb", 14, NOTE_INK))
    b.append(t(12, 43, "Full-time roles from June 2027", "vt", 19, NOTE_INK))
    b.append(t(12, 62, "Boston, MA · open to relocating", "vt", 19, NOTE_INK))
    b.append("</g>")
    # taskbar
    b.append(f'<rect y="{H - 34}" width="{W}" height="34" fill="{BG}"/><rect y="{H - 34}" width="{W}" height="1" fill="{LINE}"/>')
    b.append(f'<rect x="8" y="{H - 28}" width="70" height="22" fill="{BLUE}"/>')
    b.append(t(43, H - 12, "DEV-OS", "pxb", 13, INK, "middle"))
    b.append(t(W - 14, H - 11, "devpatel122003.com", "vt", 19, MUTED, "end"))
    css = ".cur{animation:blink 1.1s steps(1) infinite}@keyframes blink{50%{opacity:0}}"
    label = "Dev Patel: software and applied AI engineer. MS CS at Northeastern, graduating May 2027. Open to full-time roles from June 2027."
    return svg(W, H, label, "".join(b), ["px", "pxb", "vt"], css)


# ---- 2. section title bars ----------------------------------------------------
def section(title):
    W, H = 880, 40
    body = f'<rect width="{W}" height="{H}" fill="{PANEL}"/>' + window_bar(0, 2, W, title, 36)
    return svg(W, H, title, body, ["pxb", "vt"])


# ---- 3. project cards (the site's "featured" grid) ---------------------------
PROJECTS = [
    ("FlashKV", "2026", "C++20",
     "Key-value server with a write-ahead log, group commit and crash recovery.",
     "82.4k → 497k durable ops/s"),
    ("RelayQ", "2026", "Go · PostgreSQL",
     "Job queue that keeps all its state in PostgreSQL and recovers jobs from crashed workers.",
     "4,318 → 7,354 jobs/s at 32 workers"),
    ("RecallDB", "2026", "Python · FastAPI · pgvector",
     "Search across doc versions that answers only with quotes cited to a line range.",
     "text search 600 ms → 2.4 ms median"),
    ("AgentForge", "2026", "TypeScript · Playwright",
     "Replays recorded browser tasks after a page changes, and pauses when two controls match.",
     "640 of 800 changed pages, 0 unsafe"),
    ("RouteX", "2026", "Python · Flask",
     "Flight-route search lab: greedy, Dijkstra, A* and ALT, every answer checked against networkx.",
     "A* 491.6 vs Dijkstra 2,480.0 expanded"),
    ("VisionEdge", "2026", "Python · PyTorch · OpenCV",
     "CPU benchmark of eight visual anomaly detectors with thresholds fixed before testing.",
     "false rejections 100% → 2.5%"),
]


def card(name, year, stack, pitch, result):
    W, H = 430, 178
    b = [f'<rect width="{W}" height="{H}" fill="{PANEL}"/>',
         f'<rect x="1" y="1" width="{W - 2}" height="{H - 2}" fill="none" stroke="{LINE}" stroke-width="2"/>',
         f'<rect x="1" y="1" width="{W - 2}" height="4" fill="{BLUE}"/>']
    rows = icon_rows(name)
    scale = 48 // len(rows[0])
    b.append(pixels(rows, 18, 22, scale))
    b.append(t(82, 42, name, "pxb", 22, BLUE_LT))
    b.append(t(W - 16, 40, year, "vt", 20, MUTED, "end"))
    b.append(t(82, 64, stack, "vt", 19, MUTED))
    y = 98
    for line in wrap("px", pitch, 15, W - 36)[:3]:
        b.append(t(18, y, line, "px", 15, TEXT))
        y += 21
    b.append(f'<rect x="18" y="{H - 36}" width="{W - 36}" height="1" fill="{LINE}"/>')
    b.append(t(18, H - 13, "▸ " + result, "vt", 20, AMBER))
    return svg(W, H, f"{name}: {pitch} Result: {result}", "".join(b), ["px", "pxb", "vt"])


# Narrow version of each card for phones. The README swaps it in with
# <picture><source media="(max-width: 600px)">, so at half the screen width
# the text still renders at about 12-16 px instead of 6 px.
M_W = 220


def card_mobile_layout(name, stack, pitch, result):
    pitch_lines = wrap("px", pitch, 15, M_W - 24)
    result_lines = wrap("vt", "▸ " + result, 20, M_W - 24)
    stack_lines = wrap("vt", stack, 18, M_W - 24)
    return stack_lines, pitch_lines, result_lines


def card_mobile_height():
    tallest = 0
    for name, _year, stack, pitch, result in PROJECTS:
        st, pl, rl = card_mobile_layout(name, stack, pitch, result)
        tallest = max(tallest, 62 + 20 * len(st) + 10 + 20 * len(pl) + 14 + 20 * len(rl))
    return tallest + 12


def card_mobile(name, year, stack, pitch, result, H):
    W = M_W
    st, pl, rl = card_mobile_layout(name, stack, pitch, result)
    b = [f'<rect width="{W}" height="{H}" fill="{PANEL}"/>',
         f'<rect x="1" y="1" width="{W - 2}" height="{H - 2}" fill="none" stroke="{LINE}" stroke-width="2"/>',
         f'<rect x="1" y="1" width="{W - 2}" height="4" fill="{BLUE}"/>']
    rows = icon_rows(name)
    sc = max(2, 36 // len(rows[0]))
    b.append(pixels(rows, 12, 14, sc))
    b.append(t(12 + len(rows[0]) * sc + 8, 40, name, "pxb", 20, BLUE_LT))
    y = 70
    for line in st:
        b.append(t(12, y, line, "vt", 18, MUTED))
        y += 20
    y += 10
    for line in pl:
        b.append(t(12, y, line, "px", 15, TEXT))
        y += 20
    ry = H - 12 - 20 * (len(rl) - 1)
    b.append(f'<rect x="12" y="{ry - 24}" width="{W - 24}" height="1" fill="{LINE}"/>')
    for line in rl:
        b.append(t(12, ry, line, "vt", 20, AMBER))
        ry += 20
    return svg(W, H, f"{name}: {pitch} Result: {result}", "".join(b), ["px", "pxb", "vt"])


# ---- 4. how I work: the site's terminal ---------------------------------------
def terminal():
    W, H = 880, 270
    lines = [
        ("$", "cat how-i-work.txt"),
        ("1", "start from a question I can measure"),
        ("2", "build the smallest thing that answers it"),
        ("3", "commit the raw results and the script that produced them"),
        ("4", "write down what it doesn't do"),
    ]
    b = [f'<rect width="{W}" height="{H}" fill="{DEEP}"/>', window_bar(0, 0, W, "C:\\DEV\\TERMINAL", 36),
         f'<rect x="0" y="36" width="{W}" height="{H - 36}" fill="none" stroke="{LINE}" stroke-width="2"/>']
    y = 84
    for i, (mark, text) in enumerate(lines):
        cls = f'class="ln" style="animation-delay:{i * 0.7:.1f}s"'
        if mark == "$":
            b.append(f"<g {cls}>" + t(28, y, "dev@dev-os:~$", "vt", 26, MINT) + t(186, y, text, "vt", 26, TEXT) + "</g>")
        else:
            b.append(f"<g {cls}>" + t(52, y, mark, "vt", 26, AMBER) + t(86, y, text, "vt", 26, ICE) + "</g>")
        y += 34
    b.append(f'<g class="ln" style="animation-delay:{len(lines) * 0.7:.1f}s">' + t(28, y, "dev@dev-os:~$", "vt", 26, MINT)
             + f'<rect class="cur" x="190" y="{y - 20}" width="13" height="24" fill="{MINT}"/></g>')
    # Lines are visible by default; the animation only hides each one until its turn,
    # so a viewer that doesn't run SVG animations still shows the whole text.
    css = (".ln{animation:show .01s steps(1) both}@keyframes show{from{opacity:0}to{opacity:1}}"
           ".cur{animation:blink 1.1s steps(1) infinite}@keyframes blink{50%{opacity:0}}"
           "")
    label = ("How I work: 1. start from a question I can measure. 2. build the smallest thing that answers it. "
             "3. commit the raw results and the script that produced them. 4. write down what it doesn't do.")
    return svg(W, H, label, "".join(b), ["vt", "pxb"], css)


# ---- 5. skills window ---------------------------------------------------------
SKILLS = [
    ("languages", ["Python", "C++", "TypeScript", "Go", "SQL", "JavaScript", "Bash"]),
    ("backend", ["FastAPI", "Node.js", "PostgreSQL", "pgvector", "Redis", "MongoDB", "REST"]),
    ("applied AI", ["LangChain", "LLM agents", "PyTorch", "TensorRT", "ONNX Runtime", "OpenCV", "XGBoost"]),
    ("infra / test", ["AWS (S3, ECS)", "Docker", "GitHub Actions", "Linux", "Playwright", "Valgrind"]),
    ("frontend", ["React", "Next.js"]),
]


def skills():
    W = 880
    rows_y, b = 66, []
    for label, items in SKILLS:
        b.append(t(24, rows_y + 21, label, "px", 16, BLUE_LT))
        x = 170
        for it in items:
            w = advance("vt", it, 20) + 20
            if x + w > W - 20:
                rows_y += 38
                x = 170
            b.append(f'<rect x="{x:.1f}" y="{rows_y}" width="{w:.1f}" height="30" fill="{PANEL2}" stroke="{LINE}" stroke-width="2"/>')
            b.append(t(x + 10, rows_y + 21, it, "vt", 20, TEXT))
            x += w + 8
        rows_y += 44
    H = rows_y + 10
    head = [f'<rect width="{W}" height="{H}" fill="{PANEL}"/>', window_bar(0, 0, W, "C:\\DEV\\SKILLS", 36),
            f'<rect x="1" y="36" width="{W - 2}" height="{H - 37}" fill="none" stroke="{LINE}" stroke-width="2"/>']
    label = "Skills. " + " ".join(f"{l}: {', '.join(i)}." for l, i in SKILLS)
    return svg(W, H, label, "".join(head + b), ["px", "pxb", "vt"])


# ---- 6. footer taskbar --------------------------------------------------------
def footer():
    W, H = 880, 40
    b = [f'<rect width="{W}" height="{H}" fill="{BG}"/><rect width="{W}" height="2" fill="{BLUE}"/>',
         f'<rect x="8" y="10" width="70" height="22" fill="{BLUE}"/>', t(43, 26, "DEV-OS", "pxb", 13, INK, "middle"),
         t(92, 27, "thanks for stopping by · the full desktop lives at devpatel122003.com", "vt", 20, MUTED)]
    return svg(W, H, "Thanks for stopping by. The full desktop lives at devpatel122003.com.", "".join(b), ["pxb", "vt"])


def main():
    OUT.mkdir(exist_ok=True)
    files = {
        "hero.svg": hero(),
        "terminal.svg": terminal(),
        "skills.svg": skills(),
        "footer.svg": footer(),
    }
    for slug, title in [("about", "C:\\DEV\\ABOUT"), ("projects", "C:\\DEV\\PROJECTS"),
                        ("experience", "C:\\DEV\\EXPERIENCE"), ("contact", "C:\\DEV\\CONTACT"),
                        ("archive", "C:\\DEV\\PROJECTS\\ARCHIVE"), ("education", "C:\\DEV\\EDUCATION"),
                        ("papers", "C:\\DEV\\PAPERS")]:
        files[f"bar-{slug}.svg"] = section(title)
    for p in PROJECTS:
        files[f"card-{p[0].lower()}.svg"] = card(*p)
    mh = card_mobile_height()
    for p in PROJECTS:
        files[f"card-{p[0].lower()}-mobile.svg"] = card_mobile(*p, mh)
    for name, body in files.items():
        (OUT / name).write_text(body)
        print(f"{name:22s} {len(body) / 1024:6.1f} KB")


if __name__ == "__main__":
    main()
