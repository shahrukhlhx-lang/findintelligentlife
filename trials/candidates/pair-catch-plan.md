# A second and a third telescope from NASA's open archive · plan written 2 January 2027, 10:54, before any brightness in these pictures was measured
**What was found.** The Small Bodies Node of NASA's Planetary Data System keeps the pictures of asteroid surveys open to all; its tool CATCH searches by place (catch-api.astro.umd.edu). At our star it lists 7,146 pictures, among them ATLAS 2015 to 2026 (the same survey whose own service keeps us waiting) and Catalina, Mt. Bigelow, 2019 to 2026. We did not know this on 31 December. Lead: an outside AI text named asteroid surveys.
**Seen before, so not blind:** the ZTF fading and its season values. **Not seen:** any brightness of our star or of the comparison stars in ATLAS or modern Catalina pictures. Eight cut-outs were opened for their headers only.
**The test through the ATLAS service stays as it is** (pair-atlas-plan.md). It uses the same pictures, so it is no further witness; both results are told, whichever comes first.

**Pictures.** ATLAS: one a night for each of the four telescopes and each filter, the one with the deepest limit in the archive's list. Filter o decides. Catalina Mt. Bigelow (no filter): two a night. Cut-outs of 9.6 and 10 arcmin. Out: limit brighter than 17.8 (ATLAS) ; fewer than 15 setting stars measured; scatter of the setting stars around their fit above 0.08 mag.
**Measuring.** Gaia places with proper motion; the shift of the whole cut-out is set by the setting stars. Circle of 1.5 times the image sharpness (at least 2.5 pixels), sky from a ring of 5 to 9 times (at least 8 to 14 pixels). Out for a star: a pixel within the circle above 80% of saturation, or the circle over the edge.
**Setting stars:** Gaia, G 13.5 to 17.76, no other star less than 2.5 mag fainter within 12 arcsec, within 4.5 arcmin. Each picture gets a zero point and a colour term in BP-RP, robust; a star is never used for its own correction. Ours is never used.
**Comparison stars:** 31 of them, G within 1.0 and BP-RP within 0.4 of ours. None is taken out for being variable. 27 or more must be usable.
**Nights:** our eclipses out by the TESS times and the ZTF masks (0.075 and 0.050 of a period). Several pictures of a night: their median.
**Seasons** from August; a season of a telescope counts with 3 or more nights, a season in all with 8 or more.
**Value, ATLAS:** for each star one robust fit (Huber 1.5), seasons 2017 to 2025: a constant for each telescope and a value for each season. Ours minus the median of the comparison stars. Straight line through seasons 2018 to 2024, times six = D. All four telescopes worked in 2021, 2022, 2024 and 2025, so the tie does not rest on one year.
**Uncertainty E:** the largest of: scatter around the line; nights drawn again within telescope and season (300); the change when one telescope is left out (half the range); the spread of the same number among the comparison stars.
**Value, Catalina:** the same with one telescope, seasons 2019 to 2025, slope times six.

**Two main tests, each with its own answer.** Sizes to compare with: ATLAS o against ZTF red 2018 to 2024, 0.087 +/- 0.006; Catalina without filter against the middle of ZTF red and green, 0.10 +/- 0.02.
- **CONFIRMED:** D above 5 E, at most 1 comparison star changes as much (up or down), and D within 3 errors of the ZTF size. ATLAS also: still above 3 errors when any one telescope is left out.
- **FADING SEEN, SIZE DIFFERS:** the same but size further off than 3 errors.
- **CONTRADICTED:** D below 3 E, E under 0.02, and more than 3 errors from the ZTF size.
- **TOO ROUGH:** everything else.
**Trial first, our star closed:** comparison stars, each with a made-up wave (half swing 0.01 before season 2021, 0.03 after, period 6.93 days, random phase) and a fading of 0 or 0.09 in six years, 200 draws. Needed: 80% found above 5 E, at most 5% of the unchanged above 5 E. If a test fails the trial, its only possible answers are "too rough" and a number. Settings may be repaired after the trial only while our star is closed, and each repair is written here.
**Secondary, no verdict:** ATLAS c; Hawaii's two telescopes alone, 2016 to 2025; each telescope alone; Mt. Lemmon; seasons before 2018 and 2025 (did it begin, does it go on).
**If confirmed, the paper says:** "seen by a second telescope system", with the same authors' programs; not "proven", and nothing about the cause.

# Changes before any measurement, 2 January 2027, 10:55, after a referee on another maker's AI said NOT READY (8 points). Where they differ from the text above, these hold
1. **Tie between telescopes:** after all cuts the telescopes and seasons of a star must hang together (shared seasons), also with any one telescope left out; otherwise that fit fails. If ours fails: too rough.
2. **Middle:** each star is first set to its own mean over the seasons 2018 to 2024 that count for ours; the same comparison stars in every season; at least 27 (of those that pass the neighbour test, at least 20).
3. **Neighbours:** out if a Gaia star within 16 arcsec is less than 2 mag fainter, or within 12 arcsec less than 2.5 mag fainter; ours passes (none within 20 arcsec in the lists). Two other circles, 1.0 and 2.0 times the sharpness: the answer "confirmed" holds only if both also give D above 3 E.
4. **Seasons:** ATLAS at least 6 of the 7 seasons 2018 to 2024, with 2018 and 2024. Catalina at least 5 seasons, with 2020 and 2024; season 2025 is told apart and is not in the line. The ZTF size Z is the line through the ZTF season values of exactly the same seasons, times six.
5. **Colour of the light:** ATLAS o and Catalina's open light are not ZTF red. So the size agrees if D lies between 0.6 and 1.5 times Z (red) or within 3 errors of that range. *Contradicted* only if D + 3 E is under half of Z.
6. **E, all parts as errors of D (six-year change):** standard error of the line; leave out one season (jackknife); leave out one telescope (half the range of D); nights drawn again (the same nights for all stars); spread among the comparison stars. The largest counts. "3 errors" between D and Z: root of the sum of both squares.
7. **Trial:** one comparison star at a time plays our star and is taken out of the comparison; fading of 0 or 0.09, made-up wave at the true times. False "confirmed" at 0: at most 5%. False "contradicted" at 0.09: at most 5%. Found at 0.09: at least 80%.
8. **Repairs:** at most one round after the trial, written here, with our star closed. One ATLAS comparison star (5683296301698391040) was looked at on 31 December from the ATLAS service; if it is among the 31 it is taken out. The choice of pictures is fixed in pair-catch-pull.py as saved in b5ed411.

