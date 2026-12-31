# Shot 21 · X-rays · the strangest shape or pattern

> **Working notes, not checked by an astronomer.** The page corrected some of them; if they differ, the page counts.

Place: 131.0582, -70.4024, circle of 0.2 degrees. Drawn data: "X-rays: eROSITA, Chandra or XMM". Looking rules version 2 and the record rules.

## Plan (written 2026-12-30 19:50 UTC, before the first data download)
So far only availability was asked (data/random/s21, a_avail.py to d_dir.py): the lists of XMM, Chandra and ROSAT pointings within 0.5 degrees are empty, eROSITA has the tile 129159, Swift has pointings close by. The German eROSITA server did not answer; the copy at HEASARC (NASA) does.

- **Question:** which X-ray source, or pattern of X-ray light, in this circle has the strangest shape?
- **Data:** eROSITA-DE DR1 (eRASS1), event list em01_129159_020_EventList_c010.fits.gz from HEASARC, 53 MB. Every photon with place, energy and time.
- **Selection:** photons of 0.2 to 5.0 keV, all seven telescopes, good time and flag as delivered, inside 0.2 degrees (a margin of 0.03 degrees only for drawing).
- **Pictures:** 4 arcsecond pixels, smoothed with a Gaussian of 12 arcseconds, in 0.2-0.6, 0.6-1.0, 1.0-2.3, 2.3-5.0 keV and all together; one picture of place against time.
- **Objects:** blobs found by my own program: photons within 30 arcseconds against a ring of 60 to 120 arcseconds, chance of a background peak below 1 in 100,000 (Poisson). For each: photons, background, elongation and width (from photon places, uncertainty by 1000 redraws, seed 21), share of hard photons, spread over time.
- **What I look at with my eyes:** the whole field in all bands, and a cut-out of every blob, at most 30, drawn by seed 21 if there are more. If fewer than 30, empty places drawn by seed 21 fill up to 30.
- **What counts as odd:** wider or longer than a point by more than 3 sigma, or a line, ring, arc or cluster of photons which the eye sees and which has a chance below 1 in 1000 after counting the tries; or a blob made of photons from one single scan (less than 100 seconds) out of many scans.
- **Second archive:** Swift XRT pointing near by (HEASARC). The eROSITA catalogue (erass1main) is a list from the same photons and is opened only after the first look is saved.

## First look (written 2026-12-30 20:01 UTC, before any check)
- **Really looked at:** the whole field in five bands (pic_field.png), 30 cut-outs: all 9 blobs and 21 empty places (pic_cuts.png), and one wide smoothing in two bands (pic_glow.png). 3705 photons of 0.2-5 keV, 47 scans, 7.7 days (27 December 2019 to 23 January 2020 is the span of the whole tile).
- **Tried:** 9 blobs times width, length and time; 5 bands; for the wide glow 3 circle sizes in 3 bands. The wide search was **not in the plan**: I made it after my eye saw the glow.
- **One odd thing. 1: a wide, weak glow without a point in it.** Middle 131.266, -70.479 (uncertain by about 1 arcminute, a guess by eye), about 200 arcseconds in radius, longer from upper left to lower right. 0.6-2.3 keV: 168 photons inside 200 arcseconds, 69 +- 15 more than the ring of 200 to 400 arcseconds gives (4.7 sigma). In a circle of 150 arcseconds: 112 photons against 54.9 expected; none of 1000 made-up skies had such a peak anywhere. The hard band (2.3-5 keV), my control, shows nothing there (24 against 22.2). It comes from many scans, not from one.
- **Looked at and not odd:** blob 4 (130.8094, -70.3969; 26 photons) is 1.87 +- 0.30 times longer than wide, 2.9 sigma: just under my limit. The other 8 blobs look like points. No blob comes from one scan (most photons in one scan: 6 of 37).
- Programs: e_events.py, f_blobs.py, g_glow.py, h_excess.py. Seed 21.

## After the look (written 2026-12-30 20:17 UTC)
**Correction to a number above:** the kept program h_excess.py gives 69 +- 14 photons (4.9 sigma), not 69 +- 15 (4.7 sigma). My first number was worked out by hand while writing.

