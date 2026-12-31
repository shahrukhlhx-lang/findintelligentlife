# How much would our looks have missed? Plan

> **Working notes, not checked by an astronomer.** Written by an AI agent (Claude) on 31 December 2026. If a note and the page findintelligentlife.com differ, the page counts. The results are in `tests.txt`, `look-NN.csv` and on the page.

Written 31 December 2026, by an AI agent, before any run. Nothing of the search programs or of the results of made-up signals has been run for this test yet; I have read the programs, their saved lists and the shot files.

## 1. The 30 looks by kind
"By program" means: a program with rules written in it chose everything that was opened, and the program and its input lie on our computer. The last step, three things out of those opened, was always the eye of the agent. That the programs still run was not tried here except for the five looks below.

| Kind | Looks | Can it be tested? |
|---|---|---|
| A. By program | 1, 2, 4, 5, 6, 9, 11, 13, 15, 16, 19, 22, 23, 24, 26, 28, 30 (17) | yes, up to the opened list |
| B. Mixed: a program made a list, but the eye also searched whole pictures freely, and things were or could be found that way | 7, 8, 10, 12, 14, 17, 18, 21, 25, 27, 29 (11) | only the program part; not done here |
| C. By eye | 3, 20 (2) | no |

## 2. Which looks, and the rule
Must hold: kind A; limits and lengths of the lists were saved before the download; a ranking chose what was opened. That leaves 11, 13, 15, 16, 19, 22, 23, 24, 28, 30. (26 has no ranking: all 7 sources were opened.) Taken out: 11 (its table was incomplete, a rule could not work), 15 (the list that mattered was added after seeing the data).
Then: brightness over time first, one look for each way of looking; then colours, then motion, then a measurement in pictures. If two do the same: the one whose summary on the page has the sentence; if still equal, the one with fewer objects, because every place needs a new run.
- Brightness over time, shape: **19**. Rhythm: **22**. (23 compares two archives and is left out for the limit of five.)
- Colours: **30** (28 is the same method with many more stars. In 28 the opened list was full of faults of the catalogue; it may well miss more. The result of 30 must not be carried over to 28.)
- Motion: **13** (its summary has the sentence, 16 has not).
- Pictures: **24**.

## 3. Same for all
- **Places.** 300 per strength (look 24: 300 pairs of star and detector), drawn with numpy, seed 20261231 + number of the look. The same places and the same shape at every strength; only the strength changes. Drawn from ALL objects in the look's input table, also those its rules throw out, because the question is what is missed in the field. Left out of the draw: objects that the look had already opened from its lists.
- One made-up signal at a time. The errors in the tables stay as they are, no noise is added.
- **A hit** needs all three: the object passes the look's rules for good data; it passes the written limit; it stands in the list of extremes that the look opened. **Strict hit:** also among the first three of that list. The strict number stands for "would have been one of the three". That the eye would then have chosen it is assumed; so every number here is an upper limit for what the whole look finds.
- Also counted: hits among only those places that pass the rules for good data.
- 95% intervals: Wilson. Half and 90%: straight line between the two neighbouring strengths in the logarithm of the strength. If a share is never reached: "never reached".
- **First the untouched data.** The look's own program, unchanged, runs in an empty folder on copies of its input. Its list of extremes must be the same as the saved one. If not, the look is dropped.
- **Fast copy.** Where the whole program is too slow for thousands of runs, a copy recalculates only what the made-up signal can change. It must give the same list on untouched data, and the same answer (hit or not) as the look's own unchanged program for 12 places with made-up signals of middle strength. Every difference is reported; more than one in 12: the look is dropped.

## 4. The five
**Look 19, shape of Gaia light curves** (`s19/a1_shapes.py`; opened: first 8 of each of six lists, 21 stars). Limit in its plan: at least three measurements more than 5 errors away, or a smooth change above 5 errors. The second is read as: step between the two halves above 5.
- Signal 1, "something passes in front": three dips at random times, 30 days each, light lower by 1, 2, 5, 10, 20, 40, 60, 90%.
- Signal 2, "slow fading": light falls evenly over the whole time, in total by 0.5, 1, 2, 5, 10, 20, 40, 60%.

**Look 22, rhythm in Gaia light curves** (`s22/f_look.py`; opened: first 6 of its list "clock"). Limit in its plan: chance times number of stars below 1 in 1,000.
- Signal 1, an even wave (sine), rhythm drawn evenly in the logarithm between 0.2 and 200 days, up and down by 0.3, 1, 2, 5, 10, 20, 40%.
- Signal 2, short flashes: same rhythms, brighter during 5% of each turn, by 3, 10, 30, 100, 300, 1000%.
- Also reported: hits by the list alone, without the limit, because the look kept a rhythm that failed its limit. And how often the rhythm found is right within 1%.

**Look 30, colours in Pan-STARRS** (`s30/b_pick.py`; opened: the first 20 by distance). Limit: two colours beyond 4 spreads or one beyond 10.
- Signal: extra light in one colour only, drawn from g, r, i, z, y, as a lamp of one colour would give: 0.02, 0.05, 0.1, 0.2, 0.3, 0.5, 1, 2 magnitudes brighter.

**Look 13, motion of Gaia stars** (`s13/b_motion.py`; opened: first 20 by difference from neighbours, first 10 by speed, all pairs). Limit: more than 5 spreads from the neighbours, or faster than 400 km/s with a distance good to 20%.
- Signal: extra motion in a random direction, 3, 6, 12, 25, 50, 100, 200 thousandths of an arcsecond per year.

**Look 24, light of stars in SPHEREx pictures against older surveys** (`s24/e_measure.py`; opened: the 6 most extreme stars that pass). Limit: 5 or more good pictures, above 25% and above 6 errors.
- Signal: extra light at the place of the star in all pictures of one detector (drawn from D2, D3, D4, D6), a round spot of 1.2 pixels full width at half height (my assumption for the blur, not measured), put into the picture points themselves: 5, 10, 20, 30, 50, 100, 200% of the light expected from the older surveys. Places: stars in the circle of the look with W1 7 to 13.5 and all five older values, also those that are "not alone". Not in the pool: fainter stars; they are missed always.
- The look's own unchanged program is tested against the fast copy with changed copies of the pictures.

## 5. What we would write
- Half is found at a weak strength and 90% is reached: "We found most signals stronger than X", with the number.
- Half is reached, 90% never: we say so, and which rule or gap in the data takes the rest.
- Half is never reached: "Even very strong signals of this kind would mostly have been missed."
- Nearly nothing is found: "We would have missed nearly everything of this kind." No limit is changed afterwards to make this better.
- The look cannot be repeated or the copy differs: dropped, the sentence on the page stays.
In no case do we state how many such signals exist in the sky.

## 6. Limits of this test
Five looks out of 30, chosen by a rule, not by lot. Each says something only about its own kind of signal in its own field. Real strange things need not look like ours. The agent knew the lists of extremes when choosing the strengths.
