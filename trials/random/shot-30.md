# Shot 30 · Pan-STARRS or Legacy Survey pictures: the strangest colour

> **Working notes, not checked by an astronomer.** The page corrected some of them; if they differ, the page counts.

Place (drawn): RA 91.7855, Dec -15.1970. Drawn kind of data: "Pan-STARRS or Legacy Survey pictures". Drawn way: "the strangest colour". Rules: version 2 and the record rules.

## Plan (saved before the first question to an archive)
- **Data.** Pan-STARRS DR2 (reaches to declination -30): colour pictures and single-colour pictures from the picture server in Baltimore (MAST), and its catalogue of mean brightness in g, r, i, z, y. If it does not answer: Legacy Survey DR10.
- **Question.** Which object in the circle of 0.2 degrees has the strangest colour?
- **Selection.** Everything in the circle with mean point brightness in at least 4 of the 5 colours, at least 3 measurements in each used colour, error below 0.05, magnitude 14 to 20.5 in r. (Lesson from shot 28: a mean of very few single measurements can be spoilt by one.)
- **Measure.** As in shot 28: for each colour difference (g-r, r-i, i-z, z-y) the usual value is the running median of the 300 stars nearest in g-i; distance = difference divided by the larger of error and usual scatter. An object passes with two differences beyond 4, or one beyond 10. Listed: the 20 greatest sums, the 5 bluest and 5 reddest in g-i. That is 30 extremes. And 30 random (seed 30).
- **By eye.** All 60 in small colour pictures, the 30 extremes also in the 5 single colours, and the whole circle in 9 pieces. One line each in `eye.csv`.
- **Raw check before the first look is closed (rule 2).** Own round-aperture brightness in the pictures, corrected with the neighbours; the colour must stay strange.
- **What counts as odd.** Strange in the catalogue and in my own measurement, and not explained at sight by a touching neighbour, an overexposed star, a gap or a galaxy of usual shape and colour. At most three.
- **Then.** Boring reasons; second archive (Legacy Survey, SkyMapper, Gaia, 2MASS, WISE); an asteroid question for anything seen in one colour only; then the lists.

### Changes to the plan (before the first look; reason and time)
Written at the clock time of this commit. The picture server gives JPG cut-outs, but every FITS cut-out failed with "FITS file not found" (13 colours of 3 objects, up to three tries each, and two other forms of the question). Whole picture files are 67 megabytes each, too large. The Legacy Survey viewer answered with an error too. So:
- **Raw check (rule 2)** is done with the single measurements (each exposure) of the Pan-STARRS DR2 detection table instead of my own aperture on the pictures. The rule allows "the raw picture or the single measurements".
- **Single-colour FITS pictures** are replaced by two JPG colour pictures per extreme (y,i,g and z,r,g).
- The circle lies across the edge of two picture files; pieces 4, 5 and 6 are loaded from both.

## First look (saved before any check)
**Really looked at.** 9 colour pieces of the circle (y,i,g), pieces 4 to 6 joined from two files; 88 % of the circle is in them, the rest is white because it lies on a third picture file that I did not load. 60 objects in small colour pictures, the 30 extremes in two colour versions (90 small pictures), one line each in `eye.csv`. Single measurements of all 30 extremes (`single.csv`). Programs `a_get.py` to `e_eye.py`, pictures in `data/random/s30/`. The catalogue covers the whole circle.
**Tried.** 1,440 objects, 1,294 with at least 4 good colours, 1,130 with g and i rated in 4 colour differences each. 11 passed the limit of the plan; none was beyond 10 in one difference. The table of 20 was filled with the next 9.

**Odd things, three** (the three greatest sums; all single, round and clean in the pictures; the median of the single measurements gives the same colours):

