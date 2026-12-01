"""Build the small steel-and-gold link buttons (quick links, Connect, Steam/Spotify).

Usage: python scripts/buttons.py <out-dir>
Writes <out-dir>/buttons/<slug>.svg. Each button is its own image so it can be its own link.
"""
import os
import sys
from xml.sax.saxutils import escape

GUNMETAL = "#2B3036"
STEEL = "#8A949E"
STEEL_LIGHT = "#C7CED5"
GOLD = "#C9A54A"
GOLD_LIGHT = "#E6CC7A"
GREEN = "#14382A"
GREEN_DARK = "#0D241A"
SERIF = "'Times New Roman', Times, 'Liberation Serif', serif"

BUTTONS = [
    ("projects", "PROJECTS"),
    ("tech-stack", "TECH STACK"),
    ("numbers", "BY THE NUMBERS"),
    ("beyond-data", "BEYOND DATA"),
    ("gmail", "GMAIL"),
    ("linkedin", "LINKEDIN"),
    ("builders-hub", "GOOGLE BUILDERS HUB"),
    ("google-skills", "GOOGLE SKILLS"),
    ("steam", "STEAM"),
    ("spotify", "SPOTIFY"),
]
H = 38


def button(path, label):
    w = round(54 + len(label) * 11.4)
    cy = H / 2
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {H}" width="{w}" height="{H}" role="img" aria-label="{escape(label.title())}">
<defs>
  <linearGradient id="rim" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{STEEL_LIGHT}"/><stop offset="1" stop-color="{GUNMETAL}"/></linearGradient>
  <linearGradient id="face" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{GREEN}"/><stop offset="1" stop-color="{GREEN_DARK}"/></linearGradient>
</defs>
<rect x="1" y="1" width="{w - 2}" height="{H - 2}" rx="4" fill="url(#face)" stroke="url(#rim)" stroke-width="2"/>
<rect x="5" y="5" width="{w - 10}" height="{H - 10}" rx="2" fill="none" stroke="{GOLD}" stroke-opacity="0.35"/>
<path d="M14,{cy} l4,-4 l4,4 l-4,4 Z" fill="{GOLD}"/>
<path d="M{w - 22},{cy} l4,-4 l4,4 l-4,4 Z" fill="{GOLD}"/>
<text x="{w / 2 + 1}" y="{cy + 5}" text-anchor="middle" font-family="{SERIF}" font-size="13" font-weight="bold" letter-spacing="2" fill="{GOLD_LIGHT}">{escape(label)}</text>
</svg>'''
    with open(path, "w") as f:
        f.write(svg)


if __name__ == "__main__":
    out = os.path.join(sys.argv[1], "buttons")
    os.makedirs(out, exist_ok=True)
    for slug, label in BUTTONS:
        button(os.path.join(out, f"{slug}.svg"), label)
