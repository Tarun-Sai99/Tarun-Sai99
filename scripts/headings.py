"""Build engraved section headings, the intro panel and small captions.

Usage: python scripts/headings.py <out-dir>
GitHub READMEs cannot choose fonts, so these are drawn as SVG in the same
steel, green and gold style as the rest of the profile.
"""
import os
import sys
from xml.sax.saxutils import escape

GREEN = "#0F2A1D"
GREEN_DARK = "#0B1F16"
STEEL = "#8A949E"
STEEL_LIGHT = "#C7CED5"
TEXT = "#DCE2E7"
GOLD = "#C9A54A"
GOLD_LIGHT = "#E6CC7A"
SERIF = "'Times New Roman', Times, 'Liberation Serif', serif"
W = 1000

HEADINGS = [
    ("about", "ABOUT"),
    ("connect", "CONNECT WITH ME"),
    ("projects", "FEATURED PROJECTS"),
    ("tech-stack", "TECH STACK"),
    ("numbers", "BY THE NUMBERS"),
    ("beyond-data", "BEYOND DATA"),
]

INTRO_TAGLINE = "DATA ANALYST  ·  SQL  ·  PYTHON  ·  EXCEL  ·  POWER BI  ·  DATA CLEANING  ·  EDA"
INTRO_LINES = [
    "I am a Computer Science and Engineering graduate (B.Tech, Data Science",
    "specialization) from Mohan Babu University, Tirupati. I focus on cleaning raw",
    "datasets, analyzing them with SQL, Python, Excel and Power BI, and presenting",
    "the findings clearly.",
]
INTRO_SEEKING = "Currently seeking full-time Data Analyst roles and internships."
INTRO_LOCATION = "Proddatur, Andhra Pradesh, India"


def heading(path, label):
    H = 64
    cy = 34
    half = len(label) * 10.5 + 42   # approx half-width of the spaced caps
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{escape(label.title())}">
<g stroke="{GOLD}" stroke-opacity="0.6">
  <line x1="40" y1="{cy}" x2="{W / 2 - half}" y2="{cy}"/><line x1="{W / 2 + half}" y1="{cy}" x2="{W - 40}" y2="{cy}"/>
</g>
<g fill="{GOLD}">
  <path d="M{W / 2 - half + 2},{cy} l-6,-5 l-6,5 l6,5 Z"/><path d="M{W / 2 + half - 2},{cy} l6,-5 l6,5 l-6,5 Z"/>
  <circle cx="40" cy="{cy}" r="2.5"/><circle cx="{W - 40}" cy="{cy}" r="2.5"/>
</g>
<text x="{W / 2 + 3}" y="{cy + 9}" text-anchor="middle" font-family="{SERIF}" font-size="26" letter-spacing="6" fill="#06120C">{escape(label)}</text>
<text x="{W / 2 + 3}" y="{cy + 8}" text-anchor="middle" font-family="{SERIF}" font-size="26" letter-spacing="6" fill="{GOLD_LIGHT}">{escape(label)}</text>
</svg>'''
    with open(path, "w") as f:
        f.write(svg)


def intro(path):
    LH = 30
    top = 96
    H = top + LH * len(INTRO_LINES) + 120
    para = "".join(
        f'<text x="{W / 2}" y="{top + i * LH}" text-anchor="middle" font-family="{SERIF}" font-size="21" fill="{TEXT}">{escape(t)}</text>'
        for i, t in enumerate(INTRO_LINES))
    y2 = top + LH * len(INTRO_LINES) + 22
    aria = f"{INTRO_TAGLINE}. {' '.join(INTRO_LINES)} {INTRO_SEEKING} Location: {INTRO_LOCATION}."
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{escape(aria)}">
<defs><linearGradient id="bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{GREEN}"/><stop offset="1" stop-color="{GREEN_DARK}"/></linearGradient></defs>
<rect width="{W}" height="{H}" rx="6" fill="url(#bg)"/>
<rect x="10" y="10" width="{W - 20}" height="{H - 20}" rx="3" fill="none" stroke="{GOLD}" stroke-opacity="0.45"/>
<text x="{W / 2 + 1}" y="50" text-anchor="middle" font-family="{SERIF}" font-size="14" letter-spacing="3" fill="{GOLD}">{escape(INTRO_TAGLINE)}</text>
<line x1="{W / 2 - 60}" y1="66" x2="{W / 2 + 60}" y2="66" stroke="{GOLD}" stroke-opacity="0.6"/>
{para}
<text x="{W / 2}" y="{y2 + 16}" text-anchor="middle" font-family="{SERIF}" font-size="21" font-style="italic" fill="{GOLD_LIGHT}">{escape(INTRO_SEEKING)}</text>
<text x="{W / 2 + 1}" y="{y2 + 58}" text-anchor="middle" font-family="{SERIF}" font-size="14" letter-spacing="3" fill="{STEEL}">LOCATION  ·  <tspan fill="{STEEL_LIGHT}">{escape(INTRO_LOCATION.upper())}</tspan></text>
</svg>'''
    with open(path, "w") as f:
        f.write(svg)


def caption(path, text):
    H = 40
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{escape(text)}">
<text x="{W / 2}" y="26" text-anchor="middle" font-family="{SERIF}" font-size="20" font-style="italic" fill="{STEEL_LIGHT}">{escape(text)}</text>
</svg>'''
    with open(path, "w") as f:
        f.write(svg)


if __name__ == "__main__":
    out = os.path.join(sys.argv[1], "headings")
    os.makedirs(out, exist_ok=True)
    for slug, label in HEADINGS:
        heading(os.path.join(out, f"{slug}.svg"), label)
    intro(os.path.join(sys.argv[1], "intro.svg"))
    caption(os.path.join(out, "outside.svg"), "Outside of data, you can also find me on")
