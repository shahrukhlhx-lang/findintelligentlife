> Answer of Codex, an AI made by OpenAI, to `question.md`. It did not know which stars were ours. Field one, star 30 is the star of look 6; field two, star 32 is the star of look 2. Not checked by an astronomer.

**Four stars stand out.** Field one’s star 20 repeats almost exactly every 4.06 hours. Star 30 brightened in every usable season, by about 0.18 magnitude in green and 0.16 in red from 2018 to 2025. No further stars passed the corrected limits.

| Field / star | Cycle (days) | Green / red swing | Green ÷ red (95% range) | Scatter p | Cycle p |
|---|---:|---:|---:|---:|---:|
| One / 20 | 0.168974 | 386 / 355 | 1.09 (1.04–1.14) | <0.000001 | <0.000001 |
| One / 30 | 0.2618 | 49 / 37 | 1.34 (1.01–1.69) | 0.042 | <0.00005 |
| Two / 3 | 1.942 | 44 / 39 | 1.13 (1.04–1.54) | 0.0057 | 0.0473 |
| Two / 32 | 2.710 | 40 / 33 | 1.23 (1.12–1.32) | 0.0024 | 0.0013 |

Swings are the fitted wave’s full height in thousandths of a magnitude on matching nights. I resampled whole seasons for the approximate ranges, holding the cycle fixed. Both p columns include corrections for multiple searches. Smaller values mean stronger evidence against chance.

**What might explain it?**

Star 20’s regular timing and nearly equal swings fit two similar stars eclipsing each other twice per 8.11-hour orbit. Pulsation is also possible. Green and red observations were typically an hour apart, enough to mimic colour changes.

The others’ waves change strength or timing. Larger green swings fit cooler patches rotating across a star’s face. Dust can also affect green more strongly. Two colours alone cannot settle the cause.

In field two, star 3 brightened into 2022 then faded. Star 32 faded sharply from 2018 to 2020, then recovered by 2024. From 2024 to 2025 the spread across the field grew tenfold in green, suggesting a calibration problem.

**How sure?**

I wrote the [limits](limits.txt) before opening the files. I used good nightly medians, subtracted the other stars’ nightly median in each colour and required ten nights per colour for seasonal comparisons.

All four passed tests for excess nightly scatter, unusual seasons and 30-day changes. Scatter stayed at least twice the field median when I dropped any one night or season. Only 20 and 30 passed the straight-line trend test. Only 30’s trend held in both colours after dropping any season. Only 20 passed the seasonal colour test.

I split a 5% false-alarm limit across those five tests and a later sine-wave check, using Bonferroni corrections across 82 stars, 614 seasonal comparisons per seasonal test, 27,733 windows and 163,677 frequencies at 16 phases.

The first five used Student’s t tests against groups of peers, assuming independent, roughly bell-shaped scores. Ranking alone can reach only 1 in 41. The cycle test assumes neighbouring nights within seasons can swap independently in pairs, both colours together. **Star 3’s cycle is borderline.** Observation gaps allow alternative periods, particularly for 30.