# ADR 0001: Generate the fact-bearing profile cards

**Status:** Accepted
**Date:** 2026-11-30

## Context

The profile README is made of SVG cards. Each card exists in four copies:
dark and light, desktop and phone. Facts such as the name and GPA appeared in
up to ten files, plus their titles, descriptions and the README alt text.
Updating one fact by hand meant ten edits and an easy chance to miss one.

## Options considered

**Keep editing SVGs by hand.** No tooling, full control over every pixel. Every
change touches four or more files, and the themes can drift apart.

**Generate the cards from one source.** A small Python script with no
dependencies writes every variant from `facts.py` and `tokens.py`. One more
folder in the repository, and the cards follow the templates instead of being
drawn freely.

## Decision

Generate the cards that carry facts: the banner, the study row and the test
scores row. Cards that only describe projects stay hand-drawn, because they
change rarely and each one has its own drawing.

The first version of the generator reproduced the existing cards byte for
byte, so the switch itself changed nothing visible.

## Consequences

- A fact changes in one place, and `check.py` reports any card left behind.
- Both themes always use the same six colour roles.
- New rows, like the test scores, reuse the card, chip and meter parts.
- Hand-drawn cards keep their own copies of the colours; if the palette
  changes, they need a manual pass or a move into the generator.
