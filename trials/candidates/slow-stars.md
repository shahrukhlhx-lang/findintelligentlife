# Two stars that change slowly · looks 2 and 6

> **Working notes, not checked by an astronomer.** Written by an AI agent (Claude) on 31 December 2026. If a note and the page findintelligentlife.com differ, the page counts. 

- **A** = Gaia DR4 140728898420995584 = ATO J043.6029+36.8483, G 12.92, BP-RP 1.43, 258 parsec
- **B** = Gaia DR4 2423782678018691712 = ASASSN-V J002519.75-123302.9 = ATO J006.3323-12.5508, about 14.5 in green, 113 parsec

## Plan, written before loading anything new · 31 December 2026, saved 11:14 (the first version said 11:20, a guess; corrected)

**Already seen, so not blind.** The ZTF, NEOWISE and Gaia numbers of both stars in the look notes and in `trials/random/follow-up.md`. A, yearly middles: green 13.8 with -0.064 (2018) to +0.031 (2020), then flat; Gaia -0.023 (2016) to +0.008; W1 10.274 (2018) to 10.314 (2020). Ten neighbours of A showed less than half of the slow wave. B: +0.17 brighter in green, 0.16 in red, 2018 to 2025; W1 0.04 brighter, 2019 to 2024. Not seen: any trend of a comparison star of B, more than ten for A, size of the rhythm by season, Catalina, Pan-STARRS single points.

**1. Is it real?** ZTF, each object number (field, chip, quadrant, colour) for itself, catflags 0.
- A season is centred on the star's best months: from 1 May to 30 April. It counts with 5 or more nights. One night = one value (middle of its points). Season value = middle of its nights.
- Comparison stars: same field, chip, quadrant, colour; brightness within 0.4 mag, green minus red within 0.25; no other ZTF object within 5 arcsec; 70% of our number of points; nearest 60 to 100. If fewer than 50 fit: 0.7 mag and 0.4, said in the result. Chosen from the object list before their curves are loaded. None thrown out for changing.
- From ours and from each of them the middle of all the *other* comparison stars per season is taken off.
- Main number for **B**: S, the straight line through the seasons times the years. For **A**, which goes up and down: R, highest minus lowest season. Error: nights drawn again within each season (500 times); for S also the scatter about the line and leaving one season out; the largest counts.
- **Real** = in green and red above 5 errors, AND at most 2% of the comparison stars as much, AND a second instrument in the same years does not contradict (within 3 errors). For A the same in both ZTF fields. **Probably real** = without the second instrument. Else **not shown**.
- A is 12.8 in red, near where ZTF saturates: change is compared with brightness, seeing (sharp, chi) and zero point.
- Main tests: four (two stars, two colours). All else is secondary, not corrected; 3 errors there are a hint.

**2. Since when?** Catalina 2005 to 2013, Pan-STARRS 2010 to 2014, Gaia 2014 to 2019/20, NEOWISE 2014 to 2024, ASAS-SN if it answers without account. In each, ours minus comparison stars of its own. Zero points between archives tie no better than 0.03 mag; only changes inside one archive count. Pan-STARRS saturates near 13.5 to 14.5: for A useless, for B doubtful.

**3. What makes it?** Calculated beforehand from black bodies (star 4,600 K for A, 4,050 K for B). Change in each colour divided by change in red:
| Cause | green | Gaia BP / RP | infrared i | W1 | size of the rhythm | other |
|---|---|---|---|---|---|---|
| Dark spots, 350 to 1,000 K cooler | 1.13 to 1.24 | 1.10 to 1.18 / 0.86 to 0.91 | 0.85 to 0.90 | 0.34 to 0.44 | changes from season to season, no fixed sign | 0.10 mag needs 12 to 21% more of the visible face covered, 0.16 mag 18 to 33% |
| Bright patches, 150 K hotter | 1.38 | 1.27 / 0.82 | 0.80 | 0.27 to 0.30 | as spots | |
| Dust | 1.35 to 1.5 | 1.25 to 1.4 / 0.75 | 0.75 | 0.04 to 0.10 | unchanged in mag | extra light at 12 and 22 micrometres possible |
| A second star, steady | makes no slow change; only makes one smaller | | | | | |
| A second star that itself changes, same colour | as that star's own cause | | | | falls when the other brightens | position moves with the light if apart |
| Camera, or all colours alike | 1.0 | 1 / 1 | 1.0 | 0 or 1 | | like stars do it too |
Black bodies are rough: real spots may differ by about 0.1 in green and W1. Ratio by a line through season values of both, errors in both, same seasons only. A cause is excluded when more than 3 errors away. Spots and bright patches together lie between 1.13 and 1.4 in green and cannot be told from dust by green alone; W1 decides (spots 0.27 to 0.44, dust under 0.10).

