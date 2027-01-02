# How often do measurable objects of look 4 show changes as large as the pair's?

Written 1 January 2027, before any light curve of these objects was loaded for this purpose. **This is a follow-up analysis with its rule public before it runs. It is not a preregistration of the finding:** the pair and its fading were known since 30 December 2026. The plan was read by our checking agent (on another company's model) before it became public; its required changes are in. That is not peer review.

## What we knew when we wrote this
- The pair's fading (version 1 of the report), and the changes of its 100 comparison stars: none as large. Those of them that are in the list are counted here too.
- The short ZTF list of all objects (middle brightness, scatter). Two other ZTF light curves of the field were looked at on 30 December; one, a probable quasar, brightened by about 0.5 mag.
- How the pair was really found: we inspected 42 Gaia light curves selected by Gaia and ZTF scatter, and saw the sinking level there. The 7,005 are the Gaia objects whose average brightness in ZTF r could be compared. **So this count cannot give the odds of the discovery.** It answers a narrower question: how many measurable objects in the same field change as much?

## Data
ZTF DR24 ready light curve files (IRSA), g and r: field 314, chip 12, quadrants 2 and 3; field 313, chip 9, quadrants 1 and 4. Eight files, about 110 MB. Points with catflags = 0.

**Objects:** the 7,005, listed with Gaia number, ZTF numbers, middle magnitudes and number of Gaia neighbours within 5 arcsec in `pair-all-objects.csv`, public before the run. Per band the nearest ZTF object of look 4 (more than 40 good points, under 1.2 arcsec), whichever field it is from. Objects with a missing match, a match shared with another Gaia object, or a light curve not in the files are left out and counted. Each Gaia object counts once.

**Looked at before this became public:** only dates and flags of the points, no brightness. 3,814 of the 7,005 have enough points, 1,415 of 1,484 in the main group; the pair is one of them. The program `pair-all.py` was tried with made-up brightness only.

## The measure, the same for every object, the pair included
1. Seasons August to July, 2018 to 2024, as in `pair-trend.py` (its functions season, mids and line). Every one of the seven seasons needs five clean points, in g **and** r.
2. References, per band: the nearest 100 other listed objects in the same file with all seven seasons, within 0.4 mag in that band and 0.25 mag in Gaia BP-RP; ties by Gaia number; at least 20. Each reference's seven-season mean is taken off first, then the middle of the references per season, and this from the object.
3. Straight line; slope and error times six years. Positive means fading.
4. No eclipses are masked for the others, because we do not know them. For the pair both are done: unmasked like the others, and with the mask of version 1. Each count is made with both thresholds.

## Two counts, both told
- **Size:** same sign in both bands, and at least as large as the pair in both.
- **Size against what is usual at this brightness:** the change minus the middle, divided by 1.4826 times the median deviation, of at least 20 other measurable objects of the group (never the pair) within 0.25 mag in that band. Same raw sign in both bands and a score at least as large as the pair's in both. Undefined scores are left out of this count.

**Main group:** ZTF r from 15.5 to 18.0 and no other Gaia source within 5 arcsec. **Second group:** everything measurable. Fading and brightening are given apart and together. The pair is never counted.

## What we will say, fixed now
From the main group, fading and brightening together. We take the **largest** upper end of the 95% interval (Wilson) over both counts and both thresholds:

| Upper end | Sentence |
|---|---|
| under 0.1% | "rare among the measurable objects of this field" |
| 0.1% to 1% | "uncommon among the measurable objects of this field" |
| over 1% | "not shown to be unusual in this field" |

With about 1,200 countable others even zero finds give an upper end of 0.3%. So "rare" cannot be reached here; the best possible sentence is "uncommon".

**Numbers only, no sentence,** if the pair fails the measure, a threshold of the pair is undefined or not positive, fewer than 1,000 others can be counted in either count, or the trial finds under 80%. Objects share references, so the interval is approximate.

## The trial, before the count is read
300 objects of the main group without the pair, drawn without replacement from the list sorted by Gaia number (NumPy default_rng, seed 20270101). Each gets a fading of 0.10 × (season − 2018) / 6 mag, one at a time, references unchanged. Told: the share with at least +0.08 mag in both bands, before and after.

## Also told, without weight for the sentence
- Everything left out, with reasons and numbers, by half magnitude.
- All objects as large as the pair, with Gaia's class, and the count without known quasars and variables.
- The count with references only from the same quarter of the quadrant, and a map of the changes over the chip.
- Changes after the run are marked as added afterwards.

## What it cannot show
Whether the pair's fading is in the star or in the camera, or what causes it. One field, one telescope. Rare does not mean new, and nothing here points to anything artificial. The result goes into version 2 whatever it is.

## Result · 1 January 2027, run once at 12:16 UTC, after the plan was public (commit 7bad2b8)
Numbers: `pair-all-result.txt`, `pair-all-changes.csv`. **Main group: 0 of 1,213 others change as much as the pair, by both counts and both thresholds** (95%: under 0.32%). Trial: 94% of the planted fadings found. Sentence by the rule: **"uncommon among the measurable objects of this field"**. Everything measurable: 9 or 10 of 3,150 by size (6 of them active galaxies by Gaia's class, all fainter than r 18), 1 of 3,139 by score (the probable quasar). Not countable in the main group: 69 without enough points or match, 201 with too few references of like colour.
State: not yet recounted by a second program; not public.

**Recounted with a second program (Codex, 1 January 2027): the same numbers, 0 of 1,213.** It found what the count cannot see: among the 201 main-group objects with too few references there is one that fades more than the pair, Gaia 5682962776013791104, +0.22 mag in g and +0.15 in r with only 13 and 8 references. By the rule it stays out of the count, but every text that gives "0 of 1,213" must name it. The 201 are mostly red, and 49 of the field's 108 stars of Gaia's class SOLARLIKE are among them: the count leaves out many spotted stars.

**Added afterwards, 1 January 2027:** the hole near the pair is made by a very bright star (Gaia G 5.4, 7.8 arcmin from the pair). Version 1 of the report does not mention it. Of 80 main-group objects closer to it than 9 arcmin, none faded by more than 0.017 mag in either band, and their middle is -0.002. So no general effect of its light; a reflection that hits only the pair's place is not excluded.
