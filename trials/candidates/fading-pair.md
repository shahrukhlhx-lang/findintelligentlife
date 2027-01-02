# The fading pair · Gaia DR4 5683319842414951936 · RA 139.95098 Dec -15.71917

> **Working notes, not checked by an astronomer.** Written by an AI agent (Claude) on 31 December 2026. If a note and the page findintelligentlife.com differ, the page counts. Read the last part first: it takes back one conclusion.

**Later, 1 January 2027: the fading is now called "probably real", not "real". No second telescope has usefully tested the years after 2019, and a fault that hits only this star is not excluded. The text below keeps the words of its time.**

## Plan, written before loading anything new · 31 December 2026, 10:13

**Already seen, so not blind:** the look 4 notes; one ZTF file of this star (yearly middles: red 16.68 to 16.78, green 17.31 to 17.43, 2018 to 2025); one Gaia G curve (0.06 fainter in 2019, 7 points); one Gaia line on the eclipses: period 6.92983 d, middles at phase 0.1413 and 0.6226 counted from day 2718.579 (2455197.5 + that), full widths 0.134 and 0.081, depths about 0.42 each. Gaia: G 16.77, BP-RP 1.07, parallax 0.088 +/- 0.040 mas, RUWE 1.00. Not seen: any trend of a comparison star but one, eclipse depths by year, colours by year, other archives.

**Question 1. Is it real?** (main test, ZTF)
- Outside the eclipses: phase further than 0.075 from the first and 0.050 from the second middle. catflags = 0. Each object number (= field, chip, quadrant, colour) for itself.
- A season is August to July. A season counts with 5 or more points. Value: middle (median). Trend S: straight line through the season middles, all seasons equal weight; its uncertainty from the scatter of the season middles around the line and from leaving out one season at a time (the larger one). Not from single points.
- Comparison stars: same field, chip, quadrant and colour; middle brightness within 0.4 mag, green minus red within 0.25 of ours; no other ZTF object within 5 arcsec; at least 70% of our number of good points; the nearest 100 on the sky, at least 50. Chosen from the object list before their curves are loaded. No star is thrown out for being variable: they are counted. The middle of all comparison stars per season is taken off ours, and off each of them.
- **Real** = in both red and green, S of ours minus theirs is above 5 times its uncertainty AND at most 2% of the comparison stars change as much, AND a second instrument that covers the same years does not contradict (difference within 3 of its uncertainties). **Probably real** = the first two only. Otherwise **not shown**.
- Also: change of zero point, colour term, seeing, chi and sharpness over the seasons, for ours and theirs.

**Question 2. What makes it?** What each cause predicts:
| Cause | Prediction |
|---|---|
| Fault of the camera or calibration | Comparison stars of like colour fade too, or only one quadrant or archive shows it |
| Neighbour in the light | A star within about 5 arcsec; the position shifts as the light falls |
| Dark spots | A wave with the orbital (rotation) period whose size changes from year to year; green changes a little more than red (ratio about 1.05 to 1.35); depth of eclipses changes by some hundredths; ups and downs over years; signs of activity (X-rays, H-alpha, infrared) |
| Dust in front | Green to red ratio about 1.35 to 1.5; depths in magnitudes unchanged; infrared (W1) nearly unchanged, under 0.01 |
| A third star, constant or fading, in the light | Depth changes in one direction. If third light goes away, both eclipses get deeper: 0.10 mag gone from the sum means about 0.04 more depth for an eclipse of 0.42 |
| Orbit turns (third body) | Both depths and widths change clearly, light outside does not. Times of the eclipses move |
Limits: a depth change counts above 3 times its uncertainty. A ratio excludes a cause when it lies more than 3 uncertainties away. A cause is *proven* only if an independent list or measurement shows it; *likely* if one test is missing; otherwise *weak* or *not settled*.
- Depth: middle of points within 0.012 of the eclipse middle, minus the light outside of the same season; two halves (2018 to 2021, 2022 to 2025) and seasons when 3 or more points. Times: a fixed eclipse shape moved in phase for each half.
- What are the two stars: Gaia distance, colour, dust map, temperatures as far as public data allow.