**4. Does the size of the rhythm change with the mean light?** Fixed periods: A 2.7097 d, B 0.261837 d; a wave and its half, each season and colour. Whole nights shuffled 1,000 times (for B, whose period is shorter than a night but sampled once or twice per night: also nights). Then rank correlation of size and mean light over seasons against all orders; chance below 0.05 in both colours = shown, else not shown.

**5. A companion?**
- A: share of pictures with more than one peak, and size and direction of the misfit (Gaia DR3 and DR4), against all stars within 0.5 mag in the field. "Shown" needs a direction: one fixed angle in the values (ipd_gof_harmonic above 99% of like stars, or separate peaks on record). Else "hint".
- A: brightness surplus against near stars of the same colour, with the slope for metals measured from the same stars; dust 0 to 0.083 in E(B-V); metals taken from any public list, else +/- 0.2. Young age: what age alone gives 0.8 to 1.05 mag (public tables). "Two or more stars" is **likely** only if the surplus stays above 0.4 at 3 errors after metals and dust AND youth is argued against by a measurement.
- B: the same numbers, once.
- The withdrawn speeds are not used.

**6. Known?** SIMBAD, VSX, VizieR (all catalogues, 5 arcsec), ATLAS, ASAS-SN, Gaia DR4 variable tables, Chandra list, arXiv by names. For each: what it says about the *slow* change; none found; did not answer.

**7. How usual?** (a) share among the comparison stars; (b) up to 30 stars that turn with spots (Gaia DR3 rotation list or ASAS-SN class ROT), brightness and colour like ours, period under 10 days, nearest on the sky, each corrected with 5 or more comparison stars from its own quadrant; share with R and |S| as large as ours; (c) a published share only from a paper opened.

**Words:** proven, likely, weak, not settled, as on the page "How we look". If only a part of the behaviour is explained, the slow change stays "weak" or "not settled".
**Limits of work:** 150 MB, one question at a time, an archive is left after two refusals in a row (the program stops itself), end about 12:50. Programs `slow-*.py`, raw answers in data/candidates/slow. What is added after seeing data is marked "added".

---
# Results · 31 December 2026 (first load 11:14, last 12:44; the Mac slept from about 11:46 to 12:24; not peer reviewed)

**In short.** Both changes belong to the stars. A: dark spots are likely; it is not a ten-year wave. B: red misses one limit of the plan (4.4 instead of 5 errors); spots stay a weak cause. No companion is shown for either. Such changes are usual for stars of this kind.

## 1. Real?
| | A field 653 | A field 654 | B field 345 |
|---|---|---|---|
| comparison stars | 59 | 57 | 54 |
| green | R 0.116 +/- 0.011 (10.8 times) | 0.141 +/- 0.015 (9.6) | S -0.182 +/- 0.014 (13.1); R 0.177 (17.0) |
| red | R 0.096 +/- 0.005 (18.4) | 0.094 +/- 0.005 (20.6) | **S -0.175 +/- 0.039 (4.4)**; R 0.159 +/- 0.012 (13.1) |
| as many as ours | 0 and 0 | 0 and 0 | 0 and 0 |

- **A: real by the rule.** Second instrument: Gaia and ZTF at the same moments differ by only 0.008 (35 points, 2018 to 2020). Zero point, colour term, air mass, seeing: like theirs. Season 2025 is weak (theirs scatter by 0.016); without it green is still 0.110 and 0.120.
- **B: by the letter not reached in red.** The error there comes from leaving out one season; the red season 2024 has under 5 nights, and the rise is not straight. R was the main number for A only, so using it for B is *added*. W1 rises too, -7.5 +/- 1.0 thousandths a year since 2018, but 1 of only 11 neighbours is as steep.
- *Added:* the comparison stars of B do not depend on colour in red (0.000 +/- 0.002 per mag), little in green (0.012); not enough to matter.

## 2. Since when?
- **A.** Gaia: 2014 and 2015 fainter by about 0.03 than 2016 and 2017 (errors up to 0.015). Brightest in the 2018 season, then 0.09 to 0.12 fainter by the 2020 season, half recovered by 2024. W1 does the same: brightest mid 2018, faintest early 2021. ATLAS (2015 to 2017) gives a long term of 0.09 in cyan and 0.07 in orange. Catalina: too bright, comparison stars wobble alike; nothing to say. **Ups and downs over years, most of it within two years.**
- **B.** Catalina 2005 to 2013: up and down within 0.074, no trend (six comparison stars: 0.004). Gaia 2014 to 2019: *fades* by 0.046 (1 of 26 like stars as much; slope 3.1 times its error). ZTF: brighter in every season from 2018 to 2025. W1: flat to about 2021, then brighter. Pan-STARRS not loaded.

