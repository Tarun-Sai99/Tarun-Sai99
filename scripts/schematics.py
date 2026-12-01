"""Build the Featured Projects cards: one engineering-schematic panel per project.

Usage: python scripts/schematics.py <out-dir>
Writes <out-dir>/schematics/<slug>.svg for each project in PROJECTS.
Newest project first; each card carries two key insights.
"""
import os
import sys
from xml.sax.saxutils import escape

GREEN = "#1F5132"
GUNMETAL = "#2B3036"
STEEL = "#8A949E"
STEEL_LIGHT = "#C7CED5"
TEXT = "#DCE2E7"
GOLD = "#C9A54A"
GOLD_LIGHT = "#E6CC7A"
SERIF = "Georgia, 'Times New Roman', 'Liberation Serif', serif"
SANS = "'Segoe UI', Helvetica, Arial, 'Liberation Sans', sans-serif"

NICE = {"POWER BI": "Power BI", "MYSQL": "MySQL"}

W, H = 490, 260

# (slug, title, tool, spec, repo, insight A lines, insight B lines)
PROJECTS = [
    ("music", "Music Trends", "PYTHON", "170K+ Spotify tracks · 1921–2020",
     "Music_Trends_Analysis_using_python",
     ("Median song length peaked at 4.1 min in 1989", "and fell to 3.2 min by 2020"),
     ("Explicit tracks surged after 2015, reaching", "over half of all 2020 releases")),
    ("movies", "Movie Industry", "POWER BI", "7,600+ films · 1980–2019",
     "Movie-Industry-Analysis-PowerBI",
     ("Horror (~205%) and Animation (~193%) return", "the most per film, not big-grossing Action"),
     ("$10M–$40M films have the weakest median ROI", "(~53%): the mid-budget trap")),
    ("nasa", "Space Missions", "PYTHON", "4,300+ launches · 1957–2020",
     "nasa-mission-analysis-using-python",
     ("Launch success rose from 31% in the 1950s", "to 91–94% in every decade since the 1970s"),
     ("SpaceX went from 40% success after 5 launches", "to 88% after 50")),
    ("automotive", "Automotive Market", "POWER BI", "9,000+ used-car listings",
     "Automotive-Analysis-PowerBI",
     ("Model year drives price more than mileage:", "2014–16 cars average ~47K vs ~12.5K for 2006–10"),
     ("Median price 9,500 vs average 15,702:", "a small luxury segment skews the market")),
    ("history", "Historical Events", "EXCEL", "1,088 world events · 2600 BC–2022",
     "historical-events-excel-analysis",
     ("55% of recorded events are from after 1945,", "and 84% from the last three centuries"),
     ("95% of Sub-Saharan African events come after", "1945, over half about independence")),
    ("games", "Video Game Sales", "EXCEL", "64,000+ games · 1971–2024",
     "video-game-sales-analysis",
     ("The market peaked in 2008 at 538M units;", "the 2000s hold about half of all sales"),
     ("Role-Playing is Japan's #1 genre (19% of sales)", "against about 5% everywhere else")),
    ("marvel-dc", "Marvel vs DC", "MYSQL", "23,000+ comic characters",
     "marvel-dc-sql-analysis",
     ("The top 1% of Marvel characters get 42%", "of all appearances"),
     ("Women's share of new characters doubled", "after the 1940s, then stalled near 30%")),
    ("f1", "F1 Performance", "MYSQL", "75 seasons · 1950–2026",
     "f1-performance-analysis-mysql",
     ("Pole sitters won 55% of hybrid-era races,", "up from 36% in 1980–1999"),
     ("Mechanical retirements fell from 39% of", "starters in the 1950s to 5.6% in the 2020s")),
]


