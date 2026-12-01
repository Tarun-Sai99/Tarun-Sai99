"""Build the Seal banner: a forged steel crest with a TS monogram on deep green.

Usage: python scripts/seal.py <out-dir>
"""
import os
import sys

# Palette
GREEN_DARK = "#0B1F16"
GREEN = "#0F2A1D"
GREEN_MID = "#1F5132"
GUNMETAL = "#2B3036"
STEEL = "#8A949E"
STEEL_LIGHT = "#C7CED5"
GOLD = "#C9A54A"
GOLD_LIGHT = "#E6CC7A"

SERIF = "Georgia, 'Times New Roman', 'Liberation Serif', serif"
W, H = 1000, 360
CX = W / 2
SWEEP = 7  # seconds between light sweeps


def shield(cx, top, w, h):
    """Heater-shield outline centred on cx."""
    l, r = cx - w / 2, cx + w / 2
    shoulder = top + h * 0.42
    return (f"M{l},{top} L{r},{top} L{r},{shoulder} "
            f"C{r},{top + h * 0.78} {cx + w * 0.18},{top + h * 0.92} {cx},{top + h} "
            f"C{cx - w * 0.18},{top + h * 0.92} {l},{top + h * 0.78} {l},{shoulder} Z")


def rivets(cx, top, w, h, inset, n_side):
    """Small rivets along the top edge and both straight sides."""
    pts = []
    l, r = cx - w / 2 + inset, cx + w / 2 - inset
    y0 = top + inset
    for i in range(n_side + 1):
        pts.append((l + (r - l) * i / n_side, y0))
    for i in range(1, 4):
        y = y0 + (h * 0.42 - inset) * i / 3
        pts += [(l, y), (r, y)]
    return "".join(
        f'<circle cx="{x:.1f}" cy="{y:.1f}" r="2.6" fill="url(#rivet)"/>'
        for x, y in pts)


def seal(path):
    top, sw, sh = 34, 150, 176
    outer = shield(CX, top, sw, sh)
    inner = shield(CX, top + 12, sw - 24, sh - 26)
    name_y, role_y, tools_y = 268, 302, 332
    sweep_dur = 1.6
    kt = f"0;{sweep_dur / SWEEP:.4f};1"

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Steel crest with the monogram TS. Tarun Sai, Data Analyst. SQL, Python, Excel, Power BI.">
<defs>
  <linearGradient id="bg" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="{GREEN}"/><stop offset="1" stop-color="{GREEN_DARK}"/>
  </linearGradient>
  <radialGradient id="glow" cx="0.5" cy="0.32" r="0.45">
    <stop offset="0" stop-color="{GREEN_MID}" stop-opacity="0.55"/>
    <stop offset="1" stop-color="{GREEN_MID}" stop-opacity="0"/>
  </radialGradient>
  <linearGradient id="steelRim" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="{STEEL_LIGHT}"/><stop offset="0.45" stop-color="{STEEL}"/>
    <stop offset="1" stop-color="{GUNMETAL}"/>
  </linearGradient>
  <linearGradient id="steelFace" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#3A4047"/><stop offset="0.5" stop-color="{GUNMETAL}"/>
    <stop offset="1" stop-color="#1C2024"/>
  </linearGradient>
  <linearGradient id="gold" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="{GOLD_LIGHT}"/><stop offset="1" stop-color="{GOLD}"/>
  </linearGradient>
  <radialGradient id="rivet" cx="0.35" cy="0.35" r="0.7">
    <stop offset="0" stop-color="{STEEL_LIGHT}"/><stop offset="1" stop-color="{GUNMETAL}"/>
  </radialGradient>
  <linearGradient id="shine" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="#FFFFFF" stop-opacity="0"/>
    <stop offset="0.5" stop-color="#FFFFFF" stop-opacity="0.38"/>
    <stop offset="1" stop-color="#FFFFFF" stop-opacity="0"/>
  </linearGradient>
  <clipPath id="crestClip"><path d="{outer}"/></clipPath>
  <clipPath id="nameClip">
    <text x="{CX + 6}" y="{name_y}" text-anchor="middle" font-family="{SERIF}" font-size="40" letter-spacing="12">TARUN SAI</text>
  </clipPath>
  <pattern id="weave" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">
    <rect width="6" height="6" fill="none"/><line x1="0" y1="0" x2="0" y2="6" stroke="#FFFFFF" stroke-opacity="0.025" stroke-width="2"/>
  </pattern>
</defs>

<rect width="{W}" height="{H}" fill="url(#bg)"/>
<rect width="{W}" height="{H}" fill="url(#weave)"/>
<rect width="{W}" height="{H}" fill="url(#glow)"/>

