"""Card templates. Each function returns a finished SVG for one theme."""

import facts as p
from svg import esc
from tokens import FONT, THEMES


def header(theme):
    c = THEMES[theme]
    chips = [
        # label, x, width, label x, highlighted
        (p.AP, 67, 155, 80, False),
        ("NIS Hub", 231, 79, 247, False),
        (f"GPA {p.GPA}", 319, 88, 332, True),
    ]
    boxes = "\n".join(
        f'      <rect x="{x}" y="178" width="{w}" height="25" rx="6"'
        + (f' fill="{c["chip"]}"' if lit else "") + "/>"
        for _, x, w, _, lit in chips)
    labels = "\n".join(
        f'      <text x="{tx}" y="195"'
        + (f' fill="{c["accent"]}" font-weight="600"' if lit else "") + f">{esc(label)}</text>"
        for label, _, _, tx, lit in chips)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="246" viewBox="0 0 1000 246" role="img" aria-labelledby="title desc">
  <title id="title">{esc(p.NAME)}</title>
  <desc id="desc">Competitive programming, web development, and hardware. NIS student studying {p.AP}. GPA: {p.GPA}.</desc>
  <rect x=".5" y=".5" width="999" height="245" rx="16" fill="{c["surface"]}" stroke="{c["line"]}"/>
  <path d="M44 43v158" stroke="{c["accent"]}" stroke-width="3" stroke-linecap="round"/>
  <g font-family="{FONT}">
    <text x="67" y="57" fill="{c["muted"]}" font-size="12" font-weight="500" letter-spacing="1.8">{esc(p.FIELD)}</text>
    <text x="64" y="121" fill="{c["text"]}" font-size="55" font-weight="700" letter-spacing="-1.8">{esc(p.NAME)}</text>
    <text x="67" y="157" fill="{c["muted"]}" font-size="18">{esc(p.FOCUS)}</text>
    <g fill="none" stroke="{c["line"]}">
{boxes}
    </g>
    <g fill="{c["muted"]}" font-size="11" font-weight="500">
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
