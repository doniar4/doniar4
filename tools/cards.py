"""Card templates. Each function returns a finished SVG for one theme."""

import facts as p
from svg import METER_STYLE, chip_width, document, esc, meter, num, text
from tokens import CARD_WIDTH, FONT, PADDING, RADIUS, ROW_GAP, STACK_GAP, THEMES, TYPE


def header(theme):
    c = THEMES[theme]
    # Results are highlighted so a reader sees them first.
    labels = [(p.AP, False), ("NIS Hub", False), (f"GPA {p.GPA}", True),
              (f'SAT {p.SAT["total"]}', True), (f'IELTS {p.IELTS["overall"]:.1f}', True)]
    chips, x = [], 67
    for label, lit in labels:
        width = chip_width(label, bold=lit)
        chips.append((label, x, width, x + width / 2, lit))
        x += width + 9
    boxes = "\n".join(
        f'      <rect x="{x}" y="178" width="{w}" height="25" rx="6"'
        + (f' fill="{c["chip"]}"' if lit else "") + "/>"
        for _, x, w, _, lit in chips)
    labels = "\n".join(
        f'      <text x="{num(tx)}" y="195"'
        + (f' fill="{c["accent"]}" font-weight="600"' if lit else "") + f">{esc(label)}</text>"
        for label, _, _, tx, lit in chips)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="246" viewBox="0 0 1000 246" role="img" aria-labelledby="title desc">
  <title id="title">{esc(p.NAME)}</title>
  <desc id="desc">Competitive programming, web development, and hardware. NIS student studying {p.AP}. GPA {p.GPA}, SAT {p.SAT["total"]}, IELTS {p.IELTS["overall"]:.1f}.</desc>
  <rect x=".5" y=".5" width="999" height="245" rx="16" fill="{c["surface"]}" stroke="{c["line"]}"/>
  <path d="M44 43v158" stroke="{c["accent"]}" stroke-width="3" stroke-linecap="round"/>
  <g font-family="{FONT}">
    <text x="67" y="57" fill="{c["muted"]}" font-size="12" font-weight="500" letter-spacing="1.8">{esc(p.FIELD)}</text>
    <text x="64" y="121" fill="{c["text"]}" font-size="55" font-weight="700" letter-spacing="-1.8">{esc(p.NAME)}</text>
    <text x="67" y="157" fill="{c["muted"]}" font-size="18">{esc(p.FOCUS)}</text>
    <g fill="none" stroke="{c["line"]}">
{boxes}
    </g>
    <g fill="{c["muted"]}" font-size="11" font-weight="500" text-anchor="middle">
{labels}
    </g>
  </g>
  <g transform="translate(835 66)" fill="none" stroke-linecap="round" stroke-linejoin="round">
    <rect width="108" height="102" rx="15" fill="{c["chip"]}" stroke="{c["line"]}"/>
    <path d="m36 32-18 19 18 19m36-38 18 19-18 19M62 25 47 77" stroke="{c["accent"]}" stroke-width="2.2"/>
    <path d="M26 115h20m7 0h8m7 0h14" stroke="{c["line"]}" stroke-width="2"/>
  </g>