**1, the wide glow**
- *Camera fault?* No sign of one. The photons come in 35 different scans, at most 12 in one; both halves of the time show it (1.75 and 1.46 times the ring around it). The hard band shows nothing.
- *Several faint points instead of one glow?* Partly. The eROSITA catalogue (erass1main at HEASARC) lists three weak points inside the ring: 1eRASS J084508.6-702950, J084444.9-702812 and J084525.5-702932 (11 to 14 photons each, likelihood 6.6 to 9.9, all with width zero). With circles of 30 arcseconds around them cut out, 52 +- 13 photons are left (3.9 sigma); with 45 arcseconds 42 +- 12 (3.4 sigma), but this cut was tried afterwards.
- *Second archive:* Swift XRT, pointing 00096652001, 6 December 2022, 2258 s, glow at 9 arcminutes from the middle: 25 photons against 13.3 expected, 11.7 +- 5.2 too many (2.2 sigma). Same direction, but weak. Not a confirmation.
- *Visible light and infrared* (DSS2 red, unWISE; pic_optical.png): stars, no bright galaxy and no crowd of galaxies that my eye sees. DSS is too shallow for a far cluster. The Legacy Survey has no picture here. The deeper star and galaxy list (NSC DR2) ran into its time limit three times: **not checked**.
- *Lists:* NED (3166 entries within 12 arcminutes): no cluster, no redshift inside the ring. Galaxies with redshift 0.062 and 0.082 lie 9 arcminutes or more away. VSX: two spotted K stars inside the ring (Gaia DR3 5223073998836649216 and 5223074582952244352); such stars can shine weakly in X-rays. HEASARC cluster lists MCXC and Planck SZ2, and XMM and hard eRASS1 lists: nothing. ROSAT 2RXS: one source, 2RXS J084516.0-703617, 7.6 arcminutes south, not this. SkyDex offline copy (2950 places): nothing within 0.5 degrees. GitHub, two of the names: nothing. A web search: no page about it. **Not checked:** SIMBAD and VizieR (both did not answer), so also not the eRASS1 cluster list; it holds only sources with a measured width, and these three have none.
- *Best boring reason (a guess):* hot gas of a group or cluster of galaxies, split by the catalogue into weak points. A paper on exactly this kind of mistake exists (arXiv 2501.17238, seen only in the search list, not read). Or a handful of weak points close together.
- **Verdict: the excess of photons is likely real; what it is: not settled.** Already public: its three points yes, the wide glow not found in the lists I could open.
- Picture data: https://heasarc.gsfc.nasa.gov/FTP/srg/data/erosita/erass1/obs/159/129/EXP_010/em01_129159_020_EventList_c010.fits.gz (opened, 55.8 MB, SHA-256 1ebd68cb08c7fa68c06b42f3fe69e71951aac59303b47275b51c45ee735b08ff).

**The 9 blobs:** 8 are in the eROSITA catalogue within 12 arcseconds. Blob 8 (131.2551, -70.3372; 18 photons, 4.3 expected, 28% hard) is not in the main list; seen once, no second archive asked. Blob 4 lies 6 arcseconds from a galaxy with redshift 0.082.

**Planned but not done:** nothing left out. **Not planned but done:** the wide smoothing, the cut-outs of points, visible light.

**Result: one odd thing, a wide weak X-ray glow without a listed name; likely real, probably gas of a galaxy group or several weak points, not settled.**

## Added after the repeat test, 31 December 2026 (the text above stays as it was saved)
- **A planned step was not done, and the text above wrongly says "nothing left out":** the widths of the 9 blobs were never compared with a point. The repeat test did it in a simple way: none is wider than a point by more than 1.7 sigma. The result stands.
- "It comes from many scans" in the first look was written before it was counted. The later count (35 scans) agrees.
- Blob 1 has a weak companion, 1eRASS J084203.6-702408, already in the eROSITA list; not mentioned above.
- Swift: 11.7 +- 5.2 is 2.3 sigma, not 2.2.
- **Second look by Codex, blind** (`outside/second-look/look-21/result.md`): it also finds one wide patch of soft X-rays here, but larger and 2.9 arcmin further south, and only with one of two ways to take the background. Swift shows fewer photons than expected. "Likely real" is therefore too strong; still **not settled**.
