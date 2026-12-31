# Shot 16

> **Working notes, not checked by an astronomer.** The page corrected some of them; if they differ, the page counts.

RA 180.2996, Dec -32.8667 (J2000). Drawn data: Hubble or Euclid pictures. Drawn way: "what moves differently from its neighbours".

## 1. Plan (saved 2026-12-30 19:30 UTC, before any download)

**Question.** Within 0.2 degrees of this place, does anything move in another direction or faster than the things around it?

**Data.** First MAST is asked which Hubble or Euclid pictures lie within 0.2 degrees (release: whatever MAST serves today; Euclid also at IRSA). Movement needs two pictures of the same spot at least one year apart.
If there is no Hubble or Euclid picture, the next kind on the list in draw.py is taken. Hubble is the last on the list, so the list starts again at its top: Gaia DR4 light curves. The source table comes from Gaia DR4, or from DR3 if DR4 cannot be reached, and the release is written down.

**Selection.** All Gaia sources in the circle. Thrown out before the look (rules, version 2): RUWE above 1.4 or not given, a neighbour within 0.5 arcseconds, rhythms of 31.4, 15.6 and 8.14 days (2%). Sources without a measured motion cannot be judged and are only counted.

**Numbers and limits.**
- Neighbours: the 30 nearest kept stars on the sky that are within 1.5 magnitudes. Difference to their median motion, divided by their spread (1.48 MAD) joined with the star's own error.
- Speed across the sky, 4.74 x motion / parallax, only where parallax is more than 5 times its error. Odd if above 300 km/s.
- Pairs that move together: separation below 60 arcseconds, motion above 15 mas/yr, motion equal within 3 errors, parallax equal within 3 errors.
- Light curves (G) of the extremes and of the random stars: a star that gets brighter or fainter in a way its neighbours do not.

**How many.** The 12 most extreme in motion, all pairs, and 30 random stars (numpy seed 16), each as a picture of the sky at two dates and, if it can be had, as a light curve.

**What counts as odd.** A motion more than 10 spreads from the neighbours that is not simply a near star; a speed above 300 km/s; a motion that the pictures of two dates contradict; a pair moving together in which one partner looks wrong for the common distance; a light curve that steps, fades or flares by more than 5 errors in more than two measurements. At most three things.

**Limit on data.** 60 MB for this shot.

**Changes to the plan, 2026-12-30 19:46 UTC.** MAST: no Hubble and no Euclid picture within 0.2 degrees (0 rows, complete). IRSA: no Euclid picture within 0.8 degrees. So the next kind: Gaia DR4. The ESA archive failed for DR4 (my first question also named two columns DR4 does not have; the corrected one got 503 three times), so the source table and the G light curves come from the public DR4 file store, needed columns only. Light curves of 126 of the 1531 sources lie in two other file pieces of 19 and 26 MB; these were not fetched, to stay in the limit ("not downloaded" in the pictures). The rhythm part of the rules was not needed: no rhythm was searched.

## 2. First look (saved 2026-12-30 19:46 UTC, before any check)

**What was looked at.** 1531 sources, 1452 with a motion, 1396 kept (53 thrown out for RUWE, 19 for a close neighbour, some for both; `a2_motion.py`). 65 different selected objects at most, 191 single sky pictures (`pics.py`, `pics2.py`: 12 extremes plus the fastest star, 30 random with seed 16, 11 pairs), one sheet of motions, and four sheets of light curves (`a3_lc.py`); 1224 light curves were ranked by scatter.
**What was tried.** 5 sortings: motion against neighbours, speed, pairs, light-curve scatter, and the eye on the pictures. 12 stars scored above 10; most are simply near red dwarfs, and those do not count (plan).

In all pictures of two dates the stars bright enough for the old plates lie where Gaia says they were in 1975 and 1991. Pairs: 11, none with a partner that looks wrong; one faint partner (3466459037926337792) sits in the light of a brighter star.

**Odd thing 1. A star going very fast.** Gaia DR4 3466440105711540608, RA 180.32286, Dec -32.94792, G 16.72, BP-RP 0.96, 751 G measurements. Motion 83.96 +- 0.02 mas/yr, parallax 0.716 +- 0.042 mas. Speed across the sky 556 km/s; over the whole distance range (3 errors either way, 1186 to 1698 pc) 472 to 676 km/s (`a5_numbers.py`). Light curve quiet. The plates of 1975 and 1991 show the shift.

**Odd thing 2. A faint fast mover without a distance.** 3466438937480143744, RA 180.41208, Dec -32.91365, G 21.01, no colour, 117 measurements. Motion 63.6 +- 1.1 mas/yr, parallax -0.04 +- 2.35 mas, so the distance is unknown: 30 km/s at 100 pc, 302 km/s at 1000 pc. There is a red point in the Legacy picture.

