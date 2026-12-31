# Shot 26 · radio: what moves differently from its neighbours

> **Working notes, not checked by an astronomer.** The page corrected some of them; if they differ, the page counts.

Place (drawn): RA 313.9901, Dec +10.1302. Drawn kind of data: "radio: VLASS, LoTSS or RACS". Drawn way: "what moves differently from its neighbours". Rules: version 2 and the record rules.

## Plan (saved before the first question to an archive)
- **Question.** The VLASS telescope photographed this piece of sky about every 32 months. Does any radio source shift, relative to the other radio sources around it?
- **Data.** VLASS Quick Look pictures (total light, 2 to 4 GHz), every epoch that exists here (1, 2, 3 and, if public, 4), cut out as 0.42 x 0.42 degrees from the Canadian archive CADC. If VLASS is missing: RACS, then LoTSS.
- **Selection.** Circle of 0.2 degrees, everything in it. Noise measured locally. A source is a peak of at least 5 times the noise in at least one epoch. On each source a bell shape (two-dimensional Gaussian) is fitted in each epoch.
- **Uncertainty of a place.** beam width / (2 x signal-to-noise) per axis, together with a floor taken from the scatter of the bright compact sources (0.1 arcseconds if there are too few to measure it). The common shift of all sources between epochs is taken out (median).
- **How many looked at.** All sources, one row of small pictures each, all epochs. If more than 60, the 30 most shifted and 30 random (seed 26). In addition 30 random empty places (seed 26) and the whole field of each epoch by eye.
- **What counts as odd.** (a) a shift above 4 times its uncertainty and above 0.4 arcseconds which goes on in the same direction in all epochs; (b) a source above 7 times the noise in one epoch and below 3 in another at the same place (it may have moved away); (c) a shape in the whole-field picture that changes place between epochs. At most three.
- **Then.** Boring reasons (side stripes of bright sources, stretched sources with two parts, noise); second archive: RACS, NVSS, and pictures in visible light; then the lists.

## First look (saved before any check)
**Really looked at.** 16 Quick Look cut-outs (4 sky tiles x 4 epochs: 27 October 2017, 29 August 2020, 11 February 2023, 24 November 2025). 7 radio peaks of at least 5 times the noise in at least one epoch, all 7 by eye in all 4 epochs (28 small pictures); 30 random empty places in 4 epochs (120 small pictures); the whole field in 4 epochs. Programs: `b_get.py`, `c_measure.py`, `d_pics.py`, `e_limits.py`; tables `sources.csv`, `random_places.csv`; pictures `src.png`, `rnd.png`, `field.png` in `data/random/s26/`.
**Tried.** 18 shifts measured (each source against epoch 2, where bright enough to fit), 7 x 4 brightnesses compared, 3 rules for "odd".

| No. | RA | Dec | peak in the 4 epochs (mJy/beam, +- 0.10 to 0.17) | shift epoch 1 to 4 (arcsec) |
|---|---|---|---|---|
| 1 | 313.85526 | +10.06482 | 0.72, 0.67, 0.59, 1.14 | 0.10 +- 0.28 |
| 2 | 313.86606 | +10.10870 | 0.47, 0.88, 0.63, 0.56 | 0.25 +- 0.43 |
| 3 | 313.95194 | +10.24415 | 4.04, 4.48, 4.39, 4.16 | 0.09 +- 0.15 |
| 4 | 314.01930 | +10.11991 | 0.47, 0.71, 0.78, 0.51 | 0.71 +- 0.47 |
| 5 | 314.03809 | +10.04821 | only epoch 2: 5.3 times the noise | not measurable |
| 6 | 314.08072 | +10.25430 | 10.25, 10.62, 10.57, 10.05 | 0.06 +- 0.14 |
| 7 | 314.13504 | +10.16410 | 3.81, 3.87, 3.38, 3.63 | 0.10 +- 0.15 |

**Nothing odd by the limits of the plan.** The largest shift is 2.5 times its uncertainty (No. 4, epoch 1; the limit was 4), in one epoch only. No source was above 7 times the noise once and gone in another. Nothing in the whole-field pictures changes place; the stripes are the usual pattern of the telescope and turn from epoch to epoch.
Only three sources were bright and compact enough to fix the common shift, fewer than the five the plan needs, so the floor of 0.1 arcseconds was assumed, not measured.
Below the limit, noted and not counted: No. 1 is about twice as bright in 2025 as in 2023; No. 5 is seen once at 5.3 times the noise. By chance alone about 0.3 such peaks are expected in four epochs.

## Checks (added afterwards, first part unchanged)
Nothing was odd, so there is nothing to explain. The seven sources were still compared once (`f_check.py`, `g_check.py`, `h_match.py`).
- **Second archive, RACS (Australian telescope, 0.9, 1.4 and 1.7 GHz):** No. 3, 6 and 7 are in all three catalogues, 0.1 to 1.2 arcseconds from the VLASS place. No. 2 is in the 0.9 GHz list, 5.1 arcseconds away. No. 1, 4 and 5 are not in RACS; they are fainter than what it normally lists here.
- **No. 1** lies on a galaxy of red brightness 17.2 in Pan-STARRS (within 0.4 arcseconds). A radio centre of a galaxy that becomes brighter is a known, common thing. Likely, not proven; the brightening itself is 0.55 +- 0.19 mJy between 2023 and 2025, about 2.9 times the error.
- **No. 2, 3 and 6** have a faint object in visible light at the place; for No. 4, 5 and 7 Pan-STARRS returned an empty answer (none found within 2 arcseconds).
- **No. 5:** most likely a noise peak; not in any second archive.
- **Lists:** SIMBAD (copy at Harvard) has 25 objects in the circle, none within 10 arcseconds of the seven. SkyDex: none within half a degree. NVSS: 4 entries in the circle (raw answer kept). VSX, papers and GitHub: not asked, because there was no odd thing. VizieR: not asked, down.
- **Not done:** the plan's visible-light *pictures*; the Pan-STARRS catalogue was used in their place.
- **Limit reached:** a steady motion of the three bright sources above about 0.06 to 0.1 arcseconds a year (3 sigma) can be excluded over 8.07 years. Real radio stars that move faster would have shown.

Original pictures: `https://ws.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/raven/files/nrao:VLASS/VLASS4.1.ql.T13t32.J205412+103000.10.2048.v1.I.iter1.image.pbcor.tt0.subim.fits?CIRCLE=313.9901+10.1302+0.21` (the other 15 addresses stand in `queries.csv`; each was opened once by the program).

**Result: nothing odd. 7 radio sources in 4 epochs over 8 years, none moves relative to the others.**
