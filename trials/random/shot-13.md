# Shot 13 · 271.2712, -7.8492 · Gaia DR4 light curves · what moves differently from its neighbours

> **Working notes, not checked by an astronomer.** The page corrected some of them; if they differ, the page counts.

## 1. Plan (saved before the first download)
**Question.** Which stars within 0.2 degrees of this place travel differently from the stars around them, and do their light curves show anything with it?

**Data.** Gaia DR4 (`gaiadr4.gaia_source` with `gaiadr4.all_source_photometry`), all sources in the circle with G below 19; then the DR4 light curves of the chosen ones from the ESA data server.

**Thrown out first** (looking rules, version 2): RUWE above 1.4; a Gaia neighbour within 0.5 arcseconds; light rhythms of 31.4, 15.6 and 8.14 days (within 2%).

**Measured for each star.**
- Its motion across the sky minus the middle motion of its 50 nearest neighbours on the sky, in mas per year, divided by the usual spread of those 50 (robust, 1.48 times the middle deviation).
- Where the distance is good (parallax above 5 times its error): speed across the sky in km/s = 4.74 x motion / parallax.
- Pairs: two stars less than 60 arcseconds apart which both differ by more than 5 spreads and share the same motion within 1 mas per year.
- "Moves" in light: rank of the light change (`phot_g_flux_mad` over the middle value for that brightness).

**Looked at.** The 20 largest differences in motion, the 10 fastest in km/s, all pairs, and 30 stars by chance (seed 13): their light curve and a Pan-STARRS picture, by eye.

**What counts as odd.** A speed above 400 km/s with a distance good to 20% or better; or a motion which other data do not confirm; or a light curve that no usual kind of star explains, in one of those with an odd motion. At most three.

**Expected by chance.** Among ten thousand or more stars a few dozen near dwarf stars always move fast. That alone is not odd.

Raw check: the single Gaia light measurements. DR4 single positions if the archive gives them. Second archive: Pan-STARRS or 2MASS positions years earlier, ZTF for the light.
Programs in `data/random/s13/`, questions in `data/random/s13/queries.csv`.

### Changes to the plan, with time and reason
- About 22:51 to 23:05. The Gaia archive failed for this question: direct way six times (503 and one time-out), then as a waiting job with the light table joined (the server stopped it). The third way worked at 23:05: the same circle and the same limit G below 19, without the light table. So the planned rank of the light change for all stars was **not made**; light was looked at only in the curves of the chosen ones. While waiting, shot 14 was done first.
- 23:12. Light curves from the public DR4 file store (`pages.py`, as in shot 11).

## 2. First look (30 December 2026, 23:20, before any check)
**How much.** 4,523 Gaia sources with G below 19; 4,207 after rule 1; 1,164 of them with a good distance. 75 stars differ from their neighbours by more than 5 spreads; 2 stars seem faster than 400 km/s; 1 pair shares an odd motion. Looked at by eye: 20 by motion, 10 by speed (one in both), 1 pair, 30 by chance: 61 stars, each with a picture and its light curve (3,763 measurements).

**The general picture.** The neighbours drift with (-1.7, -4.2) mas per year, spread 2.4 and 3.1. The largest differences are faint red stars at 100 to 300 parsec: near dwarfs, as expected. The pair (271.2378, -7.8127, 2.1 arcseconds apart, parallax 2.11 and 2.21) looks like an ordinary wide double star. The 30 by chance: nothing special; one slow red variable, one slow fading of 0.03 mag.

**Odd things** (`odd3.png`, numbers from `c_numbers.py`)
1. **A red variable star at 720 km/s.** 271.28194, -7.99009 (Gaia DR4 4170921390587193984). Motion 13.64 mas per year (error 0.01), parallax 0.089 +- 0.016: 723 km/s across the sky (615 to 879). Towards us or away: +99.6 +- 1.0 km/s. Its light goes slowly up and down between G 14.22 and 14.32 (63 measurements, error 0.001).
2. **A second one at 460 km/s.** 271.24945, -7.68553 (Gaia DR4 4170983757828722944). Motion 11.36 mas per year (error 0.01), parallax 0.117 +- 0.021: 462 km/s (391 to 562); radial +56.5 +- 1.0. Light G 14.926 to 14.961 (64 measurements, error 0.001).
3. **A fast near star with two brightnesses.** 271.14535, -7.91499 (Gaia DR4 4170970460608084608). Motion 61.4 mas per year (error 0.1), 21 spreads from its neighbours, parallax 4.38 +- 0.18, 66 km/s. 42 measurements at G 18.438 (spread 0.016) and 10 at 18.340 (spread 0.011), nothing between; error 0.010. It never swaps within one visit (22 close pairs). RUWE 1.354, just under our limit.

