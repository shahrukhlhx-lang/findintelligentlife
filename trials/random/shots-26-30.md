# Shots 26 to 30: what came out

The last five of the thirty, by looking rules version 2 and the record rules. First question 30 December 2026 21:19 UTC, last 22:40 UTC (from `queries.csv`). 518 questions to archives, 81 failed, 156 megabytes.

| Shot | Data used | Way | Really looked at | Odd things | What they are | In a public list before? |
|---|---|---|---|---|---|---|
| 26 | VLASS radio, 4 epochs over 8 years | what moves differently | 7 sources x 4, 30 random places, whole field | 0 | none moves | - |
| 27 | XMM and Chandra (about a quarter of the circle) | strangest shape | 27 peaks, 30 random places | 0 | X-ray points; a bright band was my own background map | - |
| 28 | DECaPS DR2 instead of ZTF (ZTF does not reach the place) | strangest colour | 60 of 21,159 rated stars, whole field | 3 | very blue stars: one likely hot subdwarf, one likely white dwarf or hot subdwarf, one likely white dwarf | 2 of 3 in SIMBAD as candidates |
| 29 | Legacy Survey DR10 | what is too regular | whole field, 43 places, 18 Fourier pictures | 3 | chip gaps (proven); a dark diamond made by combining pictures (proven); a very weak wave in g (likely camera, **cause not settled**) | gaps yes; other two not checked |
| 30 | Pan-STARRS DR2 | strangest colour | 60 of 1,130 rated objects, 88 % of the field | 3 | two distant white stars (likely), one ordinary red dwarf (proven) | in the general star lists, none named in SIMBAD |

**Nine odd things, none left that is new and seen by two archives. Nothing unexplained in the sky.** One thing is not settled: the weak wave in the g picture of shot 29. It goes to the second look (rule 10).

## New camera and catalogue effects
- **DECaPS DR2 mean brightness:** one bad single measurement can make the mean of one colour wrong by 0.8 to 1.8 magnitudes, while the stated error stays below 0.01. The median columns are right.
- **DECam gaps:** where a long and a cross gap meet, empty rectangles of about 42 x 55 arcseconds remain, all the same size.
- **Legacy Survey, colour i with only two exposures:** a dark diamond with sharp edges near a very bright star, not in the single pictures.
- **Legacy Survey g:** a wave with a period of 1.52 arcseconds (5.8 camera pixels) along the reading direction, about 2 to 3 % of the noise in one pixel. Only a Fourier picture shows it.
- **Own fault, X-rays:** a blurred background map makes bright bands where one of several cameras ends.
- **Pan-STARRS:** a colour that rests on a single measurement (z of one star) is wrong by 0.3 to 0.4 magnitudes.

## What went badly
- Two searches of shot 29 did not work as planned; only a test with planted things showed it. The rings were searched again, the Fourier limit was changed, both before the first look was saved. Earlier plans for shots 26 to 28 and 30 had no such test.
- Shot 30: the picture server gave no FITS cut-outs, so the plan was changed to single measurements, and 12 % of the circle is missing in the pictures.
- Shot 26: only 3 bright sources, too few to measure the floor of the position error; it was assumed.
- A failed answer was asked up to three times even when the error was plainly permanent (shot 30: 62 failures).
- VSX refuses programs (403), VizieR is down, SIMBAD at Harvard failed for shot 27. Papers and GitHub were not asked in any of the five shots. So "none found" is weak here.
- Not in `queries.csv`: three short questions for file headers in shot 30, one web search and one page of the observatory that did not open (shot 29).
- Twice in shot 29 a small program ran while the ring search was still running, against the rule of one at a time.
- An own waiting command hung in shot 28 and was stopped by hand; nothing was lost.

## Can it be repeated?
19 programs were run again from a copy of the five folders with the network forbidden: 15 gave the same text, letter for letter. The other 4 (`e_pick.py`, `j_dist.py`, `c_wave.py`, `j_wave.py`) differ only in a warning, in the words about a kept failure, or in the counter of megabytes. Pictures were not compared. No file is above 20 megabytes.
