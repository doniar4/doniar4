"""Design tokens shared by every generated profile card.

Each theme has six colours. Cards never use a hex value directly: they ask
for a role, so the dark and light versions of a card always match.
"""

THEMES = {
    "dark": {
        "surface": "#10151f",  # card background
        "line": "#283043",     # card outline, dividers, meter track gaps
        "chip": "#1b2333",     # chips and meter tracks
        "text": "#edf0f7",     # titles and values
        "muted": "#a3acc0",    # body copy and labels
        "accent": "#b29afa",   # one highlight per card: chips, rules, meters
    },
    "light": {
        "surface": "#f6f7fb",
        "line": "#e2e5ef",
        "chip": "#eceef6",
        "text": "#1a2233",
        "muted": "#5c677e",
        "accent": "#7660bc",
    },
}

FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI',Arial,sans-serif"

# Type scale: size, weight and tracking for each role.
TYPE = {
    "eyebrow": {"size": 11, "weight": 500, "tracking": 1.2},
    "title": {"size": 27, "weight": 650, "tracking": -0.9},
    "body": {"size": 16, "weight": 400},
    "note": {"size": 13, "weight": 500},
    "chip": {"size": 11, "weight": 500},
    "score": {"size": 46, "weight": 700, "tracking": -1.6},
}

# A paired row: two cards side by side on desktop, stacked on phones.
CARD_WIDTH = 410
ROW_GAP = 24
STACK_GAP = 12
PADDING = 24
RADIUS = 12
