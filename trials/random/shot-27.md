# Shot 27 · X-rays: the strangest shape or pattern

> **Working notes, not checked by an astronomer.** The page corrected some of them; if they differ, the page counts.

Place (drawn): RA 123.8805, Dec +48.6871. Drawn kind of data: "X-rays: eROSITA, Chandra or XMM". Drawn way: "the strangest shape or pattern". Rules: version 2 and the record rules.

## Plan (saved before the first question to an archive)
- **Question.** Which source, or which pattern of sources, has the strangest shape here?
- **Data, in this order.** (1) eROSITA DR1: public only for the half of the sky with galactic longitude above 180 degrees; the program works out the longitude first. (2) Chandra and XMM-Newton: list of observations whose field touches the circle of 0.2 degrees (HEASARC). (3) If none of them looked here: the next kind in `draw.py`, "old photographs: DSS or Harvard plates".
- **If X-ray pictures exist:** picture of counts in 0.5 to 7 keV, smoothed; sources above 5 times the background noise; all looked at, plus 30 random places (seed 27). Odd: an X-ray shape clearly longer than the blur at its place in the telescope, a hole, an arc, or sources in a line or ring.
- **If old photographs:** DSS plates from the STScI archive: POSS-I red and blue (about 1950), POSS-II red, blue and infrared (about 1990), 0.42 x 0.42 degrees each. Objects are found on every plate (5 times the local noise, at least 8 connected points). Measured: size, elongation, light asymmetry (half-turn difference), compared with objects of the same brightness. Looked at by eye: the 30 most extreme in shape (10 per measure), 30 random (seed 27), and every plate as a whole in 9 pieces. Odd: a shape that is not a round star, a plain oval galaxy, two neighbours that touch, a spike of a bright star or a scratch; it must be on at least two plates, or be named as "one plate only".
- **At most three odd things.** All sorted by eye go into `eye.csv` (place, class, reason).
- **Then.** Boring reasons; second archive: Pan-STARRS or Legacy Survey pictures; asteroid lists for things on one plate; then the lists.

## First look (saved before any check)
**Which data.** eROSITA: none public here (galactic longitude 170.6 degrees; the public half begins at 180). XMM-Newton looked beside this place once (observation 0604810101, October 2009, planned 84 kiloseconds) and covers 23 % of the circle; Chandra observation 10383 (9 December 2008, 6.0 kiloseconds) covers 22 %. Two other Chandra observations (19354 and 1635) were loaded and do not reach into the circle. So about three quarters of the circle were never seen by these telescopes, or only outside what I loaded. The plan's old photographs were not needed.
**Really looked at.** One XMM picture made from 9 (3 cameras x 3 energy bands, 0.5 to 4.5 keV), one colour picture, one Chandra picture; 24 XMM and 3 Chandra peaks in the circle above 5 times the noise, all by eye (`eye.csv`, one line each); 30 random places (seed 27). For comparison of shapes: 24 brighter XMM sources at the edge of the whole XMM field. Programs `a_avail.py` to `g_eye.py`, tables `xsrc.csv`, `colours.csv`, pictures in `data/random/s27/`.
**Tried.** 3 measures of shape (size, elongation, direction) on 27 peaks; 1 X-ray colour on 208 XMM peaks of the whole field; the whole field for lines, arcs and holes.

**Seen, but not counted, because the raw counts do not show it (rule 2):** a long bright straight band, 11 arcminutes, from 124.291 +48.561 to 124.023 +48.618, and arcs along the other edges. In the raw counts there is no band: the counts per pixel are 1.51 to 1.59 (+- 0.05) on the inner side, 1.71 +- 0.05 at the edge and 0.68 +- 0.03 just outside. There one of the three cameras ends. My own background map is blurred over that step, and the blur makes the band. It also makes some of my "sources" at the edge.

**Looked at and ordinary:** the longest source, No. 6 (123.79455 +48.54744), elongation 0.74 +- 0.19, 131 counts above the background. The 24 comparison sources have a median of 0.34, the middle 68 % reach from 0.20 to 0.54, one is longer (0.87), and 21 of 24 are stretched across the radius, as No. 6 is. That is what the telescope's blur does far from the middle.

**Nothing odd.**

## Checks (added afterwards, first part unchanged)
Program `h_check.py`.
- **The band:** a fault of my own background map (see above). Proven for the straight band by the counts, strip by strip (`f_first.txt`); the arcs on the other edges look the same but were not measured: likely.
- **Own peaks against the official XMM source list (202 sources):** 14 of my 24 XMM peaks have an official source within 12 arcseconds, every one with extent 0, so a point. 10 have none. Nine of these ten I had already called "edge of camera" or "noise" by eye (No. 13, 15, 18, 19, 20, 21, 25, 26, 27); the tenth, No. 23, I had called a faint point.
- **Second archive, Chandra:** No. 4 and 5 are seen there too, 10 months earlier. The other sources are too faint for 6 kiloseconds or outside. For No. 6 there is no second telescope.
- **Lists:** SIMBAD copy at Harvard failed three times (code 503): not checked. SkyDex: none within half a degree. VSX, VizieR, papers, GitHub: not asked, because there was no odd thing.

Original data: `https://heasarc.gsfc.nasa.gov/FTP/xmm/data/rev0/0604810101/PPS/` and `https://heasarc.gsfc.nasa.gov/FTP/chandra/data/byobsid/3/10383/primary/`, both opened once.

**Result: nothing odd. One XMM and one Chandra picture cover about a quarter of the circle; the X-ray sources there are points, and a bright band was made by my own background map.**
