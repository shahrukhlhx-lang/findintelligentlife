# Shot 22 · Gaia DR4 light curves · what is too regular

> **Working notes, not checked by an astronomer.** The page corrected some of them; if they differ, the page counts.

Place: 198.6280, +8.2451, circle of 0.2 degrees. Looking rules version 2 and the record rules.

## Plan (written 2026-12-30 20:18 UTC, before the first data download)
So far only this was done: one question for the star list to Gaia at ESA (three tries, all answer 503, nothing received), and the names and sizes of the light-curve files were looked up in our copy of the public file list (b_files.py): region 613.

- **Question:** which object in this circle is too regular?
- **Data:** star list from gaiadr4.gaia_source (copy at Heidelberg, since ESA does not answer); light curves in G, one flux per passage, from the public DR4 file store (EpochPhotometry, region 613). Only the needed parts of the files are fetched. If BP and RP cost under 40 MB more, those too.
- **Thrown out before looking (rules version 2):** RUWE above 1.4; a neighbour within 0.5 arcseconds; later any rhythm of 31.4, 15.6 or 8.14 days (within 2%). Also not usable: fewer than 15 good G measurements.
- **Four kinds of "too regular", each for every usable object:**
  a. *A clock:* generalised Lomb-Scargle on G flux, periods 0.05 to 1000 days. Odd if the chance is below 1 in 1000 after counting all periods (1000 shuffles of the same star, seed 22) and all stars (times number of stars).
  b. *Too quiet:* scatter smaller than the given errors: reduced chi-square with a chance below 1 in 1000 after counting the stars.
  c. *Too straight:* the flux follows one straight line in time with a slope above 5 sigma and rest scatter no larger than the errors.
  d. *Twins:* two stars whose light curves go up and down together (correlation at common passages, chance below 1 in 1000 after counting pairs).
- **What I look at with my eyes:** 30 light curves drawn by seed 22, and the 6 most extreme of each kind (up to 24).
- **What counts as odd:** passes a, b, c or d and is still visible in the single measurements.
- **Second archive:** ZTF single measurements (IRSA), or TESS if ZTF is too short. Then the lists.
- **Download limit:** 90 MB.

## First look (written 2026-12-30 20:43 UTC, before any check)
**Changed on the way (all before looking):** ESA and Heidelberg both answered 503, so the star list came straight from the DR4 file store (GaiaSource, region 613). BP and RP were not fetched (56 MB more, over my limit). The chance of a clock is first taken from a formula (Baluev) for all stars; 1000 shuffles were run only for the six best, because all would take many hours.

- **Numbers:** 467 objects in the circle; thrown out 66 (RUWE), 2 (neighbour), 17 (fewer than 15 measurements); **382 used**. Tried: 382 clocks, 382 quiet, 382 straight, 68,533 pairs. Really looked at: 30 random light curves, 6 clocks, 6 quiet, 6 straight, 1 pair, in 4 pictures.
- **Odd thing 1: a faint object that swings like a clock.** 198.58961, +8.41421, G 20.38, Gaia DR4 3731604991359026304. 46 measurements, period 53.86 +- 0.11 days, half swing 15.4% (rest scatter 5.9%), the same in the first and second half of the time. Formula chance 3e-11; from shuffles 3.6e-5, times 382 stars **0.014**. So it does not pass my strict limit of 0.001, but it is plain to see.
- **Odd thing 2: two far-apart objects that change alike over five years.** 198.77296, +8.24479 (G 18.66, DR4 3731587296093516800) and 198.69037, +8.38024 (G 20.49, DR4 3731598634807025792), 9.5 arcminutes apart. Rank correlation 0.85 at 32 common passages, chance 2.9e-10 for one pair; needed 1.5e-8. Both are low near day 2200 and high near day 3100. The chance formula takes each point as independent, which slow changes are not.
- **Almost:** 198.52906, +8.16727 (G 16.15): 9.396 +- 0.003 days, half swing 1.3%, 54 points; 198.71613, +8.20316 (G 18.74): 5.683 +- 0.002 days, half swing 1.3%, 57 points. After counting the stars the chances are 0.35 and 0.29: not odd.
- **Not odd:** three "clocks" of 0.067, 3.07 and 0.084 days. They hung on one or two measurements with a very small stated error; with an error floor they are gone.
- Nobody too quiet (lowest chance 0.0044 among 382), nobody too straight (highest slope 3.6 sigma).
- Programs: c2_stars.py, d_parts.py, e_pull.py, f_look.py (f_look.txt), g_clock.py (g_clock.txt). Seed 22.

