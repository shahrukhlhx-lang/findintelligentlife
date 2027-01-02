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

---
# Change of the plan, 1 January 2027, 00:52, before any ATLAS number of our pair was loaded
**What happened.** Four of the first eight requests, ours among them, stopped after four hours and went back into the queue without a result. One comparison star (5683296301698391040) came, also after four hours, and ends on 12 February 2025. So requests over all years seem to be cut at about four hours (our reading; ATLAS does not say so). Only this one comparison star was looked at. It shows two faults in the plan above:
1. "chi/N under 10" removes most good points of stars this bright (middle chi/N about 20), and more in some years than in others.
2. The two telescopes in Hawaii hold almost no nights in the seasons 2022 to 2024. The main test as planned could only have ended "too rough".

**New, instead of the lines above; everything not named here stays:**
- **Dates.** Not all years, but the same part of each season: 1 November to 31 March, seasons 2018 to 2024; longer in 2018 (1 October to 30 June), where one telescope has few nights, and in 2021 (to 31 May), where all four telescopes overlap. Seven short requests a star.
- **Stars.** Ours and at least 30 of the 40. Out by Gaia only: five with a neighbour within 16 arcsec that is less than 2 mag fainter (the one star that came is among them: its light follows the star width). 35 remain. Every star that arrives complete is used; at least 25 must be complete, as in the first plan.
- **Points.** The filter that ATLAS itself recommends, without a limit on chi/N: err 0; x and y between 100 and 10460; maj and min between 1.6 and 5; apfit between -1 and -0.1; limit fainter than 18.0; sky fainter than 17. Uncertainty under 0.1 mag. Eclipses out as before. One value (median) for each night and telescope.
- **Value.** Filter o, all four telescopes. For each star one fit: a constant for each telescope and a value for each season, every night the same weight, robust (Huber, 1.5). A telescope counts for a star with 3 or more nights in each of 2 or more seasons; the telescopes must be tied together by common seasons. A season counts with 10 or more nights in all; 6 of 7 needed, among them 2018 and 2024. Ours minus the middle of the comparison stars, season by season; straight line, equal weights.
- **Uncertainty of D:** the largest of: scatter around the line; leaving out one season; leaving out one telescope; nights redrawn within each telescope and season, 300 times; the scatter of the same number among the comparison stars.
- **Rule:** the same table and the same words as above (Confirmed: above 5 times its uncertainty, at most 1 comparison star as much, within 3 combined uncertainties of Z). Added: if leaving out any one telescope brings D under 3 uncertainties, or if a telescope cannot be left out, "Confirmed" becomes "Fading seen, one telescope decides".
- **Trial first,** on the comparison stars only: fadings of 0.05 and 0.10 mag planted; how many are found above 5 and 3 uncertainties is written down before ours is read. Fewer than half of the planted 0.10 above 5: we say beforehand that the test is weak.
- Filter c: secondary, the same way.
- The tie between the telescopes in Hawaii and those in Chile and South Africa rests on season 2021 alone. The paper says so.
**Read by another AI agent of ours, 1 January 2027, before 00:57:** "not ready", seven points; all are in the text above and in the programs, before any request in the new form.
The first plan is public (commit 57d8eea). The paper tells the change and its reason.
**Program tried on made-up light, 00:57:** no fading put in: +0.001 +/- 0.012; 0.10 put in: +0.098 +/- 0.012. (Made-up noise is kinder than the real one; the trial on the real comparison stars comes before ours is read.)

## The queue, read from the server's own code · 1 January 2027
github.com/lukeshingles/atlasserver, commit d456ec0 (27 December 2026), file forcephot/queue.py. Lowest number goes first: run time already used (half counts after 7 days) + expected time of each own request before it - a quarter of the time waited. So waiting does help, slowly. An account younger than 7 days counts as having used at least the middle amount of all users: ours is that young until about 7 January. Shorter requests are not preferred as such, but cost less. A request sent again loses its waiting time.
First request of ours: place 7,494 (12:55), 7,685 (13:10), 7,651 (15:55), 7,662 (16:14), 7,643 (16:21), local time.
**Only early and late seasons?** Looked at, not done: season 2018 is mostly Hawaii, 2024 mostly Chile and South Africa, and only 2021 ties them. With three seasons, leaving one out is no longer possible. The saving is at the end of the line, not for our star's own requests. The plan stays.