**Question 3. Other years.** CRTS 2005 to 2013, Pan-STARRS single epochs 2010 to 2014, Gaia G, BP, RP 2014 to 2019, NEOWISE by half-year, ASAS-SN, TESS. Each tied to comparison stars of its own; zero points between archives cannot be tied better than about 0.03, so only a change inside an archive counts, or a change of the difference to the same comparison stars. ATLAS forced light needs an account: left. Old plates: at 16.8 mag near or below their limit with errors of 0.1 or more: only if easy.

**Question 4. How usual?** (a) share of the comparison stars that change by 0.10 mag or more in the same years; (b) up to 60 eclipsing pairs from Gaia DR4 with a period of 2 to 30 days, G 15.5 to 17.5, nearest on the sky, measured in the same way, eclipses taken out by Gaia's own widths.

**Question 5. New?** SIMBAD, VizieR all catalogues within 5 arcsec, VSX, ASAS-SN, ATLAS (Heinze 2018), ZTF (Chen 2020), CRTS, Gaia DR3 and DR4, TESS lists, ADS or arXiv by names. Answer for each: what it says, none found, did not answer. A search that finds nothing is not proof that nobody has seen it.

**Number of main tests: two** (red and green trend). Depth (2 eclipses x 2 colours), colour ratio, times, wave and other archives are secondary: about 15 further tests, not corrected, so 3 uncertainties there are a hint and not a proof. What is added after seeing data is marked "added".

**Programs:** trials/candidates/pair-*.py. Raw answers with address, time and SHA-256: data/candidates/pair (not in git). Limit 200 MB.

---
# Results · 31 December 2026, 10:52 (first load 10:13; not peer reviewed)

**In short: the fading is real. The pair shows a wave with its orbital period, likely from dark spots. What makes the slow fading is not settled: spots, dust and a fading third star are open.** We found no description. ADS was not searched and about 80 Gaia tables were not asked, so we do not claim it is new.

## 1. Real? Yes, by the rule of the plan
ZTF field 314, chip 12, quadrant 2; 100 comparison stars (357 fitted the rule, nearest 100 taken); 177 red and 147 green points outside the eclipses.

| Season from August | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 |
|---|---|---|---|---|---|---|---|---|
| red, corrected with the 100 stars | 16.670 | 16.692 | 16.712 | 16.721 | 16.730 | 16.745 | 16.766 | 16.784 |
| green | 17.312 | 17.297 | 17.346 | 17.353 | 17.371 | 17.376 | 17.407 | 17.433 |

- Ours minus theirs over 7 years: **red 0.106 +/- 0.006 (18 times its uncertainty), green 0.125 +/- 0.019 (6.7 times)**. Largest change among the 100: 0.013 in red, 0.036 in green. **None of 100 as much.** Their middle stays within 0.004 (red) and 0.009 (green).
- Added: without the first season (2 nights in red, 1 with a wider mask, 5 in green) red is still 14.5 times, green 6.7 times its uncertainty.
- Zero point, colour term, air mass, fit quality: same for ours and theirs. Position steady to about 0.1 arcsec. No other Pan-STARRS object with more than 8 detections within 15 arcsec.
- Gaia in the shared seasons 2017, 2018, 2019, put on the ZTF red scale with 66 stars (scatter 0.007): 16.659, 16.678, 16.721 (the last from 2 points). ZTF: 16.670, 16.692, 16.712. No contradiction. But **the greater part of the fading, after 2019, rests on ZTF alone** (two colours, one camera).

## 2. Other years
- CRTS 2005 to 2013: flat, +2 +/- 3 thousandths per year, all seasons within 0.04 (17 comparison stars). Pan-STARRS 2010 to 2014 on the ZTF scale: red 16.69, green 17.33, few nights. Gaia 2014 to 2018: 16.63 to 16.68, with quick changes of +/- 0.04 where Gaia's errors are 0.004 and like stars stay within 0.002.
- So: **no comparable fading from 2005 to 2013. Between 2010 and 2018 the level moved between 16.63 and 16.69. From the 2018 season on it fell every season to the last ZTF point (April 2025), 0.09 to 0.16 below the level of 2010 to 2018 in red.** No turn and no repeat seen. After April 2025 nothing.
- NEOWISE W1 since 2018: -3 +/- 5 thousandths per year (red: +15). The infrared did not fade as much.
- TESS sectors 8, 35, 62, 89: 14 or more eclipses at the expected times. The star is lost in stray light of a brighter neighbour, so no brightness level from TESS. Sector 99 (January 2026): the file holds only zeros.

