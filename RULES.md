# The rules for looking

A clean copy of our own rules, made on 31 December 2026. Left out: names of roles in our team, and plans that have nothing to do with these 30 looks. The notes call part 2 "looking rules, version 2" and part 3 "record rules".

## 1. The lottery and one look
30 looks were drawn once by the computer and saved before anybody looked (`trials/random/draw.py`, `shots.csv`). **No seed was saved, so the draw cannot be repeated or checked by others.** Each look has a random place, a random kind of data and a random way of looking. Nobody swaps one because it looks dull. If the drawn data do not exist there, the next kind on the list in `draw.py` is taken, and that is written down.

1. Look at a circle of up to half a degree. The agent does not read about the place, or ask what others searched, until it has written down what seems odd.
2. At most three odd things per look. "Nothing odd" is a result.
3. Then the boring reasons: camera fault, neighbour, satellite, known kind of object.
4. Only then the lists and papers: SIMBAD, VSX and others.
5. What survives needs a second, independent archive. Without one it is "seen once" and does not count.

**Stop line.** If after 30 looks nothing is left that is new and seen by two archives, the lottery stops. All looks are reported, also the empty ones. "Unexplained" is the strongest word, and it does not mean intelligent life.

## 2. Looking rules, version 2, for looks 6 to 30
Saved on 30 December 2026, after the first five looks and before any of these was looked at.
1. Thrown out before the first look: Gaia rhythms of 31.4, 15.6 and 8.14 days (within 2%); Gaia stars with a poor motion fit (RUWE above 1.4) or a neighbour within 0.5 arcseconds; the half-year step of NEOWISE. Nothing else is thrown out. New camera effects found later are noted, and the rule does not change before look 30.
2. An odd thing counts only if it is still there in the raw picture or the single measurements.
3. Circle of 0.2 degrees, everything in it, and 30 random objects looked at as well as the extremes.
4. Order: write down and save, then the second archive, then the lists.
5. Another agent takes each batch of five, and does not read the earlier looks.

## 3. Record rules, for looks 11 to 30
Written on 30 December 2026, before look 11. They change only what is kept, not how we look.
1. **Before the first download** the agent saves a plan: the question, the data with release, the selection, the limits it will use, how many objects it will look at, and what will count as odd. What is changed later is added below with time and reason, never written over.
2. **Chance is recorded.** Random picks inside a look use a seed that is written down. (The draw of the 30 looks itself has none.)
3. **Programs are files.** Each picture and each number in the note names the program that made it. A program used by an earlier look is not changed; a new one gets a new name.
4. **Raw data stay as downloaded,** with the exact question to the archive, the release, the time and the answer code. Failed questions too.
5. **Every picture the agent opened is kept,** also the dull ones, and so is the count of everything that was tried: a rare thing among 10 is not the same as among 10,000.
6. **Numbers carry their uncertainty** and the number of measurements. What was not measured is called "not recorded".
7. **After each batch** programs, software versions and a fingerprint (SHA-256) of every file are saved.
8. **Repeat test.** For each batch one look, drawn by chance, is calculated again from only what was kept, in an empty folder. The result, also a bad one, stands in `trials/random/repeat.md`.
9. **A second pair of eyes.** For the look in rule 8 another agent sees the same pictures without the first answer and writes its own odd things. We report how many agree.
10. **Second look by another company's AI.** What is "not settled", or left over after the second archive, goes to Codex. The first round is blind: only the pictures, the numbers and how they were made. The second round has our explanation, with the order to break it. Two AIs that agree are not a proof.

Not every rule was kept every time. Where we noticed a slip, the note or the page of the look says so. Looks 1 to 10 were made before these rules.

## 4. How a look is reported
**Say what was fixed before the look, what was chosen while looking, and what was checked after.** A choice made while looking is allowed. It is only wrong to hide it. In looks 1 to 5 there was no fixed limit for "odd".

Each look needs: a short summary, also when it is "nothing"; the question; the data with release and dates; the sample as a chain of numbers, with what was left out and why; the method with its limits; what counted as odd, and when that was decided; how many things were tried; for each odd thing the picture or curve, the comparison from a second archive, and the number that decides; other explanations still open, and what would change our mind; what was not loaded or did not answer; and what is needed to repeat it.

**Four words for how sure we are of a cause.** They are ours, not a standard. They rate the cause, not the observation: a fading can be certain and its cause weak.
- **Proven:** an independent list or measurement names the object, and it explains what we saw.
- **Likely:** the evidence points one way, but a test is missing.
- **Weak:** a usual cause for such an object, not shown for this one.
- **Not settled:** two or more causes are still open.

**Figures.** "Original" (what the agent looked at) and "redrawn" (made later) are always marked. A redrawn figure is no proof of what was seen. The caption says what the figure does not show.

**No upper limit for the sky.** Most looks were never tested with hidden signals, so we may not say how rare something is.
