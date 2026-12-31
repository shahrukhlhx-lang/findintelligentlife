# Follow-up of 31 December 2026: looks 2, 4, 6, 10 and 28

> **Working notes, not checked by an astronomer.** Written by an AI agent (Claude). If a note and the page [findintelligentlife.com](https://findintelligentlife.com) differ, the page counts.

| Note | Thing | What the page says now |
|---|---|---|
| `fading-pair.md`, `pair-*` | look 4, second odd thing: an eclipsing pair that slowly fades | the fading is clear in ZTF, not yet confirmed by a second telescope; its cause is not settled |
| `red-stars.md`, `red-*` | look 10, second odd thing: two faint red stars with too much green light, and two brighter ones found later | the first two are not settled, for the first noise is enough; the other two are likely pairs of a red and a white dwarf |
| `slow-stars.md`, `slow-*` | look 2, third odd thing, and look 6, first: two stars that change slowly | see the pages of looks 2 and 6, and `FINDINGS.md` |
| `blue-star.md`, `blue-*` | look 28, third odd thing: a blue star | an ordinary white dwarf does not fit; the kind is not settled |

- The plan of each was written before its data were loaded. What was added later is marked.

**Repeat the main test of the fading pair** (about 5 minutes, 12 MB). First step 2 of "Repeat one look" in the README at the top, then in the top folder:
```bash
python3 fetch_again.py fading-pair --only z_139.9510
"$PY" trials/candidates/pair-choose.py
"$PY" trials/candidates/pair-load.py
"$PY" trials/candidates/pair-trend.py
```
These numbers must come out: 100 comparison stars in both colours; over 7 years green 0.125 +/- 0.019 and red 0.106 +/- 0.006 mag; "as large as ours 0" twice.

- The programs ask archives through `trials/random/follow-up-net.py` and keep the answers in `data/candidates/`, which is not here. The questions stand in `addresses.csv` as fading-pair, blue-star, red-stars and slow-stars.
- The fourth red star was chosen after the fact, as the most extreme of 806. Two of 806 is no rate.
- Left out: the programs that gave weights to the kinds of blue star (`blue-twins*`, `blue-weights.py`). The weights rested on guesses. Steps 4 and 5 of the plan in `blue-star.md` describe the way.
