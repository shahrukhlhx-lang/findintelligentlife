# Second camera for the fading pair: ATLAS · plan written 31 December 2026, 20:40, before any ATLAS number of this star or its comparison stars was loaded

**Why.** After 2019 the fading rests on one camera (ZTF). **Question:** does ATLAS, another camera with other software, show it in the same years?

**Known before, so not blind:** the ZTF result, red 0.106 +/- 0.006 over 7 years, and its season values (fading-pair.md).

**Data.** ATLAS forced photometry, "reduced" images (not difference images: their template was changed in 2018, 2020 and December 2026). Filter o decides, filter c is secondary. All dates from 1 August 2017 to the last day; the comparison with ZTF uses only the seasons 2018 to 2024 (season 2018 = 1 August 2018 to 31 July 2019). At least 6 of these 7 must count, among them 2018 and 2024; otherwise "too rough".
**Stars.** Ours and the nearest 40 of the 100 comparison stars of pair-comparison.csv, minus those with a Gaia star within 8 arcsec that is less than 3 mag fainter (ATLAS sees less sharp than ZTF); replaced by the next nearest, down to at least 25. The same neighbour test is made for ours: if ours fails it, the answer can only be "hint". Also told: much brighter stars within 1 arcmin of ours. Every star is asked at its Gaia place with its proper motion. A comparison star must have every season that is used. No star leaves because it varies.
**Points.** Kept: err 0, uncertainty under 0.1 mag, chi/N under 10, 5 sigma limit of the image fainter than 18.0 (a limit on the image, the same for all stars, so that faint points of a fading star are not removed first). Eclipses out by the ZTF masks, moved to the eclipse times found with TESS. One value a night (median). A season counts with 10 or more nights.
**Value.** Season median of ours minus the median of the comparison stars of that season (each first set to its own middle). Straight line through the seasons, equal weights. Uncertainty: the largest of (a) scatter around the line, (b) leaving out one season at a time, (c) the scatter of the slopes of the comparison stars. The telescopes (Hawaii two, Chile, South Africa) see through different glass: main test with the Hawaii two only, all four as a check.

**Rule, fixed now.** D = fading in o over seasons 2018 to 2024, end to end of the line. Z = the same line through the ZTF red values of exactly the same seasons, uncertainty by the same recipe (a) to (c).
| Result | Rule |
|---|---|
| **Confirmed** | D above 5 times its uncertainty, at most 1 comparison star changes as much (up or down), and D within 3 combined uncertainties of Z |
| **Fading seen, size differs** | the first two hold, but D is more than 3 combined uncertainties from Z |
| **Contradicted** | D is more than 3 combined uncertainties from Z, the uncertainty of D is under 0.02, and D is less than 3 of its own uncertainties above zero |
| **Too rough** | everything else |
o is redder than ZTF red; spots or dust would make D a little smaller than Z (dust about 0.8 of it). That is no contradiction and is not used to choose a cause.
**Secondary, a hint only:** the same in c; the seasons after April 2025 (does it go on or turn?).
**One main test.** Every result goes on the page of look 4, also "contradicted". A confirmation says the fading is real, not why, and not that it is new.

**Stars chosen, still before any ATLAS number:** the nearest 40 of the 61 stars left, after 34 of the 100 that lie outside our Gaia field and 5 that failed the neighbour test. Ours passes it, and Gaia shows no star 1 mag or more brighter within 1 arcmin. Test program: pair-atlas-test.py.

**Read by another AI agent of ours before any data, 31 December 2026:** "ready after these changes"; all six are in the text above. If the four telescopes together disagree with the Hawaii two, that is reported; the main result stays.
