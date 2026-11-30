# Profile card tools

The banner, the study row and the test scores row are generated. The other
cards in `assets/` are drawn by hand.

| File | What it holds |
| --- | --- |
| `facts.py` | Everything the cards say: name, GPA, SAT and IELTS results. |
| `tokens.py` | Colours for both themes, the type scale and card spacing. |
| `svg.py` | Helpers: text in a type role, chip sizing, the segmented meter. |
| `cards.py` | One function per card. |
| `build.py` | Writes every card in both themes and both widths. |
| `check.py` | Fails if a card is stale, unlabelled, missing or unused. |

## Updating a fact

1. Edit `facts.py`.
2. Run `python3 tools/build.py`.
3. Update the matching `alt` text in `README.md`.
4. Run `python3 tools/check.py` and commit.

When a card changes in a way people should see right away, give its file a
new version suffix in `build.py` and `README.md`: GitHub caches README images
by URL.

No dependencies beyond Python 3.
