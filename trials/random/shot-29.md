# Shot 29 · Pan-STARRS or Legacy Survey pictures: what is too regular

> **Working notes, not checked by an astronomer.** The page corrected some of them; if they differ, the page counts.

Place (drawn): RA 313.9784, Dec -37.3468. Drawn kind of data: "Pan-STARRS or Legacy Survey pictures". Drawn way: "what is too regular". Rules: version 2 and the record rules.

## Plan (saved before the first question to an archive)
- **Data.** Pan-STARRS stops at declination -30. So Legacy Survey DR10: colour pictures of the circle in 9 pieces, single-colour pictures of the chosen places, and its object catalogue (Astro Data Lab). If DR10 does not reach here: the next kind in `draw.py`, radio.
- **Question.** Is something here more regular than chance: a row with equal steps, a ring, equal brightness, a repeating pattern in the picture itself?
- **Selection.** All catalogue objects within 0.2 degrees, brighter than 22 in r.
- **Three searches, fixed now.** (a) Rows: at least 5 objects on a line with equal steps of 5 to 60 arcseconds, each within 1 arcsecond of its place. (b) Rows of at least 4 with equal steps, within 1 arcsecond, and equal brightness within 0.3 magnitudes in r. (c) Rings: at least 8 objects within 1 arcsecond of a circle of 5 to 30 arcseconds radius, with angles spread evenly (largest gap below 90 degrees).
- **Chance.** The same three searches in 100 artificial skies with the same number of objects and the same brightnesses at random places (seed 29). A row or ring counts only if the real sky has more of them, or a longer one, than 95 of the 100.
- **Pattern in the picture.** For each of the 9 pieces, in g, r and z: the repeating waves of the picture (two-dimensional Fourier transform), with objects covered. Sharp points above 8 times the local scatter are listed.
- **By eye.** The 9 pieces; the 10 best rows, 10 best equal-brightness rows, 10 best rings (or as many as there are) and 30 random places (seed 29). Every one gets a line in `eye.csv`.
- **What counts as odd.** Above chance as defined, or a repeating pattern that is not the known pattern of the camera or of the picture's making. At most three.
- **Then.** Boring reasons (satellites, camera readout, spikes and ghosts, the catalogue cutting one galaxy into pieces); second archive (DSS, SkyMapper, Gaia); then the lists.

## First look (saved before any check)
**Which data.** Legacy Survey DR10 reaches this place in g, r and i. The z picture I loaded (one small place) is empty.
**Really looked at.** The whole circle in 9 colour pieces; 18 Fourier pictures (9 pieces, g and r); 3 rings from the search, 10 places I picked by eye and 30 random places (43 small pictures, one line each in `eye.csv`); 6 empty rectangles; one place in 4 single colours. Programs `a_get.py` to `h_eye.py`, tables `rings.csv`, `rows.csv`, `waves.csv`, `patches.csv`, `empty.csv`, pictures in `data/random/s29/`.
**Tried.** 2,827 objects brighter than r = 22 in 3 searches (rows, equal-brightness rows, rings), each also in 100 artificial skies; 18 Fourier pictures.

**Changes to the plan, made before this first look was saved, because a test with planted things failed** (`d_test.py`, `noise.txt`):
- Rings: the search with centres every 2 arcseconds did not find a planted ring. It was repeated with centres every 1 arcsecond (`b2_rings.py`): 20 of 20 planted rings found.
- Fourier: the planned limit of 8 was useless on my scale; pure noise reaches 2.61 to 2.78 in 12 tries. Limit now 2.95; a planted wave of 0.02 times the noise per pixel gives 3.1.
- z was left out of the Fourier search to save download.

**Numbers.** Rows of 5: none. Equal-brightness rows of 4: none. (A planted row of 6 was found.) Rings: 3 with 8 members. Artificial skies: 12 of 100 have as many or more; with real places shifted by up to 60 arcseconds, 10 of 100. Not above chance.