# Trial ATLAS, 2 January 2027, 11:48, our star closed: **not passed** (pair-catch-trial-atlas.txt)
27 comparison stars, steady: spread 0.007, largest change 0.027 (the two that looked restless in the first quarter of the pictures are calm with all of them; none was taken out). False "confirmed" 0%, false "contradicted" 0%. But a fading of 0.09 was found above 5 E in only 65% (69% with the one-telescope cases), needed 80%. Usual E 0.013. Largest parts: leaving out a season, and the nights drawn again; without the made-up wave it is not much better (75%). So the single picture a night is too noisy.
**The one repair for ATLAS, fixed now:** take all pictures of each night in filter o, seasons 2017 to 2025, not only the deepest one, and use the median of the night. Nothing else changes: no rule, no limit, no star. If the trial fails again, the answer can only be "too rough".

# Second trial ATLAS, 2 January 2027, 12:32, our star closed: **not passed, narrowly** (pair-catch-trial-atlas-2.txt)
All pictures of each night (3,805 kept of 4,304 in filter o; 4 could not be loaded). Added 0.09: above 5 E in 78.5% (71.5% "confirmed", 7% "one telescope decides"), needed 80%. 200 draws, so about 3 points of chance either way; the limit is not moved for that. False "confirmed" 0%, false "contradicted" 0%. Found middle 0.087, scatter 0.008, usual E 0.010. Comparison stars: spread 0.008, largest 0.015 of 27.
**By the rule written before:** no further repair. ATLAS through this way can only give "too rough" and a number. Our star stays closed until the Catalina trial is finished, so that nothing seen in ATLAS can lead a repair there.

# Trial Catalina Mt. Bigelow, 2 January 2027, 12:53, our star closed: **not passed, clearly** (pair-catch-trial-catalina.txt)
Seasons 2019 to 2024 nearly complete (2024: 57 of 62 nights; the server failed for the rest). Added 0.09: found above 5 E in 0%. Usual E 0.036, all of it from the spread of the comparison stars. False "confirmed" 0%, false "contradicted" 0%.
**Cause, looked for on comparison stars only:** their change goes with their brightness (correlation 0.6): bright stars seem to brighten, faint ones to fade. The camera's setting changed (gain 3.1 to 2.6 in May 2022, exposure 30 to 14 seconds in November 2023), and the pixels are large (3 arcsec). With the smaller circle the spread was 0.015.
**The one repair for Catalina, fixed now, all parts together:** (1) each picture also gets a term in brightness (Gaia G), from the setting stars; (2) main circle 1.0 times the sharpness, at least 1.7 pixels; the two check circles are 0.8 and 1.25 times (at least 1.4 and 2.1 pixels); (3) all pictures of each night, seasons 2019 to 2024, as far as the server gives them. No rule, limit or star changes. If the trial fails again: "too rough" and a number.

# Second trial Catalina, 2 January 2027, 13:30, our star closed: **not passed** (pair-catch-trial-catalina-2.txt)
856 of 864 pictures of seasons 2019 to 2024 (8 not given by the server). Added 0.09: confirmed in 66%, needed 80%. False "confirmed" 0%, false "contradicted" 0%. Usual E 0.014 (before 0.036), spread of the comparison stars 0.014, largest 0.062 of 26. No further repair.
**Extra check** (pair-catch-precheck.txt), fading of 0.090 put into the raw brightness before every correction: comes out as 0.087 (0.086 to 0.089) in ATLAS and 0.092 (0.091 to 0.095) in Catalina. The corrections do not take a real fading away.
Both trials are now closed as not passed. By the first version of this plan each test can give only "too rough" and a number. Whatever word the program prints as ANSWER for our star, the answer of both stays **too rough**. Our star is opened now, once.

# Result, our star opened once, 2 January 2027, 13:30 (pair-catch-result.txt)
- **ATLAS o: too rough to decide by the rule (trial 78.5 of 80); number 0.082 +- 0.010 per six years, seasons 2018 to 2024.** 8.1 E; 0 of 27 comparison stars as much; each telescope left out 0.071 to 0.092; other circles 0.083 and 0.081. The program prints CONFIRMED, because it does not know that the trial was not passed; this word is not used.
- **Catalina Mt. Bigelow: too rough; number 0.077 +- 0.023, seasons 2019 to 2024.** 3.3 E; 0 of 26 as much; other circles 0.075 and 0.084.
- ZTF red over the same seasons and the secondary looks: pair-catch-second.txt.
- Wording: "two other telescope systems show a fading in the same direction and of similar size; neither test passed our own sensitivity limit, so we do not call it a confirmation". Never "confirmed" or "proven".
