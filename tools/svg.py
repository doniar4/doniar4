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
