# Our own measuring in ZTF's pictures · plan written 31 December 2026, 22:38, before any picture was loaded
**Same camera as before, so this is no second witness.** It answers two other questions:
1. Did ZTF's own program make the fading? (We measure the pictures ourselves.)
2. What did the pair do after April 2025, where our list of numbers ends? The archive holds about 63 green and 53 red pictures from the seasons 2025 and 2026.

**Seen before:** the catalogue light to April 2025 and the result from it. Of the pictures only dates, filters, seeing and limits (data/candidates/pair/ztf-pictures.csv: 740 pictures, field 314, chip 12, quadrant 2).
**Pictures.** g and r; seeing under 4 arcsec, limit fainter than 19.5, no fault flag of the archive (infobits below 33554432); one per night and filter, the one with the best limit. Cut-outs of 6 arcmin, about 290 MB in all (374 pictures with masks). The masks of the archive are used.
**Measuring.** Circle of 1.5 times the star width of the picture, laid at the fixed Gaia place, sky from a ring. This one counts. A second circle of 2.5 times: if it changes an answer, the answer is "open". Neighbours of ours inside the largest circle are told. Eclipses cut out with the old masks. Points further than 5 robust scatters from their season middle leave, and are counted.
**Setting each picture right.** Never with our star. All other Gaia stars in the cut-out with G 15 to 18, no neighbour within 6 arcsec less than 3 mag fainter: one constant for each star, one offset and one colour term for each picture, robust. At least 12 stars. The colour of ours lies inside theirs.
**Season value:** middle of the nights, at least 5. Season 2018 = 1 August 2018 to 31 July 2019, and so on; 2026 began on 1 August 2026 and is unfinished: told separately, same minimum. Error of a season: scatter of the nights / root of their number, together with 0.01, because the pair moves by itself (the wave). Error of a line: the largest of the scatter around it, leaving out one season, and the spread of the control stars.

| Question | Rule |
|---|---|
| 1. Fading from season 2018 to 2024, line through seasons; and own minus catalogue **for the same nights**, with the slope of that difference and its own error | **Not made by the catalogue program:** own fading above 5 errors in both colours, and the difference under 3 of its errors and under 0.03 mag over the whole time. **Partly made by it:** the difference above 3 errors and above 0.03. Else open |
| 2. Season 2025 minus season 2024, green and red averaged by weight | **Goes on:** fainter by more than 3 errors. **Turns:** brighter by more than 3 errors. **Else: neither going on nor stopping is shown.** Always with the 95% range, beside what the old pace predicts (about 0.015 in red a year, so "goes on" can hardly be reached with one season) |
Control for both: each star of G 16.3 to 17.3 in the cut-out goes through the same steps; at most 5% may change as much. With fewer than 15 such stars this share is only told, not used.
Two questions, two answers, both reported. Tried on planted fading before our star is looked at.
**TESS, thought about and not done:** within 63 arcsec (three of its pixels) other stars give 2.2 times our light, within 105 arcsec 20 times. A change of 10% in ours is then 1 to 3% of the light measured. Later, only with a method that models the neighbours.

**Limit of the claim:** we use the archive's flattened pictures. A pass clears the measuring and calibration of the catalogue, not the camera or its flat field.
**Read by another AI agent of ours before any picture was loaded:** "ready after these changes"; all six are in the text above.
**Other archives asked, 31 December, 22:40:** APASS DR9 has nothing within 5 arcsec of our star. TGLC (TESS with neighbours modelled): the public copy ends with sector 55 (2022) and at TESS magnitude 16; ours is about 16.2 (estimate). Its lists of names (430 MB each) were not searched.

## Change before any brightness was seen, 31 December 2026, 22:43
An outside text pointed to the ready lists of measured stars that ZTF keeps for every picture ("psfcat", same program as our first light curve). Tried on three pictures: ours and all 100 comparison stars of the first test are in them. **Question 2 is therefore answered with these lists,** for all 374 nights of pair-ztf-own-pictures.csv, with the same 100 stars. Our own measuring still answers question 1, and is a second look at question 2.
Steps: magnitude = list value + zero point of the picture; flags 0; eclipses out; each comparison star first set to its own middle over all nights, their median per night taken off; season value = middle of the nights, at least 5; error = scatter / root of nights, together with 0.01, and not smaller than the spread of the same number among the comparison stars. The rule of question 2 stays word for word. Also told: the line from season 2018 to 2025, and season 2026 only if it has 5 nights.
First night after the old list: 31 October 2025. Last: 25 October 2026.

# Result of question 2, 31 December 2026, 22:53 (run once)
**Neither going on nor stopping is shown.** Season 2025 minus 2024: +0.006 +/- 0.014 mag (95% range -0.021 to +0.034; + = fainter); the old pace predicts +0.015. Red +0.012 +/- 0.017, green 0.000 +/- 0.018. The 100 comparison stars: middle within 0.001, spread 0.004 and 0.006.
| Season from August | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 |
|---|---|---|---|---|---|---|---|---|
| red | 16.700 | 16.727 | 16.725 | 16.734 | 16.752 | 16.769 | 16.782 | 16.794 |
| green | 17.312 | 17.384 | 17.363 | 17.370 | 17.395 | 17.414 | 17.435 | 17.435 |
- **A return of more than about 0.02 mag by season 2025 is not seen.** The pair is still at its faintest level: red is 0.090 +/- 0.007 fainter over 2018 to 2025, green 0.108 +/- 0.029.
- Season 2026 has 3 red nights and no green one: not enough, not told.
- Same camera and same program as before. No second witness.
- The archive answered "too busy" when seven connections ran at once; with two it did not.
Question 1 (our own measuring) is still loading.

## Trial before our star, 31 December 2026, 23:13
23 stars set each picture right, 9 control stars in each colour (fewer than 15, so their share is only told). Control stars change by 0.006 (green) and 0.005 (red) over 2018 to 2024. Planted 0.10 mag: found above 5 errors in 7 of 9 (green) and 9 of 9 (red). Planted 0.05: 7 and 8 of 9.

# Result of question 1, 31 December 2026, 23:14 (run once)
**OPEN, by the rule.** But the fading is there in our own measuring too:
| Main circle, season 2018 to 2024 | our own | errors | own minus catalogue, same nights |
|---|---|---|---|
| green | 0.118 +/- 0.018 | 6.7 | +0.012 +/- 0.006 |
| red | 0.092 +/- 0.011 | 8.6 | +0.011 +/- 0.004 |
None of the 9 control stars changed as much (largest 0.015 and 0.009).
**Why "open":** the rule wanted the difference to the catalogue to be under 3 errors. In red it is just at or above that, although it is small (0.011 mag, limit 0.03). In the larger circle green reaches only 4.3 errors, not 5. So we do not say "passed".
**What can be said:** the catalogue program did not make most of the fading; ours is even 0.01 larger. Where this 0.01 comes from is not known (our colour correction, or the few setting stars).
**Limit:** same camera, same flattened pictures. No second witness.
**Question 2 again, own measuring:** season 2025 minus 2024 +0.005 +/- 0.014: neither going on nor stopping is shown; same as with the lists.
746 of 748 files loaded; 372 nights measured.

**Added 23:37:** in the larger circle one of the 9 control stars changed as much as our pair, in both colours. In the main circle none did. The 9 also belong to the 23 setting stars.

**Added 31 December 2026, after a recount by another AI agent of ours:** that control star became brighter, not fainter (green 0.137 +/- 0.122, red 0.218 +/- 0.295), and has a neighbour of G 15.7 at 7.3 arcsec.
