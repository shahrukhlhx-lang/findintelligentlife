# Shot 17

> **Working notes, not checked by an astronomer.** The page corrected some of them; if they differ, the page counts.

RA 129.5285, Dec +34.7125 (J2000). Drawn data: ZTF light curves. Drawn way: "what moves differently from its neighbours".

## 1. Plan (saved 2026-12-30 20:02 UTC, before any download)

**Question.** Within 0.2 degrees, does anything shift its place, or change its brightness, in another way than the stars around it, in the ZTF pictures of 2018 until now?

**Data.** ZTF at IRSA, newest public release (the number is written down when IRSA gives it). The ready light curves carry only one fixed place per star, so motion cannot be read from them. So: the star lists of single ZTF exposures (psfcat), which give place and brightness for every star. Same field, same piece of the camera, r filter, seeing below 2.5 arcseconds, limit fainter than 20.3: four exposures from the first year, four from the middle, four from the last year (evenly picked in time, not by look). Then ready light curves for the picked stars. If ZTF has nothing here: the next kind on the list, Pan-STARRS or Legacy Survey pictures.

**Selection.** Every star in the circle found in at least 9 of 12 exposures, r between 13.5 and 19.5. For each exposure a shift, turn and stretch is fitted to all stars, so that only movement against the neighbours is left. Thrown out before the look (rules, version 2): Gaia RUWE above 1.4, a Gaia neighbour within 0.5 arcseconds, Gaia's false rhythms.

**Numbers and limits.** Straight-line motion of each star against the neighbours; error from the scatter around the line, but never below the usual scatter of stars of the same brightness. Brightness change between first and last year against the median of stars of like brightness. Also points seen in only one or two exposures (r brighter than 19.5): counted, the brightest five looked at (asteroids, camera faults).

**How many.** The 10 largest motions, the 10 largest brightness changes, 30 random stars (numpy seed 17), up to 5 passing points.

**What counts as odd.** Motion above 5 errors AND not the motion Gaia gives (difference above 4 errors); a star whose brightness goes another way than its neighbours by more than 5 errors in both the exposures and the ready light curve; a passing point that is no known asteroid and no camera fault. At most three.

**Limit on data.** 60 MB for this shot; every file's size is asked for before loading.

**Changes to the plan, 2026-12-30 20:18 UTC.** ZTF covers the place (3915 exposures; 321 good r exposures in field 664, camera 9, quadrant 1, from 2018-05-09 to 2026-04-16). IRSA's answers give no release number; "public on 30 December 2026". Gaia rows are DR3 (ESA; DR4 was asked with two old column names and failed). The five brightest passing points all lie on a bright star, so the 14 that lie away from bright stars were looked at too. One step added after seeing a grey band: that place in all 12 exposures (`a6_band.py`).

## 2. First look (saved 2026-12-30 20:18 UTC, before any check)

**What was looked at.** 12 star lists (4 from 2018-19, 4 from 2021-22, 4 from 2025-26). 319 stars judged, 304 kept, 15 thrown out by the Gaia rules (`a3_move.py`). Pictures: 19 passing points, 17 extremes, 30 random stars (seed 17), each in two exposures, and the band in 12: 144 cut-outs (`a5_pics.py`, `a6_band.py`). 53 places asked for ready light curves (`a7_lc.py`). **Tried:** 4 sortings (motion, difference to Gaia, brightness change, passing points) and the eye.

ZTF alone gives the motions of the stars well: against Gaia the usual difference is 2.2 and 1.8 mas/yr for stars brighter than 17.5, after a common offset of 1.9 and 4.9 mas/yr is taken away (`a4_more.py`). The ten fastest stars all move as Gaia says. No star changed its brightness against its neighbours by the limit in the plan; the two at the top of that list are places in the glare of a star of magnitude 8. 48 passing points: 34 at bright stars (within 35 arcseconds), 5 sharp single-pixel hits and one short straight track (cosmic rays by their look, sharper than any star), 4 pieces of a neighbour star, 4 on one grey band.

**Odd thing 1. A grey band that is there on two nights and not on ten.** Middle at RA 129.667, Dec +34.586. Exposures of 2018-11-08 (59 x 14 arcseconds, 16.0 counts per pixel above the sky, noise 5.6) and 2019-04-25 (70 x 14 arcseconds, 25.6 counts, noise 6.4). Smooth, flat, with straight upper and lower edges and a round eastern end, lying along the camera rows. Both times at the same place in the sky, within 2 arcseconds, 5.5 months apart. In the other ten exposures of 2018 to 2026 there is nothing wide there.