def card(path, no, title, tool, spec, a, b):
    t = lambda s: escape(s)
    grid = "".join(f'<line x1="{x}" y1="0" x2="{x}" y2="{H}"/>' for x in range(20, W, 20)) + \
           "".join(f'<line x1="0" y1="{y}" x2="{W}" y2="{y}"/>' for y in range(20, H, 20))
    ticks = "".join(
        f'<line x1="{x}" y1="104" x2="{x}" y2="{100 if (x - 28) % 50 == 0 else 102}"/>'
        for x in range(28, W - 27, 10))
    tool_w = 16 + len(tool) * 8.6
    rivets = "".join(f'<circle cx="{x}" cy="{y}" r="2.4" fill="url(#rv)"/>'
                     for x, y in [(10, 10), (W - 10, 10), (10, H - 10), (W - 10, H - 10)])

    def note(letter, lines, y, delay):
        cx = 44
        rows = "".join(
            f'<text x="78" y="{y + 5 + i * 19}" font-family="{SANS}" font-size="14" fill="{TEXT}">{t(s)}</text>'
            for i, s in enumerate(lines))
        return f'''<g opacity="0">
  <animate attributeName="opacity" from="0" to="1" begin="{delay}s" dur="0.6s" fill="freeze"/>
  <circle cx="{cx}" cy="{y}" r="11" fill="none" stroke="{GOLD}" stroke-width="1.3"/>
  <text x="{cx}" y="{y + 4.5}" text-anchor="middle" font-family="{SERIF}" font-size="13" font-weight="bold" fill="{GOLD_LIGHT}">{letter}</text>
  <line x1="{cx + 11}" y1="{y}" x2="72" y2="{y}" stroke="{GOLD}" stroke-width="1" stroke-dasharray="2 2"/>
  {rows}
</g>'''

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{t(title)} ({t(NICE.get(tool, tool.title()))}). {t(spec)}. {t(' '.join(a))}. {t(' '.join(b))}.">
<defs>
  <linearGradient id="face" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#262B30"/><stop offset="1" stop-color="#191C20"/></linearGradient>
  <linearGradient id="rim" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{STEEL_LIGHT}"/><stop offset="0.5" stop-color="{STEEL}"/><stop offset="1" stop-color="{GUNMETAL}"/></linearGradient>
  <radialGradient id="rv" cx="0.35" cy="0.35" r="0.7"><stop offset="0" stop-color="{STEEL_LIGHT}"/><stop offset="1" stop-color="{GUNMETAL}"/></radialGradient>
</defs>
<rect x="1.5" y="1.5" width="{W - 3}" height="{H - 3}" rx="6" fill="url(#face)" stroke="url(#rim)" stroke-width="3"/>
<g stroke="{GREEN}" stroke-opacity="0.35" stroke-width="0.6">{grid}</g>
<rect x="1.5" y="1.5" width="{W - 3}" height="{H - 3}" rx="6" fill="none" stroke="url(#rim)" stroke-width="3"/>
{rivets}

<text x="28" y="34" font-family="{SERIF}" font-size="11" letter-spacing="3" fill="{GOLD}">SCHEMATIC No. {no:02d}</text>
<rect x="{W - 28 - tool_w}" y="20" width="{tool_w}" height="22" rx="2" fill="#14171A" stroke="{GOLD}" stroke-width="1.2"/>
<text x="{W - 28 - tool_w / 2}" y="35.5" text-anchor="middle" font-family="{SERIF}" font-size="12" font-weight="bold" letter-spacing="2" fill="{GOLD_LIGHT}">{t(tool)}</text>

<text x="28" y="70" font-family="{SERIF}" font-size="25" fill="{STEEL_LIGHT}">{t(title)}</text>
<text x="28" y="92" font-family="{SANS}" font-size="12" letter-spacing="1" fill="{STEEL}">{t(spec.upper())}</text>
<g stroke="{GOLD}" stroke-opacity="0.75" stroke-width="1"><line x1="28" y1="104" x2="{W - 28}" y2="104"/>{ticks}</g>

{note("A", a, 136, 0.3)}
{note("B", b, 192, 0.9)}

<text x="{W - 28}" y="{H - 18}" text-anchor="end" font-family="{SERIF}" font-size="11" letter-spacing="3" fill="{GOLD}">OPEN SCHEMATIC  ›</text>
</svg>'''
    with open(path, "w") as f:
        f.write(svg)


if __name__ == "__main__":
    out = os.path.join(sys.argv[1], "schematics")
    os.makedirs(out, exist_ok=True)
    for i, (slug, title, tool, spec, _repo, a, b) in enumerate(PROJECTS, 1):
        card(os.path.join(out, f"{slug}.svg"), i, title, tool, spec, a, b)