## 3. What makes it
| Cause | Verdict | Number |
|---|---|---|
| Fault of the camera | excluded | 0 of 100 like stars |
| Orbit turning, third body moving the pair | not supported | eclipse times 2019 to 2025 fit one period, 6.92996 +/- 0.00003 d (chi2 4.1 for 5); depths unchanged; it would not dim the light outside |
| A loss equal in all colours | excluded, 3.4 uncertainties | W1 against red |
| Dust | not excluded by colour | green to red 1.17 +/- 0.21 (dust about 1.4, spots 1.05 to 1.35). It does not explain the wave below |
| A third star in the light that fades | not excluded | the depth should grow by 0.04; measured red 0.00 +/- 0.03 and 0.05 +/- 0.06, green 0.03 +/- 0.08 and 0.01 +/- 0.08. Gaia sees one point (RUWE 1.00) |
| **Dark spots** | **Wave: likely. Slow fading: not settled; W1 fades less than spots predict (1.5 to 1.8 uncertainties)** | a wave with the orbital period grew: red half swing 0.008 +/- 0.005 in 2020, 0.022 in 2022, 0.036 +/- 0.007 in 2023, 0.029 +/- 0.006 in 2024 (none of 1,000 shuffles of single points as strong in 2023 and 2024); green the same in 2024, at nearly the same phase. Added: a free search from 3.2 to 9 days gives 6.95 and 6.89 days, the orbit is 6.93 |

"Likely" and not "proven": the wave is likely from spots; that the same spots make the slow fading is inferred. Missing: a spectrum with signs of activity, or a temperature that falls with the light. Gaia's H-alpha value (0.06 +/- 0.11) and no X-ray source within 60 arcsec (ROSAT, eROSITA) say nothing at this distance.

**The stars:** Gaia and StarHorse give about 5,100 to 5,200 K, about 6 kpc (4.5 to 10), metal-poor (about -0.5), together about 7 times the Sun's light. These values treat the pair as one star. Two similar, slightly swollen stars (subgiants) on a round orbit (eclipses 0.5005 of a period apart); the deeper eclipse is 0.35 to 0.40 mag in red, the other 0.28. This is the usual home of RS CVn stars, pairs known for large spots.

