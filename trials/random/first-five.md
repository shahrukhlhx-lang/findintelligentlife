# The first five shots in the dark

30 December 2026, by research. Each first look was saved before anything was looked up. Shots 6 to 30 are not started.

| Shot | Data and way of looking | What seemed odd | What it is, most probably | Left |
|---|---|---|---|---|
| 1 | Gaia light curves, moves differently | a star that jumps between two levels; three entries on one spot with three motions; a very fast star | two close double stars that confuse the camera; an old star passing through | nothing |
| 2 | NEOWISE over time, too regular | a clock of 2 h 52 min; the whole field zigzags; a weak 22.7-day rhythm | a known touching pair; the telescope warming and cooling; a spotted star (the rhythm was not confirmed) | nothing |
| 3 | old photographs, strangest shape | a thin line on one plate of 1976; a star bright only in infrared; a ragged cloud | dirt or scratch, possibly an asteroid; a known Mira star; a known galaxy | one line, **seen once**, does not count |
| 4 | no Hubble or Euclid there, so Gaia against ZTF, archives that contradict each other | a calm star that ZTF calls restless; an eclipsing pair whose light sinks; a quasar at two brightnesses | a few bad pictures; a known pair with growing star spots; an ordinary quasar | nothing unexplained |
| 5 | Gaia light curves, too regular | 31.4 days in about 33 stars; a blue star like a clock; three almost equal pairs | the way Gaia turns; a known patchy star; ordinary touching pairs | nothing |

**Count:** 15 odd things. 6 came from the camera, the telescope or the plate (one of these, the line, is not settled). 6 are in public lists already. 3 are ordinary kinds of object. **Unexplained and seen by two archives: 0.**

**Small by-products, two archives each, all ordinary:** the slow fading of the pair in shot 4 (about 0.1 mag in seven years; no word about it found) and the slow wave of the spotted star in shot 2. Neither has anything to do with intelligent life.

## What worked
- Writing first and looking up later. The computer found real clocks without knowing them, and the periods agreed with the lists.
- A second archive decides faster than any list. Three times it showed that the "strange" thing was the camera.

## What worked badly
- **The search finds the camera first.** Close doubles in Gaia looked strange in shots 1, 4 and 5.
- **From shot 2 on I was no longer innocent.** I had learned the double-star effect and stopped counting it. That is sensible, but it is a choice.
- **Services were down.** Gaia's light-curve server failed all afternoon (bulk files used instead), SIMBAD gave no answer at all, VizieR broke off after about 70 to 170 catalogues. "None found" is weaker than usual today.
- **Not the whole circle.** To stay under the limit I loaded 82% (shot 1), 53% (shot 4) and 46% (shot 5) of the Gaia curves, and only the bright stars in shot 2. About 180 MB of data in all (estimate); the Python tools come on top.
- **Only the extremes were seen.** The computer sorted, I looked at the 40 to 60 strongest. A quiet oddity in the middle stays hidden. Shot 3, where I looked at whole pictures, was the only real "look around".

## What to change before the other 25
1. Throw out the known camera effects before the first look: Gaia rhythms of 31.4, 15.6 and 8.14 days, stars with a poor motion fit or a neighbour within half an arcsec, the NEOWISE half-year step. Write the list down now, so nobody bends it later.
2. An odd thing counts as one of the three only if it is still there in the raw picture or the single measurements.
3. Smaller circle, 0.2 degree, but everything in it, and 30 random objects looked at as well as the extremes.
4. Second archive before the lists.
5. Check SIMBAD again for these five when it is back, before anybody calls the by-products new.
6. Keep the stop line as it is.

## Is it worth going on?
**Yes, up to the 30, because it is cheap; not because the first five promise anything.** Five empty shots prove little: even if almost half of all shots held something, five empty ones could still happen (1 in 20). After 30 empty shots we could say: fewer than about 1 in 10. That is the honest use of the stop line.
