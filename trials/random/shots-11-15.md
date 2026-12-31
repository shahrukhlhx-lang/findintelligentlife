# Shots 11 to 15 · what came out

30 December 2026, by an AI agent. Looking rules version 2 and the record rules. The agent did not read the earlier shots.

**Answer: 14 odd things, 6 proven boring, 7 likely boring, 1 weak, none unexplained.** Nothing here is new and strange.

| Shot | Data | Way of looking | Compared or measured | Seen by eye | Odd thing | What it is | How sure | Already in a public list? |
|---|---|---|---|---|---|---|---|---|
| 11 | Gaia DR4 light curves (no Hubble or Euclid here) | two archives that contradict | 2,308 and 2,500 stars | 68 stars | star with two brightnesses, 1.9 mag apart | two stars too close for Gaia | likely | no name found; the doubling stands in Gaia's columns |
| | | | | | star 1.4 mag brighter twice | the same | likely | the same |
| | | | | | steady star, 1.1 mag apart in two archives | two stars taken as one by Pan-STARRS | proven | no |
| 12 | Pan-STARRS pictures | too regular | 2,829 stars, 7 kinds of rows, 200 shaken fields | 16 pieces, 10 rows, 30 by chance | fine grid over the whole picture | made by camera and picture making | likely | not checked |
| | | | | | straight needle | galaxy from its edge, redshift 0.045 | proven | yes (2MASS, NED) |
| 13 | Gaia DR4 light curves | moves differently | 4,207 stars | 61 stars | red star at 720 km/s | far old giant, distance poorly known | likely | as a variable (Gaia); speed not |
| | | | | | red star at 460 km/s | the same, more ordinary | likely | no |
| | | | | | fast near star with two brightnesses | probably Gaia's small window; seen once | weak | no |
| 14 | old plates (3) | too regular | 3,747, 3,465 and 2,542 sources, 200 shaken fields | 3 plates, 16 pieces, 48 + 30 | even straight bar | dirt in the first scan | proven | no |
| | | | | | white disc with halo | hole in the plate | proven (fault) | no |
| | | | | | thin arc | dirt in the first scan | proven | no |
| 15 | NEOWISE | strangest colour | 668 objects from 279,273 detections | 70 places | edge-on galaxy, too red | hidden black hole | likely | yes, as a galaxy |
| | | | | | blue point, red in the infrared | quasar, redshift 1.34 | proven | yes |
| | | | | | nothing visible, clear in the infrared | far dusty galaxy or group | likely | only as a nameless source |

"No" means: none found in SIMBAD, VSX, our copy of SkyDex and by name or number on GitHub. Papers and most of VizieR were not checked for any of the 14.
Already in a public list as what it is: 3 of 14 (needle, quasar, and the galaxy as a galaxy).

## What went badly
- **Archives.** Strasbourg (SIMBAD, VizieR) is down after a cybersecurity incident, by its own page. SIMBAD was asked at the Harvard mirror. VizieR only at a slow mirror in China, whose answers were cut short: treat VizieR as **not checked**.
- **Gaia** at ESA failed many times. The light curves came from the public DR4 file store instead: a new small program reads only the needed blocks (5 to 15 MB instead of over 120). For shot 13 the planned comparison of light change for all stars was not made.
- **Harvard plates**: "Forbidden", three times. Not looked at.
- **My own mistakes.** The first picture sheets of shot 11 were cut 5 arcseconds beside the stars (kept, not used). The first NED question had a wrong column. The first list of "reddest" in shot 15 was only the noise limit, so a better list was added after looking. That is a change after seeing data, and it is written down as such.
- **Order.** While Gaia was down, shot 14 was done before shot 13. The plans of 12 to 15 were saved before any of their data.
- **Times.** Clock times written inside the shot files were estimated while writing and are wrong by up to half an hour. The true ones are the commits and `queries.csv`. First looks saved (local time, 30 December): 11: 22:19, checks saved 22:41; 12: 22:43, checks saved 22:50; 13: 23:12, checks saved 23:16; 14: 22:58, checks saved 23:09; 15: 23:24, checks saved with this file. Every first look was saved before its checks began.
- Shot 12: MAST gave no original FITS cutouts, so the fine grid was tested in the CDS version of the numbers.

## New camera effects (the rule does not change before shot 30)
1. Close double stars in Gaia DR4 can jump between two brightnesses, although RUWE is good. Marks: double-peak value above 50%, only half of the usual visits, never a jump within one visit.
2. Pan-STARRS stacks have a very weak fine grid (1.15 and 1.42 arcseconds), the CDS colour version one of 2.04.
3. Dirt in the first scan of old plates. The Edinburgh scan of the same plate shows it at once. Best first check for anything on one plate only.
4. NEOWISE fainter than W1 about 15.3: everything looks red and seems to change colour.

## Kept
Programs, raw answers, all pictures: `data/random/s11` to `s15`; each has its `queries.csv` (608 questions and blocks together, 75 without a good answer). Download: about 107 MB. Seeds: 11, 12, 13, 14, 15. The shared programs lie in `s11`, `rows.py` in `s12`.

## Corrected on 31 December 2026 (the text above stays as it was)
After recalculation for the site and a search for faults by Codex (`outside/faults-looks-11-15/result.md`) the 14 odd things count as: **2 proven** (12.2 a galaxy, 15.2 a quasar), **10 likely, 2 not settled** (13.3 star with two brightnesses: it depends on the date too; 15.3 faint red spot). None is strange in the sense of our search.