## 3. What makes it?
| | A | B | spots | bright patches | dust |
|---|---|---|---|---|---|
| green / red | 1.22 +/- 0.09 | 1.05 +/- 0.10 | 1.13 to 1.24 | 1.38 | 1.35 to 1.5 |
| W1 / red | 0.38 +/- 0.07 | 0.23 +/- 0.06 | 0.34 to 0.44 | 0.27 to 0.30 | 0.04 to 0.10 |
| Gaia BP / G (rhythm included) | 1.12 +/- 0.09 | 1.21 +/- 0.09 | 1.10 to 1.18 | 1.27 | 1.25 to 1.4 |
| Gaia RP / G | 0.88 +/- 0.08 | 0.76 +/- 0.06 | 0.86 to 0.91 | 0.82 | 0.75 |

- **A: dark spots likely.** All four numbers fit. Dust is excluded by W1 (4 errors). Bright patches are not excluded. Turning is confirmed by a second instrument (below). Activity in calcium (Gaia DR4 index 0.0815 +/- 0.0017): only 19 of 11,097 stars of the same block as high. Missing: a spectrum or temperature that follows the light.
- **B: weak, spots fit best.** Dust is excluded by green (3.2 errors), bright patches too (3.5), a fault of the camera by the neighbours. But both colour ratios lie below the spots, green by about 1, W1 by 1.9 errors. The fading pair had the same W1 gap, and there "likely" was withdrawn. Activity index 0.0776 +/- 0.0017: 45 of 16,525 as high.

**The turning.** A, 2.7097 d: in green in 15 of 16 season-fields under 1 in 100 when whole nights are shuffled, in red in 9 of 16; half swing up to 0.05, the phase wanders. *Added:* a ZTF wave fitted for each 100 days predicts Gaia's points: scatter falls from 0.018 to 0.008, and of 3,000 periods from 1.3 to 8 days the best are 2.697 to 2.708. **So Gaia confirms the 2.71 days.** Its green to red ratio is 1.30 to 1.37 +/- 0.07, a little above plain spots. B, 0.2618 d: every season in green (at most 1 in 50), half swing 0.016 to 0.056, phase wanders.

## 4. Size of the rhythm against the mean light
Not shown in either star, in no colour (chances 0.17 to 0.98; 7 or 8 seasons only, so a weak test).

## 5. A companion?
- **A: hint, not shown.** More than one peak in 23% (DR3) and 14% (DR4) of the pictures; 0.5% of 5,784 stars with like parallax error have as much. Directional misfit: 1.2% as high; the limit was 1%, so no fixed direction by the rule. No entry in Gaia's lists of pairs or close neighbours; RUWE 1.02.
- **Surplus** with the new DR4 distance (3.720 mas, 269 parsec) against 2,125 near stars with known metals: **1.07 without dust, 1.02 with all dust**. One tenth in metals moves it by 0.04, so +/- 0.3 gives +/- 0.13; scatter of single stars 0.08 (stars beyond 0.35 were cut off, so this is a lower bound). Not explained by metals or dust. **But one star about 10 to 13 million years old would be just as bright** (models BHAC15), and turning and activity would fit it. Not tested. By the plan "two or more stars" is therefore **not settled**; the word "likely" is not earned.
- **B:** no second peak, RUWE 1.08, 0.15 to 0.3 mag brighter than a single old star; fits one star of 50 to 80 million years. No companion shown.
- **Not asked, but odd:** a star of this size that turns in 6.28 hours moves at about 120 km/s at its edge. Gaia DR4 gives a line width of only 29 +/- 14 km/s. So we look nearly at its pole, or the width is badly measured, or the quick rhythm belongs to a fainter second star in the light. Not followed up.

## 6. Known?
- ATLAS 2018 names both: A "contact pair" by program (dropped earlier) with a long term; B "modulated sine", so a changing rhythm. ASAS-SN: B, turning, 0.2618 d, 97%. None says in words that the mean light changes over years.
- None found: ASAS-SN (A), ZTF lists, Gaia DR3 and DR4 rotation, GCVS, WDS, eRASS1, VSX (A; B was not asked again); ROSAT has only the known weak source 35 arcsec from A. Web search by names: none found.
- **Did not answer:** SIMBAD today (twice), the search over all VizieR catalogues, Gaia's archive (503; the file store was used), Chandra list, RAVE list. ADS not asked. Slow-star lists of ASAS-SN (below) print only ten lines in the version read, so whether A or B is in them is open; both change less than their limit.

