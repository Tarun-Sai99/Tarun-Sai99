"""Build the Beyond Data medallions and the closing wax seal.

Usage: python scripts/beyond.py <out-dir>
"""
import math
import os
import sys
from xml.sax.saxutils import escape

GREEN = "#0F2A1D"
GREEN_DARK = "#0B1F16"
GUNMETAL = "#2B3036"
STEEL = "#8A949E"
STEEL_LIGHT = "#C7CED5"
TEXT = "#DCE2E7"
GOLD = "#C9A54A"
GOLD_LIGHT = "#E6CC7A"
SERIF = "Georgia, 'Times New Roman', 'Liberation Serif', serif"
SANS = "'Segoe UI', Helvetica, Arial, 'Liberation Sans', sans-serif"

# (title, description lines, glyph)
INTERESTS = [
    ("FORMULA 1", ("Race strategy and", "the data behind it"), "flag"),
    ("GAMING", ("Narrative-driven AAA games,", "design and storytelling"), "pad"),
    ("COMICS", ("Storytelling and how", "characters are built"), "bubble"),
    ("FILMS & TV", ("From storytelling to", "box office trends"), "clapper"),
    ("MUSIC", ("Analysing my own", "Spotify listening data"), "note"),
]

MOTTO = "Clean data. Clear questions. Insights that hold up."


def glyph(kind, cx, cy):
    """Simple gold line-art icon centred on (cx, cy), about 40px across."""
    def st(w=2.2):
        return f'fill="none" stroke="{GOLD_LIGHT}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"'
    s = st()
    if kind == "flag":
        sq = "".join(
            f'<rect x="{cx - 10 + c * 8}" y="{cy - 16 + r * 8}" width="8" height="8" fill="{GOLD_LIGHT}"/>'
            for r in range(3) for c in range(3) if (r + c) % 2 == 0)
        return (f'<line x1="{cx - 12}" y1="{cy - 18}" x2="{cx - 12}" y2="{cy + 20}" {s}/>'
                f'<rect x="{cx - 10}" y="{cy - 16}" width="24" height="24" {st(1.5)}/>{sq}')
    if kind == "pad":
        return (f'<path d="M{cx - 14},{cy - 10} h28 a10,10 0 0 1 10,10 l2,10 a6,6 0 0 1 -11,4 l-5,-6 h-20 l-5,6 a6,6 0 0 1 -11,-4 l2,-10 a10,10 0 0 1 10,-10 Z" {s}/>'
                f'<line x1="{cx - 13}" y1="{cy}" x2="{cx - 5}" y2="{cy}" {s}/><line x1="{cx - 9}" y1="{cy - 4}" x2="{cx - 9}" y2="{cy + 4}" {s}/>'
                f'<circle cx="{cx + 8}" cy="{cy + 1}" r="1.8" fill="{GOLD_LIGHT}"/><circle cx="{cx + 13}" cy="{cy - 3}" r="1.8" fill="{GOLD_LIGHT}"/>')
    if kind == "bubble":
        return (f'<path d="M{cx - 18},{cy - 6} a18,13 0 1 1 10,11 l-9,7 l2,-9 a14,13 0 0 1 -3,-9 Z" {s}/>'
                f'<text x="{cx + 1}" y="{cy - 1}" text-anchor="middle" font-family="{SERIF}" font-size="13" font-weight="bold" fill="{GOLD_LIGHT}">!?</text>')
    if kind == "clapper":
        stripes = "".join(f'<line x1="{cx - 14 + i * 8}" y1="{cy - 14}" x2="{cx - 8 + i * 8}" y2="{cy - 6}" {st(1.6)}/>' for i in range(4))
        return (f'<rect x="{cx - 18}" y="{cy - 6}" width="36" height="24" rx="2" {s}/>'
                f'<rect x="{cx - 18}" y="{cy - 14}" width="36" height="8" {st(1.6)}/>{stripes}')
    if kind == "note":
        return (f'<path d="M{cx - 8},{cy + 12} V{cy - 14} L{cx + 14},{cy - 18} V{cy + 8}" {s}/>'
                f'<line x1="{cx - 8}" y1="{cy - 7}" x2="{cx + 14}" y2="{cy - 11}" {s}/>'
                f'<ellipse cx="{cx - 13}" cy="{cy + 13}" rx="6" ry="4.5" fill="{GOLD_LIGHT}"/>'
                f'<ellipse cx="{cx + 9}" cy="{cy + 9}" rx="6" ry="4.5" fill="{GOLD_LIGHT}"/>')
    return ""


DEFS = f'''<linearGradient id="bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{GREEN}"/><stop offset="1" stop-color="{GREEN_DARK}"/></linearGradient>
  <linearGradient id="rim" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{STEEL_LIGHT}"/><stop offset="0.5" stop-color="{STEEL}"/><stop offset="1" stop-color="{GUNMETAL}"/></linearGradient>
  <radialGradient id="face" cx="0.4" cy="0.35" r="0.75"><stop offset="0" stop-color="#3A4047"/><stop offset="1" stop-color="#16191C"/></radialGradient>'''


