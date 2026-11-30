"""Small helpers for writing compact SVG by hand."""

from html import escape


def num(value):
    """Shortest SVG number: 0.5 -> '.5', -0.9 -> '-.9', 12.0 -> '12'."""
    text = f"{value:.2f}".rstrip("0").rstrip(".")
    if text.startswith("0."):
        text = text[1:]
    elif text.startswith("-0."):
        text = "-" + text[2:]
    return text or "0"


def esc(text):
    return escape(text, quote=False)


def attrs(**values):
    """Keyword arguments to SVG attributes; underscores become dashes."""
    parts = []
    for key, value in values.items():
        if value is None:
            continue
        if isinstance(value, (int, float)) and not isinstance(value, bool):
            value = num(value)
        parts.append(f'{key.replace("_", "-")}="{value}"')
    return " ".join(parts)


def text(x, y, content, colour, style, **extra):
    """A text element in one of the type roles from tokens.TYPE."""
    return (f'<text {attrs(x=x, y=y, fill=colour, font_size=style["size"], font_weight=style["weight"])}'
            + (f' letter-spacing="{num(style["tracking"])}"' if "tracking" in style else "")
            + (" " + attrs(**extra) if extra else "")
            + f">{esc(content)}</text>")


def document(width, height, title, desc, body):
    """The outer element every card shares: sized, labelled and described."""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
            f'viewBox="0 0 {width} {height}" role="img" aria-labelledby="title desc">'
            f'<title id="title">{esc(title)}</title><desc id="desc">{esc(desc)}</desc>{body}</svg>\n')


# Approximate glyph widths (Helvetica, in 1/1000 em) for sizing chips. System
# fonts on macOS and Windows run a little wider, so measure() adds 12%.
_WIDE = {" ": 278, ".": 278, "/": 278, "&": 667, "I": 278, "i": 222, "l": 222, "j": 222, "t": 278,
         "f": 278, "r": 333, "m": 833, "w": 722, "M": 833, "W": 944, "c": 500, "s": 500, "k": 500,
         "v": 500, "x": 500, "y": 500, "z": 500, "J": 500, "L": 556, "T": 611, "F": 611, "Z": 611,
         "E": 667, "B": 667, "K": 667, "P": 667, "S": 667, "V": 667, "X": 667, "Y": 667, "A": 667,
         "C": 722, "D": 722, "H": 722, "N": 722, "R": 722, "U": 722, "G": 778, "O": 778, "Q": 778}


def measure(label, size, bold=False):
    units = sum(_WIDE.get(ch, 556) for ch in label)
    return units / 1000 * size * (1.17 if bold else 1.12)


def chip_width(label, size=11, bold=False, padding=13):
    return round(measure(label, size, bold) + padding * 2)


# The meters fill once, segment by segment, when the card loads. With reduced
# motion the filled state is shown straight away.
METER_STYLE = ("<style>@keyframes fill{from{opacity:0}}.seg{animation:fill .5s cubic-bezier(.2,.7,.2,1) both}"
               "@media(prefers-reduced-motion:reduce){.seg{animation:none}}</style>")


def meter(x, y, width, steps, value, track, fill, delay=0.0, gap=3, height=8):
    """A segmented bar: one segment per step of the test's own scale.

    `value` counts filled steps and may end on a half step, e.g. 7.5 of 9.
    """
    seg = (width - gap * (steps - 1)) / steps
    out = []
    for i in range(steps):
        left = x + i * (seg + gap)
        out.append(f'<rect {attrs(x=left, y=y, width=seg, height=height, rx=2, fill=track)}/>')
        part = min(1.0, max(0.0, value - i))
        if part:
            out.append(f'<rect class="seg" style="animation-delay:{num(delay + i * .06)}s" '
                       f'{attrs(x=left, y=y, width=seg * part, height=height, rx=2, fill=fill)}/>')
    return "".join(out)