<!-- frame: thin gold border with corner marks -->
<rect x="14" y="14" width="{W - 28}" height="{H - 28}" fill="none" stroke="{GOLD}" stroke-opacity="0.45" stroke-width="1"/>
<rect x="20" y="20" width="{W - 40}" height="{H - 40}" fill="none" stroke="{GOLD}" stroke-opacity="0.18" stroke-width="1"/>
{"".join(f'<path d="M{x},{y + 18 * dy} L{x},{y} L{x + 18 * dx},{y}" fill="none" stroke="{GOLD}" stroke-width="2"/>'
         for x, y, dx, dy in [(14, 14, 1, 1), (W - 14, 14, -1, 1), (14, H - 14, 1, -1), (W - 14, H - 14, -1, -1)])}

<!-- gold rules extending from the crest -->
<g stroke="{GOLD}" stroke-opacity="0.8" stroke-width="1.2">
  <line x1="90" y1="{top + 70}" x2="{CX - sw / 2 - 28}" y2="{top + 70}"/>
  <line x1="{CX + sw / 2 + 28}" y1="{top + 70}" x2="{W - 90}" y2="{top + 70}"/>
</g>
<g fill="{GOLD}">
  <path d="M{CX - sw / 2 - 22},{top + 70} l-6,-5 l-6,5 l6,5 Z"/>
  <path d="M{CX + sw / 2 + 22},{top + 70} l6,-5 l6,5 l-6,5 Z"/>
  <circle cx="90" cy="{top + 70}" r="2.5"/><circle cx="{W - 90}" cy="{top + 70}" r="2.5"/>
</g>

<!-- crest -->
<path d="{outer}" fill="#000" opacity="0.45" transform="translate(0,6)"/>
<path d="{outer}" fill="url(#steelRim)"/>
<path d="{inner}" fill="url(#steelFace)" stroke="#15181B" stroke-width="1.5"/>
<path d="{inner}" fill="none" stroke="{GOLD}" stroke-opacity="0.7" stroke-width="1" transform="translate({CX},{top + 98}) scale(0.9) translate({-CX},{-(top + 98)})"/>
{rivets(CX, top, sw, sh, 6, 6)}

<!-- engraved monogram: dark cut, then gold fill offset up-left -->
<text x="{CX + 1}" y="{top + 116}" text-anchor="middle" font-family="{SERIF}" font-size="70" font-weight="bold" letter-spacing="2" fill="#0E1012">TS</text>
<text x="{CX}" y="{top + 114}" text-anchor="middle" font-family="{SERIF}" font-size="70" font-weight="bold" letter-spacing="2" fill="url(#gold)">TS</text>
<line x1="{CX - 34}" y1="{top + 134}" x2="{CX + 34}" y2="{top + 134}" stroke="{GOLD}" stroke-opacity="0.8" stroke-width="1"/>

<!-- light sweep across the crest -->
<g clip-path="url(#crestClip)">
  <rect x="{CX - sw}" y="{top - 10}" width="70" height="{sh + 20}" fill="url(#shine)" transform="skewX(-18)">
    <animate attributeName="x" dur="{SWEEP}s" repeatCount="indefinite" keyTimes="{kt}" values="{CX - sw - 40};{CX + sw + 40};{CX + sw + 40}"/>
  </rect>
</g>

<!-- name, engraved -->
<text x="{CX + 7}" y="{name_y + 2}" text-anchor="middle" font-family="{SERIF}" font-size="40" letter-spacing="12" fill="#06120C">TARUN SAI</text>
<text x="{CX + 6}" y="{name_y}" text-anchor="middle" font-family="{SERIF}" font-size="40" letter-spacing="12" fill="{STEEL_LIGHT}">TARUN SAI</text>
<g clip-path="url(#nameClip)">
  <rect x="0" y="{name_y - 40}" width="90" height="50" fill="url(#shine)">
    <animate attributeName="x" dur="{SWEEP}s" repeatCount="indefinite" keyTimes="0;0.18;0.4;1" values="200;200;{W - 200};{W - 200}"/>
  </rect>
</g>

<g font-family="{SERIF}" text-anchor="middle">
  <text x="{CX + 4}" y="{role_y}" font-size="16" letter-spacing="8" fill="{GOLD}">DATA ANALYST</text>
  <text x="{CX + 2}" y="{tools_y}" font-size="13" letter-spacing="4" fill="{STEEL}">SQL  ·  PYTHON  ·  EXCEL  ·  POWER BI</text>
</g>
<g stroke="{GOLD}" stroke-opacity="0.6" stroke-width="1">
  <line x1="{CX - 190}" y1="{role_y - 5}" x2="{CX - 110}" y2="{role_y - 5}"/>
  <line x1="{CX + 110}" y1="{role_y - 5}" x2="{CX + 190}" y2="{role_y - 5}"/>
</g>
</svg>'''
    with open(path, "w") as f:
        f.write(svg)


if __name__ == "__main__":
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    seal(os.path.join(out, "seal.svg"))