## 3. Checks (30 December 2026, after the first look was saved)
Programs: `d_checks.py` (second archives), `e_galaxy.py` (speed around the Milky Way), `lists3.py`, `g_links.py` (in s11).

1. **The star at 720 km/s: a very bright old red giant far away, near the middle of the Milky Way; the 720 is mostly a distance that is hard to measure. Likely.** The motion is real: 2MASS (1999) has the star 0.23 arcseconds away, where the motion wants 0.24 (error 0.06), and Gaia DR3 gives the same motion. The distance is weak: DR3 gave a parallax of 0.138 +- 0.025, which makes 466 km/s. The colour (J minus K 1.53, K 8.90) is that of a bright cool giant, and Gaia calls it a long period variable. At 7 to 11 kiloparsec, and without the Sun's own motion, it goes 330 to 550 km/s, against the turning of the Milky Way. Such stars belong to the old round halo. Whether it could leave the Milky Way depends on the distance and is **not settled**; we chose the fastest of 1,164, and that choice prefers stars whose parallax came out too small by chance.
2. **The star at 460 km/s: the same kind, more ordinary. Likely.** 2MASS place and DR3 (parallax 0.129 +- 0.063) agree. J minus K 1.32, a giant. Its speed in the Milky Way is 200 to 375 km/s, normal for its inner part. ZTF: steady, 852 times in r, middle 90% within 0.05 mag.
3. **The near star with two brightnesses: weak.** The motion is real: 2MASS has it 1.26 arcseconds away (expected 1.11, error 0.06), DR3 agrees; it is a small red dwarf star at about 230 parsec. The two brightnesses rest on Gaia alone. ZTF (22 times in r, error 0.07) and Pan-STARRS (10 times in r, 18.93 to 19.05) are too rough to test a step of 0.1 mag. "Never within one visit" is what a second faint star in Gaia's small window would do, depending on the direction of the pass: Gaia DR3 lists a star of G 20.7 at 2.8 arcseconds. Seen once, so it does not count.

**Was it in a public list?** Gaia lists all three and marks number 1 as long period variable; we found nobody who names their speed. SIMBAD (Harvard mirror) within 3 to 4 arcseconds: none found. VSX: none. SkyDex copy: none. GitHub by Gaia number: none. VizieR: only one table was asked at the slow mirror (Gaia DR3 variables, I/358, star 1: no row came back); the other tables, among them lists of fast stars, are **not checked**. Papers: **not checked**.

**Result: 3 odd things, 2 likely, 1 weak, 0 unexplained.**

**New camera effect, for the list:** two brightnesses 0.1 mag apart that never swap within one visit, at a star with a clean double-peak value (3%). RUWE 1.354 is just below our limit of 1.4.

**Links to the originals** (each opened once)
- 1: https://ps1images.stsci.edu/cgi-bin/ps1cutouts?pos=271.281939+-7.990088&filter=color
- 2: https://ps1images.stsci.edu/cgi-bin/ps1cutouts?pos=271.249451+-7.685530&filter=color
- 3: https://ps1images.stsci.edu/cgi-bin/ps1cutouts?pos=271.145349+-7.914985&filter=color

## Added after the repeat test, 30 December 2026, night (nothing above was changed; details in `repeat.md`)
- "The largest differences ... at 100 to 300 parsec" is wrong for the whole group: the 20 stars lie at 97 to 2,421 parsec; only the first seven at 97 to 314.
- "One slow fading of 0.03 mag": the repeat gives 0.011. How the 0.03 was made is not recorded.
- Star 1: inside the error of its distance it could move at up to 701 km/s, not only 330 to 550. "Likely" stays, because the distance is what is uncertain.
- The planned removal of the three light rhythms was not done and this was not said.
- A second agent who saw the same pictures chose two of the same three stars.
