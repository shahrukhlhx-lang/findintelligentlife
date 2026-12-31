# Shot 11 · 296.4154, +35.3897 · Hubble or Euclid pictures · two archives that contradict each other about the same object

> **Working notes, not checked by an astronomer.** The page corrected some of them; if they differ, the page counts.

## 1. Plan (saved before the first download)
**Question.** Is there an object within 0.2 degrees of this place about which two archives say things that cannot both be true?

**Step A, what exists.** Ask MAST for all Hubble (HST, HLA), Webb and Euclid pictures within 0.2 degrees. If there is an imaging exposure in a broad filter inside the circle: look at that picture and compare it with Pan-STARRS DR1 and Gaia DR4 at the same place.

**Step B, if there is none.** The drawn kind is the last in the list of `draw.py`, so the list starts again at its top: Gaia DR4 light curves. Then:
- Data: Gaia DR4 (`gaiadr4.gaia_source` with `gaiadr4.all_source_photometry`), every source within 0.2 degrees; Pan-STARRS DR1 mean catalogue (VizieR II/349), same circle.
- Thrown out first (looking rules, version 2): RUWE above 1.4, or a Gaia neighbour within 0.5 arcseconds. Rhythms of 31.4, 15.6 and 8.14 days (within 2%) do not count.
- Compared: stars with G 14 to 19, the Pan-STARRS star within 1.0 arcsecond, at least 3 measurements in r and i. From all of them a smooth line "G minus r against r minus i" (median in steps of 0.1 mag). The distance from that line is the contradiction in brightness.
- Second comparison: how much the G brightness scatters in Gaia against the scatter normal for its brightness (median in steps of 0.5 mag).
- Limits: a brightness contradiction above 0.3 mag and above 5 times the normal spread; or a Gaia scatter above 5 times normal. These are only used to choose what to look at.
- Looked at: the 20 largest contradictions of each comparison and 30 stars picked by chance (seed 11), each with its picture (Pan-STARRS) and its Gaia DR4 light curve, by eye. Then the ZTF DR-latest single measurements of the extremes, as the second voice on "does it change".

**What counts as odd.** One archive says steady and the other says changing, or two brightnesses, colours or places that cannot both be right, still there in the single measurements, and not from a neighbour that is visible in the picture. At most three.

**Expected by chance.** Some thousand stars are compared, so a few beyond 4 sigma are normal.

Programs: `data/random/s11/` (`lib.py` asks and logs, one file per step). Every question to an archive: `data/random/s11/queries.csv`.

### Changes to the plan, with time and reason (all before the first look was written)
- 21:56. No Hubble, Webb or Euclid picture here (MAST: 0 rows; Euclid in the IRSA list: 0 rows). So step B, the next kind after the end of the list: Gaia DR4 light curves.
- 22:01. The VizieR copy of Pan-STARRS did not answer (one time-out, two times 404). The same catalogue came from MAST instead (`panstarrs/dr1/mean`, at least 6 detections, i below 21).
- 22:15. The ESA light-curve server failed (3 tries with 25 stars, then 3 smaller questions). The same DR4 measurements were read from the public DR4 file store, only the blocks with our stars (`pages.py`).
- 22:19. The first picture sheets were cut from MAST tiles that are turned by about a degree and have gaps, so the marks missed the stars. They are kept (`look_*.png`), but judged were the new ones (`look2_*.png`) from the CDS picture of the same survey.

## 2. First look (30 December 2026, 22:25, before any check)
**How much.** 8,193 Gaia sources in the circle; 7,386 left after rule 1. Compared with Pan-STARRS: 2,308 stars. Compared for scatter: 2,500 stars. Two comparisons, so about 4,800 chances for something odd. Over the limits: 34 in brightness, 10 in scatter. Looked at by eye: 20 + 20 + 30 places, 68 different stars, each with a picture and its light curve (5,666 measurements in all).

**The general picture.** For most stars the two archives agree within 0.02 mag. Almost all large contradictions go one way: Gaia fainter than expected, with a close neighbour in the picture. The 30 by chance: 27 plain steady stars; two change regularly by a few hundredths; number 19 has a few bright points.

