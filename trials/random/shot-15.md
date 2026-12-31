# Shot 15 · 41.2172, +1.7447 · NEOWISE infrared over time · the strangest colour

> **Working notes, not checked by an astronomer.** The page corrected some of them; if they differ, the page counts.

## 1. Plan (saved before the first download)
**Question.** Which object within 0.2 degrees of this place has the strangest infrared colour, or a colour that changes strangely over the years?

**Data.** NEOWISE-R single exposures (IRSA, `neowiser_p1bs_psd`), all in the circle. For the older years the AllWISE multi-epoch table (`allwise_p3as_mep`) of the chosen ones.

**Thrown out first** (looking rules, version 2): the half-year step of NEOWISE. Measurements with `qual_frame` 0, or a mark in `cc_flags` for W1 or W2, are not used for numbers, but are counted.

**Measured for each object.** Detections within 3 arcseconds are one object, if there are at least 12. The middle W1 and W2 and the colour W1 minus W2 (all years), and the same for each visit (measurements within 10 days, at least 5). The error of a visit is 1.25 x 1.48 x middle deviation / square root of the number.
- Colour distance: difference from the middle colour of objects of the same brightness (steps of 0.5 mag), over the spread there.
- Colour change: spread of the visit colours against their errors (chi-square per visit).

**Looked at.** The 10 reddest, the 10 bluest, the 10 with the largest colour change, and 30 by chance (seed 15): a plot of W1, W2 and colour against time for each, and a picture (Legacy Survey or Pan-STARRS), by eye.

**What counts as odd.** A colour W1 minus W2 below -0.3 or above +0.8 at more than 5 errors, or a change of colour above 0.2 mag at more than 5 errors, still there in the single measurements and with only one object in the 6 arcseconds of the WISE beam. At most three.

**Expected by chance.** Quasars and very cool stars have red colours. Faint objects scatter widely near the limit (W1 about 15.5, W2 about 14.5).

Raw check: single measurements. Second archive: another telescope (Spitzer, SPHEREx, 2MASS, Legacy Survey pictures).
Programs in `data/random/s15/`, questions in `data/random/s15/queries.csv`.

### Changes to the plan, with time and reason
- 23:22. The planned "10 reddest" are all at the limit of the telescope (W1 about 16.4), where only the bright moments of W2 get a number, so every faint object seems red. They say nothing. Added (`d_extra.py`): the 10 objects that differ most from others of the same brightness, among those with 40 or more good measurements. The planned lists were looked at too.
- The planned "change of colour" has the same fault: the largest values are all at the limit, with five to ten measurements per visit, and error bars that come out too small by chance. None shows a change by eye.

## 2. First look (30 December 2026, 23:26, before any check)
**How much.** 279,273 single detections from January 2014 to January 2024; 21,584 not used for numbers (bad picture or a mark in W1 or W2). 2,177 objects with 12 or more detections; 124,233 detections belong to none (noise, asteroids, satellites). 668 objects have enough W1 and W2 numbers together; 346 have 40 or more. Looked at by eye: 10 reddest, 10 bluest, 10 changing, 10 unlike their equals, 30 by chance: 70 places, each with a picture and a time plot. Four lists were tried.

**The general picture.** Stars lie on a flat line at colour -0.1 to 0. Seven objects differ by more than 4 spreads from their equals: mostly galaxies. The bluest (-0.25) is a very bright star (W1 7.3), too bright for the detector. The 30 by chance: stars, small galaxies, and one that also came out as odd (number 3 below).

