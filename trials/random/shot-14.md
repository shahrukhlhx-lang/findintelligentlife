# Shot 14 · 132.5070, -64.0686 · old photographs: DSS or Harvard plates · what is too regular

> **Working notes, not checked by an astronomer.** The page corrected some of them; if they differ, the page counts.

## 1. Plan (saved before the first download)
**Question.** Is there something within 0.2 degrees of this place on the old photographs that looks laid out: equal distances, straight rows, repeating shapes?

**Data.** The digitised plates of the UK Schmidt telescope from STScI (`archive.stsci.edu/dss`): all sets offered here (first survey, second survey blue, red, infrared), FITS, a square of 0.4 x 0.4 degrees around the place. The Harvard plates, if they can be had without an account.

**Steps.**
1. By eye: every plate, the whole square and then 4 x 4 pieces.
2. By program: sources on the red plate (peak above 5 times the noise of the background). Rows of five or more with equal steps (each within 1.5 arcseconds of its ideal place, steps 8 to 60 arcseconds), against 200 made-up fields (places shaken by up to 20 arcseconds, seed 14).
3. Sources that are on one plate only, with nothing within 4 arcseconds on any other plate: their number, their shape, and whether they lie in rows.
4. The Fourier picture of each plate for repeating patterns.
5. 30 sources by chance (seed 14) in small pictures on all plates.

**What counts as odd.** A row or pattern seen on the plate itself that chance gives in fewer than 1 of 20 made-up fields and that is not a known mark of a bright star, a satellite, an aeroplane or the scanner. At most three.

**Expected by chance.** Many short rows. Dust and scratches on every plate.

Raw check: the plate itself and its date in the header. Second archive: a modern picture (DECam, SkyMapper or 2MASS) and Gaia DR4.
Programs in `data/random/s14/`, questions in `data/random/s14/queries.csv`.

### Changes to the plan, with time and reason
- 23:13. Three plates exist here at STScI: blue (SERC-J, plate 04CD, 3 April 1976, 50 minutes), infrared (SERC-I, plate A2Z7, 17 February 1986, 90 minutes), red (AAO-SES, plate A114, 20 January 1991, 54 minutes). The first Palomar survey does not reach so far south (an error page came back).
- 23:15. The Harvard plates: the open address answered "Forbidden" three times. So they were **not looked at**.
- 23:18. All plates were put on one grid of 1 arcsecond (`b_plates.py`); sizes were measured on the untouched scans (`c_odd.py`).

## 2. First look (30 December 2026, 23:30, before any check)
**How much.** Sources: blue 3,747, red 3,465, infrared 2,542. Rows were counted among the red ones inside the circle. Looked at by eye: 3 whole plates, 16 pieces in colour, 3 Fourier pictures, the 48 strongest things that are on one plate only, 30 sources by chance, 4 rows. Tried: rows of 5 and of 6 against 200 shaken fields.

**Rows.** Five with equal steps: 4 found; shaken fields give 0 to 7 (middle 1), 6% of them as many or more. That misses our limit of 5%, and in the pictures none of the four stands out. Six: 0. The Fourier pictures are smooth, no repeating pattern.

**Only on one plate, nothing at the place on the others:** blue 64, red 24, infrared 8. Most are faint blue stars or grains of the plate. The 30 by chance: all plain stars, seen on two or three plates.

**Odd things** (`odd.png`)
1. **A straight, even bar.** 132.45239, -63.97070, red plate of 1991 only. 24 arcseconds long (error 1), about 2 to 3 wide apart from a small bump at one end, exactly along the rows of the scan (0.8 degrees off, error about 2). About 20 to 30 times the noise along its whole length, sharp ends. Nothing on the plates of 1976 and 1986. 1 plate.
2. **A white disc with a round halo.** 132.61985, -64.02398, infrared plate of 1986 only. A nearly perfect round hole, 9.7 x 8.9 arcseconds (error 1), where the scan says zero, less than empty sky; around it an even dark ring, strongest 8 arcseconds from the middle, gone at 20. A small dark dot at its lower edge. 1 plate.
3. **A thin arc like a piece of a circle.** 132.38937, -64.22842, red plate of 1991 only. About 23 arcseconds long to the eye (the program found 12 above its limit), 2 wide, softly bent, 5 to 8 times the noise. 1 plate.

Seen and put aside as known marks: crosses and round halos of bright stars.

## 3. Checks (30 December 2026, 23:08, after the first look was saved)
Programs: `d_checks.py`, `f_scosmos.py`, `e_jpl.py`, `lists3.py` (in s11). The best check was a lucky one: Edinburgh (SuperCOSMOS) scanned **the same glass plates** with another machine. Our file from STScI calls the red plate OR14097; Edinburgh's file says plate 14097, same night. Edinburgh also has a red plate from another telescope, the ESO Schmidt (plate 5449, 10 January 1984).

1. **The bar: dirt in the first scan. Proven.** On the Edinburgh scan of the same plate there is nothing at the place, only the plain background. So it was never on the plate: probably a fibre or speck on the glass when STScI scanned it. Not a trail of something in the sky. (It is also absent on the plates of 1976, 1984 and 1986, in 2MASS and in SkyMapper.)
2. **The white disc: a hole in the plate itself. Proven that it is a plate fault; how it came about: not settled.** Both scanning machines show the same white disc and the same halo, so it is on the glass. The other plates (1976, 1984, 1991), 2MASS and SkyMapper show an ordinary star there, 4 arcseconds south of the middle. The disc covers the upper part of that star; the "small dark dot" at its edge is what is left of it.
3. **The thin arc: dirt in the first scan. Proven.** The same as number 1: not on the Edinburgh scan of the same plate.

**Known asteroids at that hour:** SkyBoT answered 403 three times, JPL refused or ran out of time five times: **not checked**. It is no longer needed, since the bar is not on the plate.

**Was it in a public list?** SIMBAD (Harvard mirror) within 8 to 12 arcseconds: none found. VSX: none. SkyDex copy: none. VizieR, papers, GitHub: **not checked** (faults of a plate have no name to search for).

**Result: 3 odd things, 3 proven, 0 unexplained.**

**New camera effect, for the list:** a mark on a DSS picture can come from the scanning, not from the plate. The SuperCOSMOS scan of the same plate decides it in one minute. This check should come first for every "only on one old plate" find.

**Links to the originals** (each asked once)
- Bar and arc, red plate: https://archive.stsci.edu/cgi-bin/dss_search?v=poss2ukstu_red&r=132.5070&d=-64.0686&e=J2000&h=24&w=24&f=fits&c=none
- Disc, infrared plate: https://archive.stsci.edu/cgi-bin/dss_search?v=poss2ukstu_ir&r=132.5070&d=-64.0686&e=J2000&h=24&w=24&f=fits&c=none
- Edinburgh scans: form at http://www-wfau.roe.ac.uk/sss/pixel.html (places and settings in `queries.csv`)
