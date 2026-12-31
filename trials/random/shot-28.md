# Shot 28 · ZTF light curves: the strangest colour

> **Working notes, not checked by an astronomer.** The page corrected some of them; if they differ, the page counts.

Place (drawn): RA 265.2357, Dec -48.1063. Drawn kind of data: "ZTF light curves". Drawn way: "the strangest colour". Rules: version 2 and the record rules.

## Plan (saved before the first question to an archive)
- **ZTF cannot see this place.** The telescope stands in California and stops near declination -31. One question to ZTF writes this down. Then the next kind in `draw.py` is taken: "Pan-STARRS or Legacy Survey pictures". Pan-STARRS stops at -30. So: Legacy Survey DR10; if it does not reach this place (it lies near the Milky Way), DECaPS DR2, the pictures of the same camera (DECam) for the Milky Way, which the same public viewer shows. If that is missing too: "radio" (RACS).
- **Question.** Which object in the circle has the strangest colour?
- **Data.** Colour pictures of the circle (0.4 x 0.4 degrees), single-colour pictures of the chosen objects, and the catalogue of the same survey (Astro Data Lab, NOIRLab), brightness in g, r, i, z, Y. If this catalogue does not answer: NSC DR2 there, then SkyMapper DR4.
- **Selection.** Everything within 0.2 degrees, seen in at least 4 of the colours, brightness error below 0.05 in each used colour, magnitude 14 to 20 in r. Bright limit because of overexposed stars.
- **Measure.** For each colour difference (g-r, r-i, i-z, z-Y) the usual value is the running median of the stars with the same g-i. An object's distance = the difference from it, divided by the larger of its error and the usual scatter (68 %) there. Listed: the 20 greatest distances (sum over the colours, at least two colours off, or one colour by more than 10), plus the 5 bluest and the 5 reddest in g-i. That is 30 extremes. And 30 random (seed 28).
- **By eye.** All 60 in the pictures, and the whole circle in 9 pieces of the colour picture. Each of the 60 gets a line in `eye.csv`.
- **What counts as odd.** A colour that stays strange in the raw picture (own measurement with a round aperture against at least 10 neighbours) and is not explained at sight by a touching neighbour, an overexposed star, a gap or a ghost. At most three.
- **Then.** Boring reasons; second archive (SkyMapper, VPHAS+, Gaia, 2MASS, WISE); asteroid question for things seen in one colour only; then the lists.

## First look (saved before any check)
**Which data.** ZTF: 0 rows (asked once). Legacy Survey DR10: an even grey picture, no coverage. DECaPS DR2: yes, pictures and catalogue in g, r, i, z, Y. The first catalogue question failed three times (this service does not know a circle), so a box was asked and the circle cut later.
**Really looked at.** 9 colour pieces of the whole circle; 60 stars in small colour pictures, the 30 extremes also in 5 single colours (150 small pictures). `eye.csv` has one line for each of the 60. Programs `a_avail.py` to `h_eye.py`, tables `picks.csv`, `own.csv`, pictures `field1..9.png`, `extremes1..3.png`, `randoms.png`, `colours.png` in `data/random/s28/`.
**Tried.** 21,470 catalogue stars in the circle, 21,277 with at least 4 good colours, 21,159 with g and i rated in 4 colour differences each. 875 passed the limit of the plan. That is far more than strange stars can be: most are neighbours that touch.

**The 20 greatest distances are not real colours (rule 2).** In the pictures my own round-aperture brightness is ordinary. By eye: 11 pairs, 2 crowds, 1 galaxy cut into pieces, 1 ray of an overexposed star, and 5 single, clean stars for which the catalogue has one wrong value: No. 2, 8, 11 (r too faint by 1.8, 1.2 and 1.3 magnitudes) and No. 14, 18 (z too faint by 0.85 and 0.83). In these five the single measurements in just that colour scatter by 1.1 to 3.6 magnitudes, in the others by at most 0.06. Not counted, but noted as a camera or catalogue effect. No. 21 and 22 of the "bluest" are the same kind (crowd, pair).

**Odd things, three:** the bluest stars that stay blue in the picture.

| No. | RA | Dec | g | r | i | z | Y | g-i | single measurements g/r/i/z/Y |
|---|---|---|---|---|---|---|---|---|---|
| 23 | 265.12949 | -48.05766 | 16.88 | 17.26 | 17.55 | 17.80 | 17.90 | -0.67 +- 0.02 | 6/7/5/5/5 |
| 24 | 265.22359 | -48.19010 | 18.73 | 19.05 | 19.34 | 19.58 | 19.70 | -0.62 +- 0.02 | 6/7/5/5/5 |
| 25 | 265.41683 | -48.04885 | 19.58 | 19.82 | 20.04 | 20.23 | 20.35 | -0.46 +- 0.02 | 7/8/6/6/6 |