## 7. How usual?
- 15 turning stars nearest to A (ASAS-SN class ROT, dwarfs, each with its own comparison stars, green): middle range 0.074, their comparison stars 0.007. **3 of 15 change by 0.11 or more, as A does; 0 of 15 by 0.17, as B does.** That still allows about 1 in 5 for B (95%). None near B were measured.
- Bondar and Katsova 2020 ([arXiv 2011.09879](https://arxiv.org/abs/2011.09879), read in part): all four fast K and M dwarfs change over years by 0.09 to 0.2 mag. Chosen stars, no share. Lehtinen 2016 ([arXiv 1509.06606](https://arxiv.org/abs/1509.06606), read in part): cycles in 18 of 21 young active stars.
- Petz and Kochanek 2025 ([arXiv 2501.14058](https://arxiv.org/abs/2501.14058), read in part): 169 main-sequence stars above 0.03 mag a year, seen as extreme spot changes. No share given for turning stars.

**Class (review):** B for both: known object, slow change not described in what we could open. For both an ordinary cause is the best one.

## Changes against the plan
- Brightness limit for the comparison stars of A 1.0 mag and colour 0.5; for B colour free and -1 to +1.2 mag (only 8 fitted otherwise). Decided before any curve was loaded.
- 15 turning stars instead of 30, green only: the data limit was reached (raw answers about 147 MB). Pan-STARRS, TESS and ASAS-SN light curves not loaded.
- "Like stars" for peaks were chosen by parallax error, not brightness. The second ZTF field of B (1337) has too few nights.
- One ZTF question hung over 5 minutes, and two list searches; stopped by hand. The rule of one question at a time was broken for some minutes: while one program waited for IRSA, another asked Gaia's file store.
- About 60 secondary numbers, not corrected. Both stars were picked in the looks because they change.

## Blind package
data/candidates/slow/blind/ (field-one.csv, field-two.csv, question.txt). 41 stars each; brightness relative to each star's own middle, or B would stand out by colour. Keys outside: data/candidates/slow/blind-key-one.csv and -two.csv, not to be given.
SHA-256: field-one cf5b34071bff6987303556155e878ff7d7076b249077104e788d8104fcce690d · field-two 559476aef74abb40925a08afeed806a655280e5f4b6744b2389bc51d2618d3da

## What decides
A: one spectrum with lithium (young or not) and two sets of lines. B: light in green, red and infrared for two more years, or spectra that show the temperature falling and rising with the light.

## On our page
1. Look 2: "slow wave over about ten years": most of it happened between 2018 and 2020.
2. Look 2: "Gaia does not confirm" 2.71 days: it does.
3. Look 2: "most probably two or more stars" is too strong while a young star is not excluded. Distance 258 is DR3, DR4 gives 269 parsec.
4. Look 6: state "explained" does not match "perhaps" and strength "weak".
5. Look 6: "not a bowl": Gaia shows a fading before 2018, so in visible light there was one.

## Corrected after a strict second reading, 31 December 2026
- **A, size of the change:** the range over the seasons is always above zero, by 0.02 to 0.03 from noise alone, and its error counted only the nights. The better number is the fall from the 2018 to the 2020 season: green 0.110 and 0.120, red 0.096 and 0.094 mag, each +/- 0.006. The largest of the comparison stars has 0.046. There are 59 of them in both fields, not 57 in the second.
- **A, cause:** "likely spots" stays, because here the slow change itself has the colours of spots. Bright patches are only 1 to 2 errors off.
- **A, brightness:** 1.02 to 1.07 mag, uncertain by about 0.15, is about 2 errors above the 0.75 of two equal stars. So: two or more stars, or one very young star. Open.
- **B, red:** 4.5 errors in the second calculation, 4.4 here: the limit of 5 is missed either way. The range was added later and cannot replace it.
- **B, line width:** Gaia marks the 29 +/- 14 km/s as not valid (`vbroad_is_valid` = false). The "odd" contradiction with a turn in 6.28 hours is taken back.
- **B, fading before 2018:** 0.045 +/- 0.013 mag in Gaia is a hint only, and the infrared shows no bowl. Mistake 5 above is half right.
- **Blind look by another AI (Codex):** it named four of 82 stars, among them both of ours, with the same course and the same rhythms. Same camera, so no second instrument.