| No. | RA | Dec | g | r | i | z | y | g-i | g-r, r-i, i-z, z-y from single measurements | number g/r/i/z/y |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 91.89297 | -15.15153 | 17.41 | 17.35 | 17.37 | 17.40 | 17.34 | +0.04 | 0.08, -0.02, -0.04, 0.08 (+- 0.01 to 0.02) | 10/10/21/11/16 |
| 2 | 91.64834 | -15.09120 | 17.24 | 17.06 | 17.03 | 17.00 | 16.93 | +0.21 | 0.19, 0.03, 0.02, 0.08 (+- 0.01 to 0.02) | 10/10/14/9/12 |
| 3 | 91.84414 | -15.21099 | 21.29 | 19.84 | 17.93 | 17.03 | 16.60 | +3.36 | 1.39 +- 0.07, 1.90 +- 0.02, 0.90 +- 0.01, 0.43 +- 0.01 | 10/7/16/9/11 |

No. 1 is the bluest and No. 3 the reddest of the 1,130 rated objects. But all three lie on the straight continuation of the ordinary band of stars, one at each end. They are rare here, not off the band.

**Passed the limit, but explained at sight:** No. 6 is 8 arcseconds from an overexposed star; No. 11 is a pair that touches. No. 4, 5, 7 and 10 are weaker cases of No. 1; No. 8 and 9 weaker cases of No. 3. No. 24 has a wrong z because only one measurement stands behind it.
Seen in the pieces and not counted, because they are known kinds of light inside the camera: green and blue brushes and arcs in one colour each (for example near 91.92 -15.36 and 91.75 -15.22), stripes and burnt-out centres.

## Checks (added afterwards, first part unchanged)
Program `f_check.py`.
**Second archives:** all three are in Gaia DR3 (BP-RP 0.43, 0.58 and 3.32), and SkyMapper DR4 gives nearly the same colours (g-r 0.05, 0.14, 1.21; r-i -0.06, 0.02, 2.20; its colour filters differ a little from Pan-STARRS). The colours are real: proven.
- **No. 1 (bluest):** Gaia parallax 0.01 +- 0.07 milliarcseconds, so no distance; at 3 sigma it is farther than 4.2 kiloparsecs, and then its true brightness in G is 4.2 or brighter. It hardly moves (0.9 milliarcseconds a year). Gaia estimates about 8,200 degrees. A white star of type A or a similar old star far below the disc of the Milky Way. **Likely; the exact kind is not settled without a spectrum.**
- **No. 2:** the same kind of case: parallax 0.12 +- 0.07, farther than 3.0 kiloparsecs at 3 sigma, true brightness 4.6 or brighter, about 9,600 degrees by Gaia. **Likely.**
- **No. 3 (reddest):** parallax 4.78 +- 0.18, distance 0.19 to 0.24 kiloparsecs over 3 sigma, true brightness 11.8 to 12.3, motion 70 milliarcseconds a year, about 3,050 degrees by Gaia. 2MASS (J 15.2, H 14.7, K 14.2) and WISE see it normally bright. An ordinary small red dwarf star. **Proven as a small, near, cool star; the common kind.**
- By the way: No. 4, the faint blue one, is 0.14 to 0.25 kiloparsecs away with true brightness 13.2 to 14.5: a white dwarf, and SIMBAD has it as a candidate.

**Lists.** SIMBAD copy: 26 objects in the circle; No. 1, 2 and 3 are not among them within 5 arcseconds. All three stand in the general star lists (Gaia, Pan-STARRS, SkyMapper, 2MASS, WISE), none is named there as special. SkyDex: none within half a degree. VSX refuses programs, VizieR is down: not checked. Papers and GitHub: not asked. No asteroid question was needed: nothing starlike was seen at only one time.
**Not done:** own aperture in the pictures and single-colour pictures (server failed), Legacy Survey (error 500), the third picture file for 12 % of the circle.
**Correction to the first look:** the camera light I named is nearer to 91.90 -15.36 and 91.75 -15.21.
Original data, opened once: `https://catalogs.mast.stsci.edu/api/v0.1/panstarrs/dr2/mean.csv?ra=91.7855&dec=-15.197&radius=0.2` (all columns and limits in `queries.csv`); pictures: `https://ps1images.stsci.edu/cgi-bin/fitscut.cgi` with the values in `queries.csv`.

**Result: nothing strange. The three most extreme colours among 1,130 objects are two distant white stars and one ordinary red dwarf; none was named in SIMBAD.**