</svg>
"""


def header_mobile(theme):
    """The banner for phones: larger type, the focus on two lines, chips in two rows."""
    c = THEMES[theme]
    width, height = CARD_WIDTH, 246
    first, *rest = p.FOCUS.split(" · ")
    rows = [[(p.AP, False), ("NIS Hub", False)],
            [(f"GPA {p.GPA}", True), (f'SAT {p.SAT["total"]}', True), (f'IELTS {p.IELTS["overall"]:.1f}', True)]]
    chip_svg = ""
    for r, row in enumerate(rows):
        x, y = 44, 164 + r * 33
        for label, lit in row:
            w = chip_width(label, bold=lit)
            chip_svg += (f'<rect x="{x}" y="{y}" width="{w}" height="25" rx="6" '
                         + (f'fill="{c["chip"]}"/>' if lit else f'fill="none" stroke="{c["line"]}"/>')
                         + text(x + w / 2, y + 17, label, c["accent"] if lit else c["muted"],
                                {"size": 11, "weight": 600 if lit else 500}, text_anchor="middle"))
            x += w + 8
    body = (f'<rect x=".5" y=".5" width="{width - 1}" height="{height - 1}" rx="16" fill="{c["surface"]}" stroke="{c["line"]}"/>'
            f'<path d="M24 30v186" stroke="{c["accent"]}" stroke-width="3" stroke-linecap="round"/>'
            f'<g font-family="{FONT}">'
            + text(44, 46, p.FIELD, c["muted"], {"size": 11, "weight": 500, "tracking": 1.6})
            + text(42, 94, p.NAME, c["text"], {"size": 40, "weight": 700, "tracking": -1.3})
            + text(44, 124, first, c["muted"], {"size": 15, "weight": 400})
            + text(44, 145, " · ".join(rest), c["muted"], {"size": 15, "weight": 400})
            + chip_svg + "</g>")
    desc = (f"Competitive programming, web development, and hardware. NIS student studying {p.AP}. "
            f'GPA {p.GPA}, SAT {p.SAT["total"]}, IELTS {p.IELTS["overall"]:.1f}.')
    return document(width, height, p.NAME, desc, body)


def panel(c, height):
    """The rounded card surface, drawn on the half pixel so its outline is crisp."""
    return (f'<rect x=".5" y=".5" width="{CARD_WIDTH - 1}" height="{height - 1}" rx="{RADIUS}" '
            f'fill="{c["surface"]}" stroke="{c["line"]}"/>')


def pill(c, x, y, label):
    """A filled chip whose width follows its label; the label is centred so it fits any system font."""
    width = chip_width(label)
    return (f'<rect x="{x}" y="{y}" width="{width}" height="25" rx="6" fill="{c["chip"]}"/>'
            + text(x + width / 2, y + 17, label, c["accent"], TYPE["chip"], text_anchor="middle")), width


def chips(c, x, y, labels, gap=8):
    """A row of chips, left to right."""
    out = ""
    for label in labels:
        svg, width = pill(c, x, y, label)
        out += svg
        x += width + gap
    return out


def pair(c, height, left, right, mobile):
    """Two cards: side by side on desktop, stacked on a phone."""
    shift = f"0 {height + STACK_GAP}" if mobile else f"{CARD_WIDTH + ROW_GAP} 0"
    return f'<g font-family="{FONT}">{left}<g transform="translate({shift})">{right}</g></g>'


def size(height, mobile):
    if mobile:
        return CARD_WIDTH, height * 2 + STACK_GAP
    return CARD_WIDTH * 2 + ROW_GAP, height


LAPTOP = ('<g transform="translate(286 62)" fill="none" stroke-linecap="round" stroke-linejoin="round">'
          '<rect x="6" y="0" width="76" height="48" rx="4" fill="{chip}" stroke="{line}" stroke-width="1.5"/>'
          '<path d="M12 13h64" stroke="{line}"/><g fill="{muted}" stroke="none"><circle cx="14" cy="7" r="1.2"/>'
          '<circle cx="19" cy="7" r="1.2"/><circle cx="24" cy="7" r="1.2"/></g>'
          '<path d="m30 22-7 7 7 7m28-14 7 7-7 7m-9-18-10 22" stroke="{accent}" stroke-width="1.8"/>'
          '<path d="M0 53h88l-6 6H6l-6-6Z" stroke="{muted}" stroke-width="1.3"/>'
          '<path d="M35 53h18" stroke="{line}" stroke-width="2"/></g>')


def study(theme, mobile=False):
    c = THEMES[theme]
    # Same height as the In progress row, so the two rows line up on the page.
    height = 212
    left = (panel(c, height)
            + text(PADDING, 35, "STUDY / NIS", c["muted"], TYPE["eyebrow"])
            + text(PADDING, 85, f"GPA {p.GPA}", c["text"], TYPE["title"])
            + text(PADDING, 119, p.AP, c["muted"], TYPE["body"])
            + text(PADDING, 144, p.SCHOOL, c["muted"], TYPE["body"])
            + pill(c, PADDING, 163, p.OLYMPIADS)[0])
    right = (panel(c, height)
             + text(PADDING, 35, "WORKSPACE / CODE", c["muted"], TYPE["eyebrow"])
             + LAPTOP.format(**c)
             + text(PADDING, 85, "Dev setup", c["text"], TYPE["title"])
             + text(PADDING, 119, "Code, study, and build.", c["muted"], TYPE["body"])
             + text(PADDING, 144, "My everyday workspace.", c["muted"], TYPE["body"])
             + chips(c, PADDING, 163, ["VS Code", "Git / GitHub"]))
    desc = (f"GPA {p.GPA}. AP (Advanced Placement) Computer Science at {p.SCHOOL}. "
            f"{p.OLYMPIADS}. "
            "A developer workspace for code, study, and building. VS Code, Git, and GitHub.")
    return document(*size(height, mobile), "Study and workspace", desc, pair(c, height, left, right, mobile))


SCORE_HEIGHT = 212
METER_WIDTH = CARD_WIDTH - PADDING * 2 - 1


def score_line(c, value, unit):
    """The large result with its scale beside it, e.g. 1600 / 1600."""
    s = TYPE["score"]
    return (f'<text x="{PADDING}" y="88" fill="{c["text"]}" font-size="{s["size"]}" font-weight="{s["weight"]}" '
            f'letter-spacing="{num(s["tracking"])}">{esc(value)}<tspan dx="10" fill="{c["muted"]}" '
            f'font-size="18" font-weight="500" letter-spacing="0">{esc(unit)}</tspan></text>')


def badge(c, label):
    """A chip pinned to the top right corner of a card."""
    return pill(c, CARD_WIDTH - PADDING - 1 - chip_width(label), 18, label)[0]


def meter_rows(c, rows, steps, start, delay):
    """Labelled meters, one per section or skill."""
    out = ""
    for k, (label, value, filled) in enumerate(rows):
        y = 124 + k * 42
        out += (text(PADDING, y, label, c["muted"], TYPE["note"])
                + text(PADDING + METER_WIDTH, y, value, c["text"], {"size": 13, "weight": 650}, text_anchor="end")
                + meter(PADDING, y + 9, METER_WIDTH, steps, filled, c["chip"], c["accent"], delay + k * start))
    return out


def sat_card(c):
    sat = p.SAT
    # Each section is scored 200 to 800 in steps of 10; the meter shows the six 100-point steps.
    rows = [(name, str(score), (score - 200) / 100) for name, score in sat["sections"]]
    return (panel(c, SCORE_HEIGHT)
            + text(PADDING, 35, "TEST / SAT", c["muted"], TYPE["eyebrow"])
            + (badge(c, "Perfect score") if sat["total"] == sat["max"] else "")
            + score_line(c, str(sat["total"]), f'/ {sat["max"]}')
            + meter_rows(c, rows, 6, .3, .15))


def ielts_card(c):
    ielts = p.IELTS
    top = [name for name, band in ielts["bands"] if band == 9.0]
    # Bands run from 0 to 9, so the meter has nine steps and can end on a half band.
    rows = [(name, f"{band:.1f}", band) for name, band in ielts["bands"]]
    return (panel(c, SCORE_HEIGHT)
            + text(PADDING, 35, "TEST / IELTS", c["muted"], TYPE["eyebrow"])
            + (badge(c, f"Band 9 in {len(top)} skills") if len(top) > 1 else "")
            + score_line(c, f'{ielts["overall"]:.1f}', "overall band")
            + meter_rows(c, rows, 9, .3, .25))


def scores(theme, mobile=False):
    c = THEMES[theme]
    sat, ielts = p.SAT, p.IELTS
    sections = ", ".join(f"{score} in {name}" for name, score in sat["sections"])
    bands = ", ".join(f"{band:.1f} in {name}" for name, band in ielts["bands"])
    desc = (f'SAT {sat["total"]} out of {sat["max"]}: {sections}. '
            f'IELTS overall band {ielts["overall"]:.1f}, with {bands}.')
    body = METER_STYLE + pair(c, SCORE_HEIGHT, sat_card(c), ielts_card(c), mobile)
    return document(*size(SCORE_HEIGHT, mobile), "Test scores", desc, body)