## After the look (written 2026-12-30 20:48 UTC)
**1, the clock of 53.86 days: explained, likely a camera effect of Gaia on a close pair of red stars.**
- *Second archive:* ZTF does not see it. 241 points in r: swing near 53.86 days 1.7%; the same points shuffled give up to 5.6%. A real swing of 15.4% would have been measured as 11.5% or more in 99 of 100 trials. (246 points as downloaded, 5 far-off ones cut.) ZTF g has only 22 points: too few.
- *Why Gaia sees one:* Gaia's own number for "the picture changes with the direction of the scan" (ipd_gof_harmonic_amplitude) is 0.52; the middle value of 154 equally faint objects here is 0.10, and only 4% reach 0.52. Gaia crosses a place in a slowly turning direction, so a pair closer than about half an arcsecond gets a false rhythm. That such pairs give false periods is the subject of a published paper (arXiv 2212.11971; I opened the summary, which names no period in days).
- *What it is:* a point in SDSS and in the Legacy Survey, very red (SDSS g 22.25, r 20.61, i 19.52, z 18.76), like a dwarf star of class M. That it is a pair is a guess: no picture resolves it.
- *Lists:* SIMBAD (copy at Harvard) nothing within 4 arcseconds; VSX nothing; NED: WISEA J131421.51+082451.0, "star"; SkyDex offline copy nothing within 0.5 degrees. Gaia DR4 itself marks it VARIABLE. VizieR did not answer: not checked. GitHub: not checked.
**2, the twins: proven to be two unrelated slow changers whose waves matched for some years.**
- *Second archive:* ZTF r sees the changes too. In the first 1500 days after 1 January 2016 the 90-day averages go together (0.92), but over all 29 averages they do not (-0.3). (Also the wave that made them look alike is one single swing: a coincidence that my chance formula could not judge.)
- *What they are:* the bright one is the quasar SDSS J131505.50+081441.2, redshift 2.955 (SDSS DR18; SIMBAD gives 2.975, NED 0.189, which must be a wrong estimate). The faint one is blue and point-like, called a star in NED, not in SIMBAD; a quasar is likely, no spectrum found in SDSS.
- *Already public:* the first yes, as a quasar; the pair no.
- Pictures and data: https://www.legacysurvey.org/viewer?ra=198.58961&dec=8.41421&layer=ls-dr10&zoom=16 (cut-out opened through the same server), ZTF: https://irsa.ipac.caltech.edu/cgi-bin/ZTF/nph_light_curves?POS=CIRCLE%20198.58961%208.41421%200.0004&BANDNAME=r&FORMAT=CSV&BAD_CATFLAGS_MASK=32768 (opened).

**Planned but not done:** BP and RP light; 1000 shuffles for all stars; TESS (not needed). **Not planned but done:** the error floor, the ipd numbers, SDSS.
**New camera and method effects:** (1) single Gaia points with a very small stated error make false clocks; (2) 53.9 days as a scan-direction rhythm.
Raw blocks of the DR4 files: data/random/s22/raw/blocks, each with size and SHA-256 in data/random/s22/blocks.sha256.

**Result: two odd things, both explained: a false 53.9-day rhythm of Gaia, and two quasar-like objects that changed alike by chance for a few years. Nothing unexplained.**
