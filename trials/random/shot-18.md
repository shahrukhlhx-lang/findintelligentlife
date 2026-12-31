# Shot 18

> **Working notes, not checked by an astronomer.** The page corrected some of them; if they differ, the page counts.

RA 253.3258, Dec -31.7403 (J2000). Drawn data: radio (VLASS, LoTSS or RACS). Drawn way: "what moves differently from its neighbours".

## 1. Plan (saved 2026-12-30 20:22 UTC, before any download)

**Question.** Within 0.2 degrees, does any radio point shift its place, or change its brightness, in another way than the radio points around it?

**Data.** LoTSS does not see this far south. VLASS at 3 GHz (quick-look pictures, all passes that exist, about 2.7 years apart, 2.5 arcseconds sharp) as cut-outs from the Canadian archive CADC, or from NRAO. RACS at 0.9 GHz (Australian archive CASDA) as list of sources, if it answers. Release and date are written down with the answer. If no radio picture exists: next kind on the list, GALEX.

**Selection.** Every point above 6 times the local noise in any VLASS pass; place and peak from a parabola or Gaussian on the 3x3 to 5x5 pixels around the peak; same source if within 2.5 arcseconds; also every RACS source in the circle. Nothing is thrown out beforehand (the Gaia and NEOWISE rules do not apply to radio).

**Numbers and limits.** Error of a place: beam / (2 x peak over noise), joined with 0.2 arcseconds for quick-look pictures. For each pass the common shift of all points is taken away; what stays is movement against the neighbours. Brightness ratio between passes against the median ratio of all points; error from the noise joined with 15% (quick-look brightness is known to be loose).

**How many.** All points above the limit are looked at as pictures, up to 40; and 30 random places (numpy seed 18), or fewer if there are fewer points; blank random places count as places.

**What counts as odd.** A shift above 5 errors and above 1 arcsecond; a point that is there in one pass above 8 times the noise and gone in another below 4; a brightness change above 5 errors; a RACS source that VLASS shows at another place by more than 3 errors, or in a strange shape. At most three.

**Limit on data.** 50 MB for this shot.

**Changes to the plan, 2026-12-30 20:30 UTC.** VLASS: four passes (2018-02-13, 2020-11-05, 2023-06-10, 2026-01-26), quick-look cut-outs from CADC, one tile only; a strip in the east of the circle lies on the next tile and was not fetched (2 RACS places and 2 random places fall there). RACS: four lists from CASDA (low1 0.89 GHz, low2 0.94, mid 1.37, high 1.66), 10 + 18 + 8 + 6 rows. Only 3 VLASS points pass the limit, so the common shift rests on 2 of them; that is thin. Added: the mean of the four passes (noise 0.069 instead of 0.12 to 0.15 mJy).

## 2. First look (saved 2026-12-30 20:30 UTC, before any check)

**What was looked at.** 3 VLASS points above 6 times the noise, 18 RACS places, 30 random places (seed 18), in all four passes and their mean; one picture of the whole field (`a4_points.py`, `a5_look.py`). **Tried:** shift between passes, brightness between passes, RACS place against RACS mid, presence in each list, and the eye.

**Nothing moves.** The largest shift of a VLASS point is 0.9 errors, the largest brightness change also 0.9 errors. No point comes or goes between the passes. RACS places agree within about 3 arcseconds after the common shift of each list, except place 8 (7 arcseconds between low1 and mid), where low2 shows two sources that the wider beam of low1 mixes. In the VLASS pictures there are faint stripes; they come from bright sources outside the picture.

**Odd thing 1. A radio point that is in all four VLASS passes and in none of the four RACS lists.** RA 253.20442, Dec -31.66705. Peaks 1.05 +- 0.12 (2018), 1.20 +- 0.15 (2020), 1.20 +- 0.13 (2023), 1.39 +- 0.14 mJy (2026), noise errors only; brightness between passes is loose by about 15%. RACS noise there: 0.27, 0.18, about 0.17, 0.20 mJy. So it is brighter at 3 GHz than most radio sources would be, or it was faint when RACS looked. This is outside the letter of my plan (I had written down only "gone in another pass"); the eye found it in the field picture.