**Odd things, three:**
1. **Empty rectangles that are all the same size.** Pixels exactly zero, sharp straight edges. In r two complete ones: 43.2 x 54.6 arcseconds at 314.04625 -37.26031 and 42.0 x 54.6 at 313.84707 -37.1773 (pixel 0.6 arcseconds). In g 43.2 x 37.8 at 314.04721 -37.26285 and 42.0 x 45.6 at 313.85153 -37.42672. Two more in r touch the edge of my piece. All four lie at only two values of RA.
2. **A fine wave in the g picture**, period 1.52 arcseconds, wave running almost exactly east-west: 4 neighbouring points in piece 2 (highest 3.6) and 3 in piece 3 (highest 3.3), at nearly the same place in both Fourier pictures; none in the other 16. Compared with the planted waves its strength is about 0.02 to 0.03 of the noise in one pixel.
3. **A dark diamond with straight edges**, about 12 arcseconds across, at 314.1206 -37.3454, about 30 arcseconds south of the brightest star of the circle. Only in colour i, not in g and r.

## Checks (added afterwards, first part unchanged)
Programs `i_check.py`, `j_wave.py`, `k_exp.py`.
1. **Empty rectangles: gaps between the camera's chips.** Proven for the one I followed: at 314.04625 -37.26031 the survey's own list of exposures has none in r (1 in g, 2 in i), at a place beside it 3 in r. The size fits too: the DECam gaps are 201 and 153 pixels, about 53 and 40 arcseconds (from a search result quoting the observatory's page; the page itself did not open, so not read by me). A rectangle of 40 x 53 remains where a long gap and a cross gap meet and no other exposure fills it. For the other rectangles: likely. Known, boring.
2. **The fine wave is really in the data, cause not settled.** The same piece of sky (367 arcseconds wide, across pieces 2 and 3) was loaded at 0.262, 0.45 and 0.6 arcseconds per pixel: every time the highest point is the same wave, 0.654 to 0.657 waves per arcsecond east-west (period 1.52 to 1.53 arcseconds, 5.8 camera pixels), 3.3 to 3.5 on my scale, where pure noise with the same cover gives 2.6 to 2.7. So it does not come from resizing the picture. It is only in g, not in r. It runs along the direction of the bright stars' overflow streaks, that is along the reading direction of the chips. That suggests a weak electric hum during reading in one of the three g exposures there (448133, 448134, 658012). **Likely the camera, not shown:** the single exposures come only in pieces of 200 pixels from the viewer, too small to see so weak a wave, and whole exposures were too large to load. Four small pieces (131 arcseconds) showed nothing for the same reason. No second telescope was asked: a wave of 2 to 3 % of the noise cannot be seen in SkyMapper or DSS (my judgement, not tried). **Left for the second look (rule 10).**
3. **The dark diamond is not in the single pictures.** The two i exposures at this place (657948 and 659242) show even sky there; only the combined picture has the diamond. Proven that it is made when the pictures are combined; which step does it was not found out. It does not count (rule 2).

**Lists.** SIMBAD copy at Harvard answered (raw answer kept): the galaxy with the faint outer arc is LEDA 625020, the face-on spiral 2MASX J20560050-3729109. SkyDex: none within half a degree. VSX refuses programs, VizieR is down, papers and GitHub not asked for this kind of thing: not checked. In a public list before? The gaps: yes, in the camera's description. The wave and the diamond: none found, but I searched no list of picture faults, so not checked.
**Not done:** DSS, SkyMapper and Gaia from the plan; Fourier pictures in z (no data) and i.
Original pictures, opened once: `https://www.legacysurvey.org/viewer/exposures/?ra=314.04625&dec=-37.26031&layer=ls-dr10` (rectangle), `https://www.legacysurvey.org/viewer/cutout.jpg?ra=314.12061&dec=-37.34541&layer=ls-dr10&pixscale=0.167&size=300` (diamond) and `https://www.legacysurvey.org/viewer/cutout.fits?ra=313.89454&dec=-37.20513&layer=ls-dr10&pixscale=0.262&size=1400&bands=g` (wave).

**Result: no rows or rings above chance. Three too regular things, all in the pictures and not in the sky: chip gaps (proven), a diamond made by combining (proven), a very weak wave in g (likely the camera, cause not settled).**
