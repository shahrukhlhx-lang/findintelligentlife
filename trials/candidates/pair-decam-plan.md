# Third camera for the fading pair: DECam (4 m telescope, Chile) · plan written 31 December 2026, 21:35, before any DECam brightness was measured. Separate from the ATLAS plan, which stays as it is.

**Seen before:** only dates, filters, exposure times and centres of the pictures (pair-decam-pictures.csv), and the ZTF result. **Pictures:** public, reduced ("InstCal") exposures of the NOIRLab archive, one version each: 35 exposures of 2016 to January 2024 in g, r, i, z and VR. The two of 30 December 2026 are not public before 29 March 2027 and are not used.
**Honest limit, known now:** few nights. The pair also moves up and down by about 0.03 within weeks (its wave). So one night is worth no more than about 0.03, however sharp the picture is.

**Which count.** Our star lies on a chip, at least 30 pixels from the edge, no pixel within 6 pixels marked bad, saturated or a cosmic ray, peak under 60% of the saturation value in the header; outside the ZTF eclipse masks (0.075 and 0.050 of a period) laid around the TESS middles. Short VR pictures of 10 s and all VR are left out (one night, no partner in later years).
**Measuring.** Only the one chip of each picture is loaded (about 5 MB each, under 250 MB in all). Light in a circle of radius 1.5 times the star width of that picture, minus the sky in a ring; the same circle for all stars of the picture. A second measurement with 2.5 times the width; if the two differ by more than 0.02 for our star against the others, that picture is left out and told.
**Comparison stars.** On the same chip in the picture: stars of pair-comparison.csv, plus Gaia stars with G within 0.7 and BP-RP within 0.2 of ours; no neighbour within 5 arcsec less than 4 mag fainter; same pixel rules. One constant for each star and filter and one offset for each picture are fitted together from the comparison stars alone (robust), because the pictures point differently. A star needs, in that filter, pictures both before August 2018 and after August 2020 (r has none after February 2019: there any two years). At least 8 stars per picture and 20 in all, otherwise "too rough". Our value: ours minus the offset of the picture.

**One main number, k.** All g, r, i, z values are fitted together: value = a constant for each filter + k x F(date), F = the fading that ZTF measured (green for g, red for r, i and z; before the first ZTF season the first value). **k = 1: DECam sees the same fading as ZTF. k = 0: none.** All values of one night in one filter are averaged; weights from the measuring error and 0.03 together; nights, not pictures, are the units (values of the same night in different filters share the 0.03). Error of k: the largest of the formal one (enlarged if the scatter is more than 0.03, never made smaller), leaving out one night at a time, leaving out one season at a time, and the spread of k of the comparison stars, each treated as if it were ours; ZTF's own error of F is added.
| Result | Rule |
|---|---|
| **Confirmed** | k above 3 times its error, k within 2 errors of the range 0.6 to 1, and at most 5% of the comparison stars with a k as large (up or down) |
| **Fading seen, size differs** | k above 3 errors and stars as above, but more than 2 errors outside 0.6 to 1 |
| **Contradicted** | k more than 3 errors below 0.6 and less than 2 errors above 0 |
| **Too rough** | everything else; or the verdict changes when only pictures from April 2018 on are used (F before ZTF is an assumption); or fewer than 3 nights before August 2018 or fewer than 3 after August 2020 |
i and z may fade less than red (spots about 0.8, dust about 0.6 to 0.7 of it). So 0.6 to 1 is the expected range; it is not used to name a cause. With so few nights "confirmed" is to be read as "supports ZTF", not as proof.
**Also told, no second test:** neighbours seen in the sharp pictures within 5 arcsec of ours; k for each filter alone; k without the newest reduction (ls11, all pictures from December 2023 on). r has no picture after February 2019, so the late evidence comes from g, i and z only.
**Together with ATLAS:** two separate answers, both reported, no mixing. The program is tried on planted stars (made-up fading of 0, half and full size) before our star is measured.

**Read by another AI agent of ours before any brightness, 31 December 2026:** "ready after these changes"; all six are in the text above.

## Before our star was looked at, 31 December 2026, 22:13
- Of 27 pictures left after VR: 2 fall to the eclipse mask, 8 have our star on no chip, 17 were loaded; one (z, February 2017) is marked faulty at every star.
- z has no usable picture after 2018, so it drops out. **Late evidence: g (2 nights) and i (3 nights), 2021 to January 2024.**
- *Added:* the old Gaia list ended too close to our star (13 test stars, the rule wants 20). A new list (Gaia DR3, VizieR copy) gives 25. Changed before our star's fading was calculated.
- **Trial with planted fading on the 25 stars:** none: 0 of 25 called confirmed. Half size: 1 of 25. **Full size: 5 of 25 confirmed, 20 too rough, 0 contradicted.** So "too rough" is the likely answer even if the fading is real.

# Result, 31 December 2026, 22:13 (run once)
**TOO ROUGH, by the rule.** k = 0.75 +/- 0.57 (1 = the same fading as ZTF, 0 = none). 13 night values, 5 nights before August 2018, 5 after August 2020, 25 test stars, none with a k as large.
Not enough: the limit is 3 errors, k has 1.3. It neither supports nor contradicts ZTF.
Told as planned: from April 2018 on 1.21 +/- 0.59; without the newest reduction 0.46 +/- 0.60; g alone 1.49 +/- 0.41 (4 nights); i alone 0.48 +/- 1.27. No picture left out for the two circles. No star within 5 arcsec of ours that is less than 4 mag fainter (Gaia; the pictures themselves were not searched for fainter ones).
**Hint, chosen after seeing the numbers, no test:** in green the pair was fainter by about 0.14 in January 2024 than in December 2016 and May 2018, with errors of measuring of 0.004; ZTF says about 0.09. But that is one filter and two nights on each side, and the pair moves by itself by some hundredths.
**What would make it decide:** the pictures of 30 December 2026 (public from 29 March 2027), r and i.

## The author's own download, 31 December 2026, 22:30
The author loaded 28 chips, masks, weights and small cut-outs of the same archive. Compared (pair-decam-compare.py): the pictures chosen are the same 17 as ours. But in all 28 files the chip is the neighbour of the right one: the number in the archive's search counts one less than the number its download wants. So our star is on none of these chips, and they cannot be used for this test. Nothing in our result changes.
Checked with it: the two pictures of January 2024 that we had left out (z 3 January 06:51, g 11 January 05:49). Our star lies 14 and 16 arcsec beside the nearest chip, in the gap. Leaving them out was right.