**Odd thing 2. A star that ZTF and Gaia move differently.** RA 129.42233, Dec +34.81673, r 16.06, 12 measurements. ZTF minus Gaia: +6.1 and +3.0 mas/yr, error 1.7 each: 4.4 errors as measured by the plan, 4.0 after the common offset is taken away. One such star in 266 is a weak sign. Its brightness is steady (1719 points, scatter 0.013, given error 0.013 mag).

Nothing else passed the limits.

## 3. Checks (added 2026-12-30 20:25 UTC; the first look above stays as it was saved)

**Not checked:** VizieR (404 and a circle of redirects).

1. **Grey band: likely made in the camera; what makes it is not settled.** 84 further exposures were measured at the same place (`b1_band.py`: 40 x 8 arcsecond box, "band" = above 8 errors). In field 664 it is there in 8 of 21 exposures between May 2018 and 1 May 2019 and in 0 of 19 later ones. In the other two fields, where the same place of the sky falls on another part of the camera, it is there in 0 of 44, also on the same night: on 2018-11-08 field 664 has it at 11:08 (38 errors) and field 665 does not at 11:55 (-1 error). A thing in the sky would show in both. It comes and goes within one night (2018-11-10: no at 09:18, yes at 10:44), in green and in red. Second archives: Legacy DR9 and SDSS DR17 show nothing there (`b2_band_second.png`). The ZTF notes warn that "there is no guarantee that all flavors of ghosts, cross-talk, bright-star CCD-bleed artifacts and bad-pixels were tagged" ([version 1.3, section 2.3](https://web.ipac.caltech.edu/staff/fmasci/ztf/extended_cautionary_notes.pdf)); this exact band is not described on the pages I read (1 to 6). My guess, only a guess: light or charge from a bright star elsewhere on the camera. SIMBAD, VSX, SkyDex: none found at the place.
   Link: [ZTF exposure of 2019-04-25, 5 arcminutes](https://irsa.ipac.caltech.edu/ibe/data/ztf/products/sci/2019/0425/152326/ztf_20190425152326_000664_zr_c09_o_q1_sciimg.fits?center=129.667,34.586&size=300arcsec&gzip=false)
2. **The star with two motions: weak, most likely chance or a small camera error.** Gaia DR3 711458588099597824: RUWE 1.00, so Gaia sees one quiet star; motion 0.53 +- 0.05 and -9.35 +- 0.04 mas/yr. CatWISE2020 (-16 +- 10, -31 +- 11 mas/yr) does not support ZTF's direction. Among 266 stars the ZTF errors have a longer tail than pure chance; it is the only one at 4 errors and the next has 3.2. SIMBAD, VSX, SkyDex, GitHub: none found; NED only as an infrared source.
   Link: [Legacy picture](https://www.legacysurvey.org/viewer/cutout.jpg?ra=129.42233&dec=34.81673&layer=ls-dr9&pixscale=0.27&size=220)

**For repeating.** Everything is read from inside the folder. The program `a3_move.py` stopped with an error on its first run and was corrected before any result was seen.

**Result: two odd things, none unexplained as a thing in the sky: a grey band made in the ZTF camera (its cause not settled) and one weak disagreement about a star's motion.**

## Corrections after the repeat test, 31 December 2026 (the text above stays as it was saved)
- **One passing point had not been judged.** 129.66273, +34.66742, r 19.04, only on 2019-04-25 at 03:39 UTC, shaped like a star. The plan asked for a check against known asteroids; it was not done and the text did not say so. Now asked (SkyBoT, seen from Palomar): **the known asteroid (52736) 1998 HA61, 0.8 arcseconds away, expected brightness V 19.3. Proven.** Program: `second-17/asteroid.py`.
- "4 pieces of a neighbour star": it is 3; the fourth point is this asteroid.
- "84 further exposures": 82 are new. Two are the ones in which the band was found. In the new ones of field 664 up to May 2019 the band is in 6 of 19, not 8 of 21.
- "Between May 2018 and 1 May 2019": the first exposure with the band is from 1 November 2018 in Codex's list and 4 November 2018 in ours.
- The band lies in the pixel row of two bright stars at the edge of the chip: `outside/second-look/looks-17-18/result.md`. Rating still "likely".
