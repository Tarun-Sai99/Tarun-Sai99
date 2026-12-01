"""Build the Ledger: portfolio totals engraved on one steel-and-green plaque.

Usage: python scripts/ledger.py <out-dir>

Records analysed (raw rows per project, checked against each project's README):
  Music 170,653 · Movies 7,668 · Space launches 4,324 · Automotive 9,000+
  Historical events 1,096 · Video games 64,016 · Marvel + DC 23,272
  F1 (all raw tables) ~114,400  ->  ~394,000, shown as 390K+
"""
import os
import sys

GREEN = "#0F2A1D"
GREEN_DARK = "#0B1F16"
STEEL = "#8A949E"
STEEL_LIGHT = "#C7CED5"
GOLD = "#C9A54A"
GOLD_LIGHT = "#E6CC7A"
SERIF = "Georgia, 'Times New Roman', 'Liberation Serif', serif"

STATS = [
    ("8", "PROJECTS"),
    ("4", "TOOLS"),
    ("390K+", "RECORDS ANALYSED"),
    ("16", "KEY INSIGHTS"),
]
W, H = 1000, 200
SWEEP = 8


def ledger(path):
    col = (W - 80) / len(STATS)
    cells, nums, rules = [], [], []
    for i, (num, label) in enumerate(STATS):
        cx = 40 + col * (i + 0.5)
        nums.append(f'<text x="{cx}" y="112" text-anchor="middle" font-family="{SERIF}" font-size="54" font-weight="bold">{num}</text>')
        cells.append(
            f'<text x="{cx + 1.5}" y="114" text-anchor="middle" font-family="{SERIF}" font-size="54" font-weight="bold" fill="#06120C">{num}</text>'
            f'<text x="{cx}" y="112" text-anchor="middle" font-family="{SERIF}" font-size="54" font-weight="bold" fill="url(#gold)">{num}</text>'
            f'<line x1="{cx - 26}" y1="132" x2="{cx + 26}" y2="132" stroke="{GOLD}" stroke-opacity="0.6"/>'
            f'<text x="{cx + 1.5}" y="158" text-anchor="middle" font-family="{SERIF}" font-size="13" letter-spacing="3" fill="{STEEL_LIGHT}">{label}</text>')
        if i:
            x = 40 + col * i
            rules.append(f'<line x1="{x}" y1="54" x2="{x}" y2="160" stroke="{GOLD}" stroke-opacity="0.35"/>'
                         f'<path d="M{x},101 l5,6 l-5,6 l-5,-6 Z" fill="{GOLD}"/>')
    aria = ", ".join(f"{n} {l.lower()}" for n, l in STATS)
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Portfolio ledger: {aria}.">
<defs>
  <linearGradient id="bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{GREEN}"/><stop offset="1" stop-color="{GREEN_DARK}"/></linearGradient>
  <linearGradient id="gold" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{GOLD_LIGHT}"/><stop offset="1" stop-color="{GOLD}"/></linearGradient>
  <linearGradient id="shine" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#FFF" stop-opacity="0"/><stop offset="0.5" stop-color="#FFF" stop-opacity="0.6"/><stop offset="1" stop-color="#FFF" stop-opacity="0"/></linearGradient>
  <clipPath id="nums">{"".join(nums)}</clipPath>
</defs>
<rect width="{W}" height="{H}" rx="6" fill="url(#bg)"/>
<rect x="10" y="10" width="{W - 20}" height="{H - 20}" rx="3" fill="none" stroke="{GOLD}" stroke-opacity="0.45"/>
<text x="{W / 2 + 2}" y="36" text-anchor="middle" font-family="{SERIF}" font-size="11" letter-spacing="4" fill="{GOLD}">PORTFOLIO LEDGER</text>
<g stroke="{GOLD}" stroke-opacity="0.5"><line x1="300" y1="32" x2="{W / 2 - 86}" y2="32"/><line x1="{W / 2 + 90}" y1="32" x2="{W - 300}" y2="32"/></g>
{"".join(rules)}
{"".join(cells)}
<g clip-path="url(#nums)">
  <rect x="-200" y="40" width="90" height="90" fill="url(#shine)" transform="skewX(-20)">
    <animate attributeName="x" dur="{SWEEP}s" repeatCount="indefinite" keyTimes="0;0.3;1" values="-100;{W + 150};{W + 150}"/>
  </rect>
</g>
</svg>'''
    with open(path, "w") as f:
        f.write(svg)


if __name__ == "__main__":
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    ledger(os.path.join(out, "ledger.svg"))
