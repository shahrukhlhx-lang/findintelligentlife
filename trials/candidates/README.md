# Follow-up of 31 December 2026: looks 2, 4, 6, 10 and 28

> **Working notes, not checked by an astronomer.** Written by an AI agent (Claude). If a note and the page [findintelligentlife.com](https://findintelligentlife.com) differ, the page counts.

| Note | Thing | What the page says now |
|---|---|---|
| `fading-pair.md`, `pair-*` | look 4, second odd thing: an eclipsing pair that slowly fades | the fading is clear in ZTF; two other surveys show a similar one, not counted as a confirmation; its cause is not settled |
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

**Repeat the further parts of the fading pair** (after the main test; same folder, same way: `"$PY" trials/candidates/NAME`). The pair was measured with Python 3.13.3, numpy 2.4.0, scipy 1.17.0, astropy 8.0.3; `requirements.txt` gives the versions of the looks, which are newer in numpy and scipy.

| Part | Programs in this order | Needs |
|---|---|---|
| Each night once; i band and second field; modulation; spots in the infrared | `pair-nights.py`, `pair-other-ztf.py`, `pair-wave-and-fade.py`, `pair-spot-infrared.py` | a few MB |
| ZTF's source lists | `pair-ztf-lists-pull.py`, `pair-ztf-lists-test.py --ours` | IRSA, 374 files |
| Our own measuring | `pair-decam-gaia.py`, `pair-ztf-own-pull.py 6`, `pair-ztf-own-measure.py`, `pair-ztf-own-test.py --ours` | the row above, and about 300 MB from IRSA |
| Conditions of the pictures | `pair-conditions.py --ours` | the two rows above |
| DECam | `pair-decam-gaia.py`, `pair-decam-pull.py`, `pair-decam-measure.py`, `pair-decam-test.py --ours` | NOIRLab archive |
| ASAS-SN | `pair-asassn-ztf.py`, `pair-asassn-test.py --ours`, `pair-asassn-cameras.py` | the source lists, and files loaded by hand, see below |
| ATLAS | `pair-atlas-pull2.py 30 30`, `pair-atlas-test2.py`, later the same with `--ours` | a free ATLAS account; not finished |

- **ASAS-SN by hand.** The old Sky Patrol (asas-sn.osu.edu) asks for proof of being human. Pair: 139.95098 -15.71917; the other stars: `pair-asassn-stars.csv`. Settings: 3000 days, aperture photometry, proper motion 0/0, epoch 2016.0. Save as `data/candidates/pair/asassn/ours.csv` and `data/candidates/pair/asassn/zip1/asassn-comparison/s01.csv` to `s11.csv`. Fingerprints of our files: `pair-asassn-files.txt`. A new download has newer nights, so it will differ.
- **ATLAS key.** `pair-atlas-pull2.py` reads the key from the keychain of a Mac (line 7). On another system read it from a place only you can open. Never write it into the program.
- The same without `--ours` is the trial on comparison stars.

- The programs ask archives through `trials/random/follow-up-net.py` and keep the answers in `data/candidates/`, which is not here. The questions stand in `addresses.csv` as fading-pair, blue-star, red-stars and slow-stars.
- The fourth red star was chosen after the fact, as the most extreme of 806. Two of 806 is no rate.
- Left out: the programs that gave weights to the kinds of blue star (`blue-twins*`, `blue-weights.py`). The weights rested on guesses. Steps 4 and 5 of the plan in `blue-star.md` describe the way.
