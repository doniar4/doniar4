# Profile design system

## Colour roles

| Role | Dark | Light | Used for |
| --- | --- | --- | --- |
| surface | `#10151f` | `#f6f7fb` | Card background |
| line | `#283043` | `#e2e5ef` | Card outline, outlined chips |
| chip | `#1b2333` | `#eceef6` | Filled chips, meter track |
| text | `#edf0f7` | `#1a2233` | Titles, names, values |
| muted | `#a3acc0` | `#5c677e` | Body copy, labels |
| accent | `#b29afa` | `#7660bc` | Highlights: filled chips, rules, meters |

Each card uses the accent sparingly: one rule or icon and the chips that matter.

## Type

System sans-serif (`-apple-system`, Segoe UI, Arial).

| Role | Size | Weight | Tracking |
| --- | --- | --- | --- |
| Banner name | 55 (40 on phones) | 700 | -1.8 |
| Score | 46 | 700 | -1.6 |
| Card title | 27 | 650 | -0.9 |
| Body | 16 | 400 | 0 |
| Label | 13 | 500 | 0 |
| Eyebrow | 11 | 500 | 1.2 |
| Chip | 11 | 500, 600 when highlighted | 0 |

## Layout

Cards are 410 wide with 24 of padding and a 12 radius. A row is two cards
with a 24 gap on desktop (844 wide) and the same two cards stacked with a 12
gap on phones. Rows are 212 tall, so neighbouring rows line up.

## Components

**Chip.** 25 tall, 6 radius, as wide as its label plus 13 on each side, label
centred. Outlined for context (AP Computer Science), filled for results
(GPA, SAT, IELTS).

**Meter.** One segment per step of the scale it shows, 8 tall with 3 between
segments: six for an SAT section (200 to 800 in 100-point steps), nine for an
IELTS band. It can end on a half step. Segments fill once in order when the
card loads; with reduced motion they are drawn full.

**Badge.** A chip in the top right corner of a card, shown only when it states
something true about the result (a perfect SAT, band 9 in more than one skill).
