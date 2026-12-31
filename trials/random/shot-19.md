# Shot 19

> **Working notes, not checked by an astronomer.** The page corrected some of them; if they differ, the page counts.

RA 54.6027, Dec -44.5419 (J2000). Drawn data: Gaia DR4 light curves. Drawn way: "the strangest shape or pattern".

## 1. Plan (saved 2026-12-30 20:34 UTC, before any download)

**Question.** Within 0.2 degrees, which star has a light curve of a shape that no neighbour has?

**Data.** Gaia DR4 (Gaia's fourth data set), from the public file store, by byte ranges: source table and G light curves (time, flux, error). The list of DR3 stars in the circle (ESA) is only used to find the right pieces of the files. If the store fails: ESA archive.

**Selection.** All sources in the circle with at least 15 G measurements. Thrown out before the look (rules, version 2): RUWE above 1.4, a neighbour within 0.5 arcseconds, and rhythms of 31.4, 15.6 and 8.14 days (within 2%).

**Numbers and limits.** For each star, against stars of like brightness (0.4 mag): scatter (1.48 MAD); smoothness (von Neumann number: change from one measurement to the next against the total spread; low = slow shape); skewness (more dips or more flares); largest step between two halves of the time; number of measurements more than 5 errors away; best rhythm between 0.05 and 1000 days (Lomb-Scargle, power). Error of a measurement: the given one joined with the usual scatter of quiet stars of that brightness.

**How many.** The first 8 stars of each of six lists (scatter, smooth, dips, flares, step, rhythm), without doubles, and 30 random stars (numpy seed 19), all as pictures of the light curve.

**What counts as odd.** A shape made of at least three measurements more than 5 errors away, or a smooth change above 5 errors, that no common kind of star (sine, eclipse, slow red giant, quasar wander) shows at first sight; or a common kind at the wrong place, colour or brightness. The two-date sky picture is looked at for each odd thing. At most three.

**Limit on data.** 65 MB for this shot.

**Changes to the plan, 2026-12-30 20:43 UTC.** One further file piece with about 26 sources of the circle (29 MB for the table, 28 MB for the curves) was left out to stay in the limit. 469 DR4 sources are in the piece that was read. The way of finding a rhythm goes from 0.05 to 1000 days as planned; with 20 to 90 measurements the short "best rhythms" of single stars below 0.1 days mean nothing.

## 2. First look (saved 2026-12-30 20:43 UTC, before any check)

**What was looked at.** 469 sources, 468 light curves, 45 with fewer than 15 measurements, 25 thrown out (RUWE or close neighbour), 399 judged (`a1_shapes.py`). Light curves seen as pictures: 21 stars from the six lists and 30 random stars (seed 19, two of them also in the lists). Sky pictures of 8 stars (`pics2.py`). **Tried:** six sortings and a rhythm search on 399 stars, and the eye. A rhythm search on 399 stars will always give some "strong" ones.

Most of the wandering curves are points that Gaia's own table calls AGN (active galaxies). The largest jumps belong to a pair 0.56 arcseconds apart (4836140670013997824 and its neighbour, G 15.3 and 15.7), which Gaia sometimes measures as one star: 1.5 to 1.7 times the light. Not counted.

**Odd thing 1. One great hump.** 4836153481901891072, RA 54.44346, Dec -44.41818, G 20.44, 43 measurements, middle error 0.038. It rises from 1.01 +- 0.03 (autumn 2014) to 1.55 +- 0.02 (spring 2015), stays near 1.45 until late 2015, and falls to 0.63 to 0.78 from summer 2016; after that it stays low, 0.63 to 0.88, until the end of 2019. (One measurement in winter 2016 stands at 1.12 +- 0.10.) A factor of 2.5 from top to bottom (`a2_numbers.py`). Other wandering points here change by 10 to 30%. Gaia's table says AGN; it does not move.

**Odd thing 2. A star with four "lights on" and then none.** 4836134794500044544, RA 54.73062, Dec -44.65970, G 19.94, 75 measurements, middle error 0.027. Six measurements in four visits stand 1.42 to 1.78 times too high: 2015-02-07 (two, 0.07 days apart, 1.51 and 1.52), 2015-05-15 (1.74), 2015-11-16 (two, 1.72 and 1.78), 2016-05-25 (1.42). Everything after May 2016 is quiet, with none high.

**Odd thing 3. The same rhythm in stars that have nothing to do with each other.** Four stars with more than 60 measurements have their best rhythm at 46.62 or 46.84 days with a power above 0.5 (4836134721484411008, 4836148194796721536, 4836152313670481280, 4836135000658477184; G 17.7 to 20.5, 70 to 87 measurements each), and five more among the 399 fall between 44 and 49 days. A real rhythm would not be shared.

## 3. Checks (added 2026-12-30 20:51 UTC; the first look above stays as it was saved)

**Not checked:** VizieR (404 and a circle of redirects). The lists were asked for things 1 and 2, not for the four stars of thing 3.

1. **The hump: proven, likely a known kind, a quasar (bright core of a far galaxy) having a strong year.** Second archive: NEOWISE, 423 exposures in 22 half-year visits. The infrared light is brightest in July 2016 (15.39 +- 0.04), about a year after the visible hump, against 15.62 to 15.64 +- 0.04 in 2014 and 15.77 +- 0.05 in early 2019 (`b3_neo.py`); warm dust around a quasar answers late in just this way. CatWISE W1-W2 is 0.86, red as quasars are. Single exposures of the DECam camera exist for 2013 and for 2016 to 2018, but none during the hump; the point looks brighter in 2013 than in 2016 to 2018 in green, roughly as in Gaia (`b2b_panels.py`; screen pictures, no true measurement). Already in a public list: Gaia DR4 as AGN. Not in SIMBAD, VSX, Milliquas, SkyDex, GitHub; NED only as WISEA J033746.42-442505.5. A factor of 2.5 is large for a quasar but such are known; I read no paper on that, so this last point is from memory. No spectrum seen by me.
   Links: [dated DECam exposures](https://www.legacysurvey.org/viewer/exposures/?ra=54.44346&dec=-44.41818&layer=ls-dr10), [Gaia DR4 light-curve file, row group 1](https://gaia-dr4.eu-1.cdn77-storage.com/Gaia/gdr4/Photometry/EpochPhotometry/data/region=812/sector_001/EpochPhotometry_812_001_004.parquet)
2. **"Lights on": proven, a counting fault of the satellite.** Gaia DR3 knows a second star 0.61 arcseconds away (4836134794498740480, G 20.08). Both together would be 1.81 times the star (`b1_twin.py`). At all six bright measurements the second star has no measurement of its own at that moment: Gaia saw one blob and gave all the light to one star. So nothing flashed. No outside archive with dates was needed for that; none was asked. My rule threw out neighbours closer than 0.5 arcseconds; this one is at 0.61. SIMBAD, VSX, SkyDex, GitHub: none found.
   Link: [Legacy picture](https://www.legacysurvey.org/viewer/cutout.jpg?ra=54.73062&dec=-44.65970&layer=ls-dr10&pixscale=0.13&size=220)
3. **The shared rhythm: likely Gaia's own clock.** Gaia's spin axis goes round once in 62.97 days, and the direction to the Sun once a year. Together: 1 / (1/62.97 + 2/365.25) = 46.82 days, the rhythm that was found, and 1 / (1/62.97 - 2/365.25) = 96.11 days, close to the 96.62 days of a fifth star in the list (4836156917875728256) beside a galaxy (`a2_numbers.py`). The usual cause: a very close double or a slightly long object looks brighter when scanned in one direction; three of the four have RUWE 1.25 to 1.28, near the limit. The 62.97 days are from memory, not from a page I opened. **New camera effect for our list: Gaia rhythms of about 46.7 and 96 days.** The rules stay as they are until shot 30.

**Result: three odd things, none unexplained: a quasar with one great hump, a false flare from a close pair, and a rhythm of 46.7 days made by the satellite.**