**Odd things** (`odd3.png`, numbers from `e_numbers.py`; errors are the middle error of one measurement)
1. **A star with two brightnesses.** 296.29930, +35.43363 (Gaia DR4 2047770076669302400). Gaia measures 26 times about G 15.80 (spread 0.06) and 25 times about G 17.72 (spread 0.24), with hardly anything between; error 0.02, 51 measurements over 5.2 years. It swaps from month to month, never within one visit (13 pairs closer than 0.3 days, none of them jumps). Pan-STARRS has one star there, r 15.70, and no neighbour is seen within 5 arcseconds.
2. **A star that is 1.4 mag brighter twice.** 296.47856, +35.46026 (Gaia DR4 2047768083811580160). Gaia: 20 measurements between G 18.2 and 18.8 and two at 17.07 and 16.91, 562 days apart; error 0.04. Pan-STARRS: r 16.84, as bright as the two. So Gaia sees it mostly 1.5 mag too faint. A neighbour at 2.5 arcseconds.
3. **Two archives, one steady star, 1.1 mag apart.** 296.20738, +35.42883 (Gaia DR4 2047747536656080896). Gaia: steady at G 17.88, error 0.007, 100 measurements. Pan-STARRS says r 18.98, i 18.48, so 1.14 mag fainter than Gaia. The only one of 2,308 that is so much brighter in Gaia. A Gaia neighbour at 1.65 arcseconds.

Not chosen, but seen: 296.21270, +35.35007 has the same two-brightness habit as number 1 (13 measurements).

## 3. Checks (30 December 2026, 22:45, after the first look was saved)
Programs: `f_checks.py` (second archives), `lists2.py` (lists), `g_links.py` (links).

1. **The star with two brightnesses: two stars too close for Gaia to keep apart. Likely.** The changes are not real: ZTF, another telescope, saw it 1,112 times in r between 2018 and 2025, steady at 15.64 (middle 90% within 0.05 mag, error 0.014), partly in the same years as Gaia (2014 to 2020). Pan-STARRS single measurements: 13 in r, 15.67 to 15.72. The older Gaia release (DR3) has the same star with a very poor motion fit (RUWE 16.3), marks it as "duplicated source", and saw a double peak in 61% of its passes (DR4: 51%). DR4 has 51 visits where steady stars nearby have about 95. The simplest reading: a second star of about G 17.7, some tenths of an arcsecond away. From some directions Gaia took both as one (15.8), from others it gave this entry the faint one. That also explains why it never changes within one visit. No sharper picture was checked, so "likely", not "proven".
2. **The star 1.4 mag brighter twice: the same thing. Likely.** ZTF 1,112 times in r: steady at 16.75 (middle 90% within 0.1 mag). Pan-STARRS single measurements 16.76 to 16.85. Gaia DR3: RUWE 7.1, double peak in 69% of passes (DR4: 54%). Gaia DR4 kept only 22 visits of about 95.
3. **1.1 mag apart: a mistake by blending in Pan-STARRS. Proven.** Gaia shows two steady stars 1.65 arcseconds apart, G 17.34 and G 17.82 (both about 100 visits, DR3 says the same). Pan-STARRS found the second one only 3 times in r, with 17.85 to 18.98, beside 13 measurements of the pair as one star (r 17.17). ZTF also sees one star only. ZTF and Pan-STARRS see that blend change by about 0.25 mag while both stars are steady in Gaia; that fits blending in changing weather, and was not looked at further.

**Was it in a public list?** SIMBAD (Harvard mirror), 3 arcseconds: none found for all three. VSX: none found for all three. SkyDex (our copy, 2,950 places): none. GitHub (search by Gaia number): none. VizieR: only a slow mirror answered and its list was cut short; only general star catalogues were seen in it, so other catalogues are **not checked**. Papers were not searched, because there is no name and no unexplained thing. The doubling of 1 and 2 stands in Gaia's own columns, so the cause is known; nobody was seen naming these two stars.

**Result: 3 odd things, 2 likely, 1 proven, 0 unexplained.**

**New camera effect, for the list:** a close double star that Gaia DR4 passes with a good motion fit (RUWE 1.30 and 1.04) can jump between two brightnesses 1.5 to 2 mag apart. It shows in `ipd_frac_multi_peak` above 50 and in only half (or fewer) of the usual visits.

**Links to the originals** (each opened once)
- 1: https://ps1images.stsci.edu/cgi-bin/ps1cutouts?pos=296.299297+%2B35.433637&filter=color
- 2: https://ps1images.stsci.edu/cgi-bin/ps1cutouts?pos=296.478564+%2B35.460256&filter=color
- 3: https://ps1images.stsci.edu/cgi-bin/ps1cutouts?pos=296.207383+%2B35.428830&filter=color
- Gaia DR4 light curves: https://gea.esac.esa.int/archive/ (by the Gaia numbers above); the file parts used are in `queries.csv`.

**Tidy up:** Strasbourg (SIMBAD, VizieR) says on its own page that it has a cybersecurity incident; its mirrors were used.