def beyond(path):
    W, H = 1000, 270
    col = (W - 80) / len(INTERESTS)
    items = []
    for i, (title, lines, kind) in enumerate(INTERESTS):
        cx = 40 + col * (i + 0.5)
        cy = 92
        rivets = "".join(
            f'<circle cx="{cx + 43 * math.cos(a):.1f}" cy="{cy + 43 * math.sin(a):.1f}" r="1.8" fill="{STEEL_LIGHT}"/>'
            for a in [k * math.pi / 4 for k in range(8)])
        desc = "".join(
            f'<text x="{cx}" y="{200 + j * 19}" text-anchor="middle" font-family="{SANS}" font-size="13.5" fill="{TEXT}">{escape(t)}</text>'
            for j, t in enumerate(lines))
        items.append(f'''<g>
  <circle cx="{cx}" cy="{cy + 4}" r="50" fill="#000" opacity="0.35"/>
  <circle cx="{cx}" cy="{cy}" r="50" fill="url(#rim)"/>
  <circle cx="{cx}" cy="{cy}" r="38" fill="url(#face)" stroke="#121417" stroke-width="1.5"/>
  <circle cx="{cx}" cy="{cy}" r="33" fill="none" stroke="{GOLD}" stroke-opacity="0.5"/>
  {rivets}
  {glyph(kind, cx, cy)}
  <text x="{cx}" y="{cy + 80}" text-anchor="middle" font-family="{SERIF}" font-size="14" letter-spacing="3" fill="{GOLD}">{escape(title)}</text>
  {desc}
</g>''')
    aria = ". ".join(f"{t.title()}: {' '.join(l)}" for t, l, _ in INTERESTS)
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Beyond data. {escape(aria)}.">
<defs>{DEFS}</defs>
<rect width="{W}" height="{H}" rx="6" fill="url(#bg)"/>
<rect x="10" y="10" width="{W - 20}" height="{H - 20}" rx="3" fill="none" stroke="{GOLD}" stroke-opacity="0.4"/>
{"".join(items)}
</svg>'''
    with open(path, "w") as f:
        f.write(svg)


def wax_path(cx, cy, r, n=180):
    pts = []
    for k in range(n):
        a = 2 * math.pi * k / n
        rr = r + 3.2 * math.sin(9 * a) + 1.8 * math.sin(5 * a + 1) + 1.2 * math.sin(14 * a + 2)
        pts.append(f"{cx + rr * math.cos(a):.1f},{cy + rr * math.sin(a):.1f}")
    return "M" + " L".join(pts) + " Z"


def closing(path):
    W, H = 1000, 230
    cx, cy = W / 2, 92
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="A green wax seal stamped with the monogram TS, and the motto: {escape(MOTTO)}">
<defs>
  {DEFS}
  <radialGradient id="wax" cx="0.4" cy="0.35" r="0.8"><stop offset="0" stop-color="#3F8A5C"/><stop offset="0.55" stop-color="#1F5132"/><stop offset="1" stop-color="#0E2618"/></radialGradient>
  <radialGradient id="press" cx="0.6" cy="0.65" r="0.8"><stop offset="0" stop-color="#2A6A43"/><stop offset="1" stop-color="#123020"/></radialGradient>
</defs>
<rect width="{W}" height="{H}" rx="6" fill="url(#bg)"/>
<rect x="10" y="10" width="{W - 20}" height="{H - 20}" rx="3" fill="none" stroke="{GOLD}" stroke-opacity="0.4"/>
<g stroke="{GOLD}" stroke-opacity="0.7">
  <line x1="120" y1="{cy}" x2="{cx - 90}" y2="{cy}"/><line x1="{cx + 90}" y1="{cy}" x2="{W - 120}" y2="{cy}"/>
</g>
<g fill="{GOLD}"><circle cx="120" cy="{cy}" r="2.5"/><circle cx="{W - 120}" cy="{cy}" r="2.5"/>
  <path d="M{cx - 80},{cy} l-6,-5 l-6,5 l6,5 Z"/><path d="M{cx + 80},{cy} l6,-5 l6,5 l-6,5 Z"/></g>

<g transform="translate({cx},{cy})">
  <g>
    <animateTransform attributeName="transform" type="scale" values="1.15;0.97;1" keyTimes="0;0.7;1" dur="0.7s" begin="0s" fill="freeze"/>
    <g opacity="1">
      <path d="{wax_path(0, 4, 56)}" fill="#000" opacity="0.4"/>
      <path d="{wax_path(0, 0, 56)}" fill="url(#wax)"/>
      <circle r="40" fill="url(#press)"/>
      <circle r="40" fill="none" stroke="#0B1F14" stroke-width="2"/>
      <circle r="36" fill="none" stroke="#4C9A69" stroke-opacity="0.6" stroke-width="1"/>
      <text x="1.5" y="15" text-anchor="middle" font-family="{SERIF}" font-size="38" font-weight="bold" fill="#0B1F14">TS</text>
      <text x="0" y="13" text-anchor="middle" font-family="{SERIF}" font-size="38" font-weight="bold" fill="#5FAE7C" fill-opacity="0.85">TS</text>
    </g>
  </g>
</g>

<text x="{cx}" y="{cy + 98}" text-anchor="middle" font-family="{SERIF}" font-size="19" font-style="italic" fill="{STEEL_LIGHT}">{escape(MOTTO)}
</text>
</svg>'''
    with open(path, "w") as f:
        f.write(svg)


if __name__ == "__main__":
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    beyond(os.path.join(out, "beyond.svg"))
    closing(os.path.join(out, "closing.svg"))
