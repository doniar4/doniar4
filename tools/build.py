"""Write every generated profile card into assets/.

    python3 tools/build.py          write the cards
    python3 tools/build.py --check  fail if any card in assets/ is out of date
"""

import sys
from pathlib import Path

import cards

ASSETS = Path(__file__).resolve().parent.parent / "assets"


def outputs():
    for theme in ("dark", "light"):
        yield f"header-{theme}-v2.svg", cards.header(theme)
        yield f"header-mobile-{theme}.svg", cards.header_mobile(theme)
        yield f"study-workspace-v2-{theme}.svg", cards.study(theme)
        yield f"study-workspace-v2-mobile-{theme}.svg", cards.study(theme, mobile=True)
        yield f"test-scores-{theme}.svg", cards.scores(theme)
        yield f"test-scores-mobile-{theme}.svg", cards.scores(theme, mobile=True)


def main(check):
    stale = []
    for name, svg in outputs():
        path = ASSETS / name
        if check:
            if not path.exists() or path.read_text(encoding="utf-8") != svg:
                stale.append(name)
        else:
            path.write_text(svg, encoding="utf-8")
    if stale:
        print("Out of date, run python3 tools/build.py:", *stale, sep="\n  ")
        return 1
    print("All cards are up to date." if check else "Cards written.")
    return 0


if __name__ == "__main__":
    sys.exit(main("--check" in sys.argv))
