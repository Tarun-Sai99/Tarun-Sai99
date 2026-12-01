"""Build the Tech Stack panel: tools as engraved steel plates mounted on racks.

Usage: python scripts/armory.py <out-dir>
"""
import os
import sys
from xml.sax.saxutils import escape

GREEN = "#0F2A1D"
GREEN_DARK = "#0B1F16"
GUNMETAL = "#2B3036"
STEEL = "#8A949E"
STEEL_LIGHT = "#C7CED5"
GOLD = "#C9A54A"
SERIF = "Georgia, 'Times New Roman', 'Liberation Serif', serif"

RACKS = [
    ("LANGUAGES", ["SQL", "Python"]),
    ("DATABASES", ["MySQL"]),
    ("PYTHON LIBRARIES", ["Pandas", "NumPy", "Matplotlib", "Seaborn"]),
    ("BI & SPREADSHEETS", ["Excel", "Power BI", "Tableau"]),
    ("TOOLS", ["Git", "GitHub", "VS Code", "Google Colab"]),
    ("CONCEPTS", ["Data Cleaning", "EDA", "Descriptive Statistics"]),
]

W = 1000
X0, PLATE_H, ROW_H, TOP = 262, 40, 64, 40
SWEEP = 8


def plate_w(name):
    return max(150, 40 + len(name) * 11.5)


def armory(path):
    H = TOP + ROW_H * len(RACKS) + 18
    plates, clips, racks = [], [], []
    for r, (label, tools) in enumerate(RACKS):
        y = TOP + r * ROW_H
        cy = y + PLATE_H / 2
        # rack: label, gold rule, steel rail behind the plates
        racks.append(
            f'<text x="44" y="{cy + 4.5}" font-family="{SERIF}" font-size="13" letter-spacing="3" fill="{GOLD}">{escape(label)}</text>'
            f'<line x1="44" y1="{cy + 14}" x2="{X0 - 28}" y2="{cy + 14}" stroke="{GOLD}" stroke-opacity="0.3"/>'
            f'<rect x="{X0 - 12}" y="{cy - 3}" width="{W - X0 - 32}" height="6" rx="2" fill="url(#rail)"/>'
            f'<rect x="{X0 - 16}" y="{cy - 12}" width="6" height="24" rx="1" fill="{STEEL}"/>'
            f'<rect x="{W - 50}" y="{cy - 12}" width="6" height="24" rx="1" fill="{STEEL}"/>')
        x = X0
        for name in tools:
            w = plate_w(name)
            clips.append(f'<rect x="{x}" y="{y}" width="{w}" height="{PLATE_H}" rx="3"/>')
            plates.append(f'''<g>
  <rect x="{x}" y="{y + 3}" width="{w}" height="{PLATE_H}" rx="3" fill="#000" opacity="0.4"/>
  <rect x="{x}" y="{y}" width="{w}" height="{PLATE_H}" rx="3" fill="url(#plate)" stroke="url(#edge)" stroke-width="1.5"/>
  <rect x="{x + 5}" y="{y + 5}" width="{w - 10}" height="{PLATE_H - 10}" rx="2" fill="none" stroke="#14171A" stroke-opacity="0.6"/>
  <circle cx="{x + 11}" cy="{cy}" r="2.6" fill="url(#rv)"/><circle cx="{x + w - 11}" cy="{cy}" r="2.6" fill="url(#rv)"/>
  <text x="{x + w / 2 + 1}" y="{cy + 6}" text-anchor="middle" font-family="{SERIF}" font-size="15" letter-spacing="2" fill="#0E1012">{escape(name.upper())}</text>
  <text x="{x + w / 2}" y="{cy + 5}" text-anchor="middle" font-family="{SERIF}" font-size="15" letter-spacing="2" fill="#1B1F23">{escape(name.upper())}</text>
</g>''')
            x += w + 14

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Tech stack. {escape('. '.join(f"{l.title()}: {', '.join(t)}" for l, t in RACKS))}.">
<defs>
  <linearGradient id="bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{GREEN}"/><stop offset="1" stop-color="{GREEN_DARK}"/></linearGradient>
  <linearGradient id="plate" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#D5DBE0"/><stop offset="0.5" stop-color="#A7B0B8"/><stop offset="1" stop-color="#7C858E"/></linearGradient>
  <linearGradient id="edge" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#EEF1F4"/><stop offset="1" stop-color="{GUNMETAL}"/></linearGradient>
  <linearGradient id="rail" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{STEEL}"/><stop offset="1" stop-color="{GUNMETAL}"/></linearGradient>
  <radialGradient id="rv" cx="0.35" cy="0.35" r="0.7"><stop offset="0" stop-color="#F2F4F6"/><stop offset="1" stop-color="{GUNMETAL}"/></radialGradient>
  <linearGradient id="shine" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#FFF" stop-opacity="0"/><stop offset="0.5" stop-color="#FFF" stop-opacity="0.4"/><stop offset="1" stop-color="#FFF" stop-opacity="0"/></linearGradient>
  <clipPath id="plates">{"".join(clips)}</clipPath>
</defs>
<rect width="{W}" height="{H}" rx="6" fill="url(#bg)"/>
<rect x="10" y="10" width="{W - 20}" height="{H - 20}" rx="3" fill="none" stroke="{GOLD}" stroke-opacity="0.4"/>
{"".join(racks)}
{"".join(plates)}
<g clip-path="url(#plates)">
  <rect x="-200" y="0" width="120" height="{H}" fill="url(#shine)" transform="skewX(-20)">
    <animate attributeName="x" dur="{SWEEP}s" repeatCount="indefinite" keyTimes="0;0.35;1" values="{X0 - 150};{W + 250};{W + 250}"/>
  </rect>
</g>
</svg>'''
    with open(path, "w") as f:
        f.write(svg)


if __name__ == "__main__":
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    armory(os.path.join(out, "armory.svg"))