**Odd thing 3. A point that brightens steadily while its neighbours do not.** 3466436596722446464, RA 180.37566, Dec -33.00972, G 19.57, motion 0.1 mas/yr. 83 measurements: from 0.755 of its middle brightness (days 2700 to 2950, 15 measurements) up to 1.766 (days 3450 to 3700, 8 measurements), middle error 0.021. More than a factor of two in about two years, still rising at the end. Gaia's own table, which I had open while sorting, calls it AGN.

Pictures: `data/random/s16/a2_motion.png, a3_*.png, a4_*.png`.

## 3. Checks (added 2026-12-30 20:02 UTC; the first look above stays as it was saved)

**Not checked:** VizieR (Harvard sends the question back to itself, Strasbourg 404, four other copies silent); the NOIRLab source catalogue (timed out twice, then stopped); SIMBAD for thing 3 (no answer).

1. **Fast star: the motion is proven, the kind of star is likely ordinary.** Second archive: CatWISE2020 (infrared satellite) finds -52 +- 13 and -74 +- 15 mas/yr, Gaia -46.3 and -70.1. The plates of 1975 and 1991 agree. The boring reason: a star of the Milky Way's old halo that does not turn with the disc, so much of the 556 km/s is our own motion with the Sun. Seen from the centre of the Milky Way the smallest possible speed is 417 km/s (334 to 535 over the distance range; its line-of-sight speed is not recorded; `b2_frame.py`). The local escape speed is 528 +24/-25 km/s ([Deason and others 2019](https://arxiv.org/abs/1901.02016), abstract read). So it can be bound; whether it is needs its line-of-sight speed. Already public as a source in Gaia and NED (WISEA J120117.48-325651.7), without a remark on its speed there. SIMBAD, VSX, SkyDex, GitHub: none found.
   Links: [Legacy picture](https://www.legacysurvey.org/viewer/cutout.jpg?ra=180.32286&dec=-32.94792&layer=ls-dr10&pixscale=0.27&size=220), [plate of 1975](https://archive.stsci.edu/cgi-bin/dss_search?v=poss2ukstu_blue&r=180.32286&d=-32.94792&e=J2000&h=1&w=1&f=gif&c=none)
2. **Faint fast mover: likely a cool dwarf star.** CatWISE2020: -90 +- 39 and -57 +- 46 mas/yr; it agrees with Gaia (-42.0, -47.8) but is weak by itself. W1 16.73, 4.3 magnitudes brighter than in G: red, as a small cool star. Distance and speed stay unknown (30 km/s at 100 pc, 302 at 1000 pc). SIMBAD, VSX, SkyDex, GitHub: none found. NED: WISEA J120138.95-325448.2, no type.
   Link: [Legacy picture](https://www.legacysurvey.org/viewer/cutout.jpg?ra=180.41208&dec=-32.91365&layer=ls-dr10&pixscale=0.27&size=220)
3. **Brightening point: likely a known kind, an active galaxy.** Gaia DR4 lists it as AGN. CatWISE: W1-W2 is 0.93, red as active galaxies are. NEOWISE: W1 goes from 15.33 +- 0.04 and 15.32 +- 0.04 (2019) to 14.96 +- 0.03 and 15.05 +- 0.03 (2024), so a second archive sees it brighten too (22 half-year visits, 252 exposures, `b3_neo.py`). Already in a public list: Gaia DR4. Milliquas, VSX, SkyDex, GitHub: none found. NED only as WISEA J120130.18-330034.3. No spectrum seen by me.
   Links: [Legacy picture](https://www.legacysurvey.org/viewer/cutout.jpg?ra=180.37566&dec=-33.00972&layer=ls-dr10&pixscale=0.27&size=220), [Gaia DR4 light-curve file, row group 0](https://gaia-dr4.eu-1.cdn77-storage.com/Gaia/gdr4/Photometry/EpochPhotometry/data/region=6000/sector_001/EpochPhotometry_6000_001_014.parquet)

**For repeating.** The public DR4 files are read by byte ranges; only the rows of our circle are kept (`raw/gaia_dr4.csv`, `raw/lc.npz`), not the bytes. The list of DR4 files (`epsizes.txt`) and the SkyDex copy are now inside the folder. `g_bulk.py` first read that list from outside; changed to the inside copy, same SHA-256. **A fault of mine against rule 4:** I deleted four answers of failed questions (two Milliquas error messages, two web pages from the Legacy catalogue) instead of keeping them; their questions stand in `queries.csv`.

**Result: three odd things, none unexplained: a fast halo star, a faint cool dwarf without a distance, a brightening active galaxy.**