**Odd thing 2. A radio source that three RACS lists have and the fourth does not.** Place 5, RA 253.18726, Dec -31.67684: peak 2.29 (low1), 2.50 (low2), 1.18 mJy (high), noise 0.27, 0.18, 0.20, but not in RACS mid, whose noise is about 0.17 mJy. Between 2.5 and 1.2 mJy it should have been 7 or more times the noise there. VLASS mean: 0.27 mJy, 3.9 times the noise, so not certain. It lies 61 arcseconds from odd thing 1.

Not counted: a source of 41 mJy (253.55531 -31.78034) is only in the low2 list, but it lies 717 of 720 arcseconds from the middle, so the other lists may simply have it just outside the circle. This is the first thing to check.

## 3. Checks (added 2026-12-30 20:36 UTC; the first look above stays as it was saved)

**Not checked:** VizieR (404 and a circle of redirects). NVSS and the RACS pictures themselves were not looked at, only the RACS lists.

1. **Radio point only in VLASS: proven to be there, what it is is not settled.** Four VLASS passes in eight years see it at the same place (scatter 0.08 and 0.15 arcseconds, `b2_optical.py`), but they are one archive; the second archive, RACS, has nothing in eight lists (`b1_check.py`). So the second archive does not confirm it, and by the rules it is **"seen once"**. Mean peak 1.20 mJy at 3 GHz, steady (chi square 1.8 for 3). RACS would list a point above about 0.86 mJy at 1.37 GHz (5 times the noise). So its brightness grows with frequency (slope above +0.4 between 1.37 and 3 GHz if it is steady; most radio galaxies have about -0.7, a textbook number from memory). Boring reason: the small bright core of a far galaxy, whose low notes are swallowed; such cores are common. No optical or infrared partner: the nearest Gaia star is 2.5 arcseconds away, ten times the error of the place, and the DECaPS2 picture is empty there (`b2_optical.png`), CatWISE none. In the direction of the crowded Milky Way a faint far galaxy would easily be missed. SIMBAD, NED, VSX, Milliquas, SkyDex: none found.
   Links: [optical picture](https://www.legacysurvey.org/viewer/cutout.jpg?ra=253.20442&dec=-31.66705&layer=decaps2&pixscale=0.27&size=220); VLASS picture: [CADC file list of the 2026 pass](https://ws.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/caom2ops/datalink?ID=ivo%3A%2F%2Fcadc.nrc.ca%2FVLASS%3FVLASS4.1.T03t26.J165139-313000%2FVLASS4.1.T03t26.J165139-313000.quicklook)
2. **Source missing in RACS mid: proven, an effect of the sharper beam.** The RACS mid list made with a 25 arcsecond beam has it: 1.81 mJy. The normal mid list (9 arcseconds) does not: the source is wide (39 arcseconds in low1, total 3.80 against peak 2.29 mJy), so a sharp beam spreads it below the limit. The same reason makes it faint in VLASS. Already public in RACS. SIMBAD none found; NED has two infrared sources within 12 arcseconds without a type.
   Link: [RACS mid 25 arcseconds, CASDA](https://casda.csiro.au/casda_vo_tools/tap/sync?REQUEST=doQuery&LANG=ADQL&FORMAT=csv&QUERY=SELECT%20*%20FROM%20AS110.racs_mid_25arcsec_sources_v01%20WHERE%201%3DCONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',253.18726,-31.67684,0.01)))

The 41 mJy source not counted above: it is in the component lists of low1 (59.9 mJy), mid and high at the same place. Only the edge of my circle hid it.

**Result: nothing moves; two odd things: one RACS source spread out by a sharper beam (explained), and one steady 1.2 mJy point seen only by VLASS, "seen once", likely the core of a far galaxy, not settled.**