## 4. How usual?
- Like stars in the same quadrant: 0 of 100 changed by 0.1.
- Eclipsing pairs (Gaia DR3 list, 2 to 30 days, 15.5 to 17.5 mag, within 7 degrees; 55 found, 48 measured in green, 46 in red): season middles spread by 0.1 or more in **4 of 48 (green), 3 of 46 (red)**; a slope as large as ours in 2 and 1, some with large errors. These pairs were not corrected with comparison stars, so this is no rate.
- Petz and others 2025 ([arXiv 2507.07174](https://arxiv.org/abs/2507.07174), pages 1 to 8 read): 426 of 5.7 million stars of g 14.5 to 15 change by more than 0.03 mag a year. Ours changes by 0.015 to 0.018 and is fainter, so it lies outside that search. Their subgiant group shows just this: "a steady trend over the decade of observation with shorter periodic variability", in the region of RS CVn stars.

## 5. New?
| Asked | Answer |
|---|---|
| SIMBAD (Harvard copy) | eclipsing pair; 1 paper, the Gaia DR3 list (2023A&A...674A..16M). No slow change |
| VSX | type E, 3.1152 d (wrong period), Gaia. No slow change |
| VizieR, all catalogues, 5 arcsec (South African copy; Strasbourg did not answer) | 44 catalogues with the star, among them Arevalo+ 2026 (ZTF, class EA). No slow change |
| ASAS-SN variables, ATLAS (Heinze 2018), ZTF periodic and suspected (Chen 2020), CRTS north, GCVS, Gaia rotation, ROSAT, eROSITA | none found (lists do hold other stars within 1 degree) |
| CRTS south, TESS eclipsing list (Prsa 2022) | none found, but they hold nothing within 1 degree either, so this says little |
| Gaia DR3 and DR4 tables | eclipsing; DR4 period 6.9298. The archive refused again and again (503); about 80 of the 113 tables were not asked, so other DR4 lists of variable stars are open |
| ASAS-SN photometry database | no source here |
| arXiv by three names | none found (searches abstracts, not full text) |
| ADS | **did not answer** our question (page needs a browser). Not searched |
| ATLAS forced light, ZTF forced light | need an account, left |

## Changes against the plan, and weak points
- Pairs of question 4 from Gaia DR3 instead of DR4 (archive refused), 55 instead of 60. ASAS-SN Sky Patrol light curves not tried further: 17.3 mag in green is at its limit. Old plates not tried.
- One program (pair-gaiatables.py) asked Gaia about ten times through "503" before it was stopped; the rule was to stop after two.
- The eclipse middles of Gaia DR4 are off by 0.016 and 0.004 of a period (TESS). The masks were wide enough.
- Depth in pair-depth.py had the width free and was useless; pair-depth2.py takes the width from TESS (added).
- Added: pair-wave.py (phase, free period), pair-robust.py, pair-depth2.py.
- About 30 secondary numbers, not corrected. The two main tests were fixed before, but the fading itself was already known to us from look 4, chosen among 7,005 stars.

## For a blind second reader
data/candidates/pair/blind/ (light.csv, question.txt): 41 stars under random numbers, raw ZTF rows, no names, no hint. Key, question and answer: `outside/second-look/look-04-pair/`.
light.csv SHA-256 00cb40eaeb5e20a28c83def3654f7f23952838c24c4d25b5143e2c668fbb408e

## What one observation would decide
One spectrum (Ca II H and K, H-alpha) outside the eclipses: strong emission in the cores makes spots nearly certain. Cheaper: any new brightness point in 2026 or 2027 tells whether it goes on or turns.

## Corrected after a check by another AI agent, 31 December 2026
The other agent counted again with its own programs. Confirmed: the fading (red 0.106 +/- 0.005, green 0.126 +/- 0.014; 0 of 100), the wave (whole nights shuffled: none of 1,000 as strong in red 2023, red 2024, green 2024), no equal loss in all colours. **Withdrawn: "likely spots" as the cause of the slow fading.** The infrared (W1 change per red change -0.2 +/- 0.4) leans against spots, which predict 0.4 to 0.5; dust predicts 0.07. The control pairs have no correction by comparison stars, and their periods may be wrong.
Missing from public data: ADS full text and the other Gaia tables; a second camera after 2019 (ATLAS, account needed); infrared and red fitted together; better control pairs; a model of both stars. Missing from people: a spectrum, new brightness points, an astronomer.

## Added, 31 December 2026, 21:13: infrared against red, half-year by half-year (pair-infrared.py)
Change per red change: **W1 -0.29 +/- 0.47** (35 like stars), W2 -2.1 +/- 1.4 (33 like stars). W1 is off by 1.6 uncertainties from spots (0.45), 0.8 from dust (0.07), 2.7 from a loss equal in all colours (the earlier number was 3.3 to 3.4, so "excluded" is now too strong for that by this way of counting). W2 is too rough to say anything. **It does not decide between spots and dust.** NEOWISE has ended, so better numbers need a new reduction of the same pictures or another telescope.
An outside text says W1 was "brightest around 2018 and faintest around early 2020" for this pair. That belongs to the star of look 2, not to this one.

## Added, 31 December 2026, 21:25: other cameras after 2019 (only dates asked, no brightness seen)
| Camera | What there is | State |
|---|---|---|
| **DECam** (Chile, NOIRLab archive) | 38 reduced pictures centred within about 1 degree, 2016 to 2026: g 2016, 2018, 2021, 2024; r 2016, 2018, 2019, 2026; i 2017, 2018, 2021, 2026; z 2017 to 2024. Not yet checked: does our star lie on a chip, is it too bright (30 to 124 s), are those of 2026 public | **best second way.** Own plan with a fixed rule, a check by another AI agent, then cut-outs only |
| SkyMapper DR4 (Australia) | 29 measurements, December 2014 to April 2021; i in 5 seasons, r and g fewer | small check, few nights |
| ASAS-SN Sky Patrol 2 | server answers, but its star list holds 0 stars on this evening. Our star is 17.3 in green, near its limit | try again later |
| TESS | star lost in stray light | done, no level |
| ZTF pictures | same camera, no second witness | - |
Existing spectra: ESO timed out for the pair; DESI DR1: none within 0.02 degrees.

**DECam, checked closer, 21:29:** the 38 files counted above are fewer pictures (many stand there twice, in two versions); a wider question finds 54 files. The two of 2026 were taken yesterday, 30 December 2026, and are public only from **29 March 2027**. We do not use them before. Public: g 2016, 2018, 2021, 2024; z 2017, 2018, 2019, 2023, 2024; r 2016, 2018, 2019; i 2017, 2018, 2021. Best for the fading: **g and z**, because both reach 2024.

## Added, 31 December 2026, 23:29: wave and fading fitted together (pair-wave-and-fade.py)
Seasons with 9 or more nights, corrected with the comparison stars (this note said "no comparison stars" until 1 January 2027; the program always used them). 2018 to 2024: red 0.089 +/- 0.007 without the wave, 0.092 +/- 0.011 with it (2021 left out, 8 nights); green 0.115 +/- 0.017 and 0.119 +/- 0.016. So the wave on few nights does not make the fading.

## Added, 1 January 2027: other ways without the ATLAS queue (dates and names only, no brightness)
| Archive | What there is | State |
|---|---|---|
| ATLAS-VAR (J/AJ/156/241, asked at the VizieR mirror in China; the main server was down) | our star is **not** in it (none within 5 arcsec; the nearest entry is 5.8 arcmin away). It also covers only the first two years of ATLAS, before the fading | done |
| Las Cumbres (LCO) | 2 reduced pictures of 2025 without a filter, from a 0.4 m telescope; none from 2018 to 2024 | no series, not usable |
| ESO archive | infrared pictures of 2012, NGTS of 2016, nothing later that covers the place | done, too early |
The DECam pictures of 30 December 2026 (public from 29 March 2027) stay the best new second witness besides ATLAS.




**More archives asked by place, 2 January 2027 (outside AI's list; coordinates only, no brightness).**
| Archive | At our star | Does the search work? |
|---|---|---|
| KMTNet, KASI map of all pictures (30% of the sky) | **not covered**; nearest covered place about 0.8 degrees east | yes: galactic centre field covered |
| Subaru (HSC and others), Kiso, MITSuME, Kanata through SMOKA | none within 0.5 degrees; nearest small pictures of 2016 and 2023, 0.7 to 0.9 degrees away; HSC none within 1 degree | yes: COSMOS |
| Liverpool Telescope | none within 10 arcmin | yes: M51 |
| Isaac Newton and William Herschel | none within 30 arcmin | yes for the INT: M31 |
| CADC (CFHT, UKIRT and others) | one CFHT picture in i of 2006; DECam (known, 2017); infrared of 2006; NEOSSat 3 of May 2025, not looked at | answered |
| ESO raw pictures (VST, VISTA) | no VST; VISTA 2011/12; one EFOSC of 2020 nearby; an air glow camera (OASIS), useless for one star | answered |
| MAST (Hubble and others) | TESS, Pan-STARRS, GALEX, all known | answered |
| Swift, XMM | no Swift UVOT and no XMM pointing within 0.5 degrees; three short Swift pointings nearby without UVOT entry | answered |
| GOTO, MASTER, Rubin | no open search by place used: GOTO as the outside text says itself; the other two not looked at | - |
Done before: LCO, AAVSO, ESO products, DECam. **Result: no series from 2018 to 2024 besides ZTF and ATLAS.** (Corrected the same day: NASA's archive of asteroid surveys also has Catalina since 2019, see below.)

## 2 January 2027: two other surveys
Images of ATLAS and Catalina from NASA's open archive (CATCH), measured by us, star opened only after all trials. Per six years: **ATLAS o 0.082 +/- 0.010 (2018 to 2024), Catalina 0.077 +/- 0.023 (2019 to 2024); ZTF red 0.087 over the same seasons.** 0 of 27 and 0 of 26 comparison stars as much. Both trials missed the required 80% (78.5% and 66%), so by our rule: too rough to decide, no confirmation, but support. Plan, trials and result: pair-catch-plan.md, pair-catch-result.txt.