**Odd things** (`look_unlike.png`, `odd3.png`, numbers from `e_visits.py`)
1. **A galaxy seen from its edge that glows too red.** 41.16670, +1.75789. W1 14.008, W2 13.311, colour +0.707 (error 0.010), 220 measurements in 20 visits. Normal galaxies here have about 0.1 to 0.2. The colour is just below our limit of 0.8, but 7 spreads from its equals. It also seems to change a little: W2 from visit to visit by up to 0.33 mag, 4 times what the errors allow.
2. **A blue point that is very red in the infrared.** 41.28674, +1.76654. In the picture a small bright blue star; W1 15.670, W2 14.404, colour +1.248 (error 0.031), 209 measurements. Its W1 faded from about 15.5 to 15.9 between 2017 and 2020 and stayed low; the largest visit change is 0.54 mag.
3. **Almost nothing in the picture, but clear in the infrared.** 41.26321, +1.74944. Colour +1.141 (error 0.032), W1 15.638, W2 14.518, 199 measurements, steady. In the Legacy Survey picture only a very faint dark red spot.

## 3. Checks (30 December 2026, 23:33, after the first look was saved)
Programs: `f_checks.py` (other archives), `lists3.py` (in s11), `h_ned.py`, `g_links.py`.

1. **The edge-on galaxy that glows too red: warm dust around a hidden, feeding black hole in its middle. Likely.** It is a normal galaxy in visible light (Legacy Survey, SDSS) and DESI measured its redshift: 0.0765. The older AllWISE list says the same colour (0.77 +- 0.04) and is also bright at 12 micrometres (W3 9.92, W2 minus W3 3.2). Stars alone do not give that colour; a hidden black hole, seen through the dust of the edge-on disc, does. DESI calls the spectrum simply "galaxy", so the black hole itself is not proven. A strong burst of star making is the other choice.
2. **The blue point that is red in the infrared: a quasar. Proven.** SDSS and DESI both have its spectrum: quasar, redshift 1.340 (two DESI spectra). Quasars look just like this, and they change slowly.
3. **Almost nothing, but clear in the infrared: a galaxy, or a small group of galaxies, with a dust-covered black hole. Likely.** The Legacy Survey splits the faint red spot into four faint fuzzy sources within 3 arcseconds (r about 23 to 24.6), so it is no single cool star. AllWISE sees it clearly at 12 micrometres (W3 10.14 +- 0.08, W2 minus W3 4.3), the usual colour of dust-covered quasars far away. No spectrum: DESI and SDSS have none, Gaia does not see it. CatWISE gives a motion of 0.09 arcseconds per year at 5 errors; with several sources in one beam that number means little.

**Was it in a public list?** 1: yes, as a galaxy (SDSS, DESI, NED); as "hidden black hole": none found. 2: yes, as a quasar (SIMBAD: SDSS J024508.82+014559.6, 7 papers; SDSS; DESI). 3: only as a nameless infrared source (AllWISE, CatWISE, NED); as anything more: none found. SIMBAD (Harvard mirror) within 5 arcseconds for 1 and 3: none found. VSX: none for all. SkyDex copy: none at these places (one line with the same first digits is another object). GitHub: none. The Milliquas list of quasars at the slow VizieR mirror: no row for 3. Other lists of hidden quasars and papers: **not checked**.

**Result: 3 odd things, 1 proven, 2 likely, 0 unexplained.** Second archives: Legacy Survey for all, spectra for 1 and 2. For the infrared colour itself every number comes from the same satellite (WISE); Spitzer and SPHEREx were **not checked**.

**New camera effect, for the list:** near the limit of NEOWISE (W1 fainter than about 15.3) every object looks red and seems to change colour, because only the bright moments of W2 get a number. "The reddest" must be judged against objects of the same brightness.

**Links to the originals** (each opened once)
- 1: https://www.legacysurvey.org/viewer/jpeg-cutout?ra=41.1667&dec=1.75789&layer=ls-dr10&pixscale=0.262&size=256
- 2: https://www.legacysurvey.org/viewer/jpeg-cutout?ra=41.28674&dec=1.76654&layer=ls-dr10&pixscale=0.262&size=256
- 3: https://www.legacysurvey.org/viewer/jpeg-cutout?ra=41.26321&dec=1.74944&layer=ls-dr10&pixscale=0.262&size=256
- NEOWISE measurements: https://irsa.ipac.caltech.edu/ (table `neowiser_p1bs_psd`; the exact question is in `queries.csv`)