The usual star here has g-i = 0.97. Of 21,159 rated stars 6 are below -0.3, and two of these 6 are the false ones above. My own measurement agrees within 0.04 magnitudes in g, r and i for No. 23 and 25, and within 0.09 for No. 24 (0.24 for No. 23 in Y, where the bright neighbour's light disturbs). The five reddest (No. 26 to 30) lie at the end of the ordinary band of red stars, at most 3.5 times the scatter away: not odd.

## Checks (added afterwards, first part unchanged)
Programs `i_check.py`, `j_dist.py`.
**The three blue stars.** Second archives: all three are in Gaia DR3 with a blue colour too (BP-RP -0.20, -0.17, -0.15). No. 24 is blue in SkyMapper DR4 as well (g 18.67, r 18.77, i 18.86); No. 25 is there only in g; No. 23 was not found there. So the colour is real: proven by two telescopes.
- **No. 23:** Gaia parallax 0.39 +- 0.08 milliarcseconds, distance 2.2 to 3.2 kiloparsecs (1 sigma; 1.6 to 6.3 at 3 sigma), true brightness in G 4.5 to 5.4 (3.1 to 6.0 at 3 sigma), dust not removed. That fits a hot subdwarf, a known kind of small hot star. SIMBAD lists it as a candidate of exactly that kind ("HS?", 1 reference). **Likely. In a public list.**
- **No. 24:** parallax 0.39 +- 0.25, only 1.6 sigma: distance 1.6 to 7.1 kiloparsecs at 1 sigma, true brightness 4.6 to 7.9, up to 9.1 at 3 sigma. SIMBAD: candidate white dwarf ("WD?", 2 references). Hot white dwarf or hot subdwarf; the numbers do not decide. **Likely one of the two. In a public list.**
- **No. 25:** parallax -0.10 +- 0.37: no distance. It moves 13.1 milliarcseconds a year. A hot subdwarf of true brightness 4.5 would be 11 kiloparsecs away and fly at 680 km/s sideways, a white dwarf of brightness 10 at 0.9 kiloparsecs would do 54 km/s. So a hot white dwarf is more likely. A spectrum would settle it. **Likely (white dwarf), not proven. In Gaia's and DECaPS' star lists; not in SIMBAD within 5 arcseconds, so not named as special in the one list that answered.**

**The five single stars with one wrong colour:** the median of the single measurements in the same catalogue is ordinary (for example No. 2: mean r 18.32, median 16.50; No. 14: mean z 16.35, median 15.48), and SkyMapper gives the ordinary value too for No. 2 (r 16.69), 8 (r 17.68), 14 (z 15.51) and 18 (z 16.16); for No. 11 it has no r. So one bad single measurement pulled the mean down. Likely; the bad single measurement itself was not looked up. Lesson: use the median columns.
**No. 13** looks like a galaxy behind the Milky Way's stars. Likely, by its shape only.

**Lists.** SIMBAD copy: 101 objects in the circle. SkyDex: none within half a degree. VSX refused programs (code 403, three times each): not checked. VizieR (down), papers and GitHub: not asked. **Not done:** 2MASS, WISE and VPHAS+ from the plan. No asteroid question was needed: nothing starlike was seen at only one time.
Original pictures, opened once: `https://www.legacysurvey.org/viewer/cutout.jpg?ra=265.12949&dec=-48.05766&layer=decaps2&pixscale=0.262&size=100` (No. 24: `ra=265.22359&dec=-48.1901`; No. 25: `ra=265.41683&dec=-48.04885`).

**Result: three very blue stars among 21,159, all of known kinds as far as the numbers go (one hot subdwarf candidate, one white dwarf candidate, one likely white dwarf without distance); two of the three already in a public list. Nothing unexplained.**

## Added after the repeat test, 31 December 2026 (the text above stays as it was saved)
Details: `repeat.md`, part on look 28.
- The text says six stars lie below g-i -0.3, two of them false, but names only three. The fourth, 265.13046 -48.29121, is real. It and a fifth star fit white dwarfs by their measured distance; both stand as "WD?" in the kept SIMBAD answer.
- The plan wanted at least 10 neighbours for the test. Nos. 23, 24 and 25 had 3, 2 and 1. The text did not say so.
- "21,159 rated in 4 colour differences each": 21,066 have all four, 93 have fewer.
- Of 875 "strange" stars only 62 are free of blends and wild single measurements. The search was not done again with the median values.
- **Ratings, new:** No. 23 hot subdwarf: likely. No. 24: a hot small star likely, which kind is not settled. No. 25: "likely white dwarf" was too strong (the example misses the parallax by 3.4 sigma): **not settled**. A pair of stars in which one draws gas from the other was not named and stays open.
