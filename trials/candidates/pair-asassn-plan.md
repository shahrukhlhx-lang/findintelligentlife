# Another set of telescopes for the fading pair: ASAS-SN · plan written 31 December 2026, 23:25, before any brightness in the file was read
**Why.** ASAS-SN is independent of ZTF: small telescopes in Hawaii, Chile, Texas and South Africa, own software. The author fetched our pair's file by hand from the old Sky Patrol (it asks for proof of being human): 5,482 measurements, 1,431 nights, 2018 to December 2026; 5,455 in green (g). SHA-256 5e9b8ec6...5104.
**Seen so far:** only dates, cameras, filters and limits. The file's brightness columns have not been read. **Known weakness:** our pair (17.35 in g) is mostly *below* the limit of a single picture (middle limit 16.87). Only many pictures together can tell something, and only as flux, not as magnitudes. The telescopes see 16 arcsec wide; within 75 arcsec other stars give 9 times our light. So small errors in the sky or from neighbours can fake a slow change.
**Comparison stars.** The 14 stars of pair-asassn-stars.csv, chosen from Gaia only: G within 0.3 mag and colour within 0.3 of ours, alone within 32 arcsec, and between 0.5 and 1.6 times our neighbour light within 75 arcsec. At least 10 files must arrive, otherwise no test. All files that arrive are used. (A first list of 12, given out at 23:23, held four stars that are too lonely, which would make the test look too good; replaced at 23:25 before any file of it was read.)
**Points.** g only; limit fainter than 16.0; FWHM under 2.5 pixels; flux error above 0 and not in the worst 5% of the star; eclipses out by the wide masks. No cut on flux or on "detected", because that would remove the faint points.
**Value.** One fit for each star: flux = a constant for each camera + a value for each season, weighted. The season values are divided by the flux *expected* from the star's known g brightness (ZTF green, as AB flux), never by its own ASAS-SN mean, which can be near zero or mostly neighbour light. A camera counts with 30 points in at least 3 seasons. The cameras must overlap in seasons so that all are tied together; if not: "too rough". Ours minus the middle of the comparison stars. Line through the seasons 2018 to 2025 (August to July), equal weights. Error: the largest of the scatter around the line, leaving out one season, leaving out one camera, and the spread of the same number among the comparison stars. Changes are written as magnitudes.
**Neighbour light, before the trend is looked at:** mean flux of ours against the expected flux. If it is off by more than 1.5 times either way, the best possible answer is "hint". Known variable stars within 75 arcsec are named.
**Sky:** the season middles of limit and star width are told. If D changes by more than its error when the worse half of the nights (by limit) is left out: "too rough".
**Rule.** D = fading in g over seasons 2018 to 2025. Z = the same from ZTF green, 0.108 +/- 0.029.
| Result | Rule |
|---|---|
| **Supports ZTF** | D above 3 times its error, D within 2 joint errors of Z, and no comparison star changes as much |
| **Fading seen, size differs** | D above 3 errors, no comparison star as much, but more than 2 joint errors from Z |
| **Speaks against it** | the 95% upper limit of D is below half of Z (0.054), and its error is under 0.03 |
| **Too rough** | everything else |
**Trial first:** a made-up fading of 0.05 and 0.10 mag is planted in each comparison star; the share found is written down before our pair is read. If a planted 0.10 is found in fewer than half of them, we say beforehand that the test is weak.
With 10 to 14 comparison stars, "none as much" is a weak statement, so the best result is "supports", not "confirmed". The ATLAS test stays the main one.
**Read by another AI agent of ours, 23:23:** "ready after these changes"; all six are in.

## Trial, 1 January 2027, 00:23, before our brightness was read
11 of 14 files came (s12 to s14: the browser failed). Settings: 3000 days, aperture photometry, proper motion 0/0, epoch 2016.0. No known variable star (VSX) within 75 arcsec of any of them. All 11 usable, all cameras tied together. Spread of their own changes 0.010 mag; errors of single stars 0.018 to 0.065; flux 0.73 to 0.85 of the expected. **Planted 0.10: middle +0.097, found above 3 errors in 8 of 11. Planted 0.05: +0.050, found in 1 of 11.** So the test can see 0.10 in most cases and is weak for 0.05.
Settled while writing the program: see the first lines of pair-asassn-test.py.

## Second trial and two changes, 1 January 2027, 00:26, before our brightness was read (asked by another AI agent of ours)
The stars show only about 0.81 of the flux expected from their brightness; the cause is not known. With the eclipse nights out and 0.10 mag planted at that size, only **4 of 11** are found above 3 errors (middle +0.074); at full size 7 of 11. By the rule above: **the test is weak**, said before our pair is read. 'Speaks against it' is made stricter: the limit and the error are first divided by 0.81. Nothing else changed.

# Result, 1 January 2027, 00:27 (run once)
**TOO ROUGH, by the rule.** Fading in green over seasons 2018 to 2025: +0.089 +/- 0.064 mag (1.4 errors). ZTF: 0.108 +/- 0.029. It neither supports nor speaks against it. Output: pair-asassn-result.txt.
| Season from August | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 |
|---|---|---|---|---|---|---|---|---|
| ours minus comparison stars, mag, + = fainter | 0.000 | -0.003 | 0.048 | 0.022 | 0.088 | 0.119 | 0.108 | 0.033 |
- 3,177 points, five cameras. None of the 11 comparison stars changes as much (largest 0.030); so the large error comes from our own scattered season values, not from them.
- The last season lies higher again. Seen after the fact, one season, one rough instrument; ZTF's lists show no return for the same season (+0.006 +/- 0.014 against 2024). We make nothing of it.
- Flux 0.73 of the expected, the comparison stars 0.81. Divided by 0.81 the change is +0.111 +/- 0.079 (information only).
- Added after the result, asked by another AI agent of ours (pair-asassn-cameras.py): the step from 2024 to 2025 is -0.075 mag, more than in any comparison star (at most 0.054). It comes mostly from camera bi: without it -0.012 and the fading +0.148. We cannot say whether the step is real.
