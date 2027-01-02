# What the follow-ups found

> **Nothing here is claimed as new, and nothing here is a sign of life.** Working results of AI agents, not peer reviewed, not checked by an astronomer. Checks by another AI are automated checks, no expert review. If this file and the page [findintelligentlife.com](https://findintelligentlife.com) differ, the page counts.

"First idea" is what the look said before the follow-up. "Stronger, weaker or gone?" is about that idea only. The words likely, weak and not settled are explained in `RULES.md`, part 4.

## Look 4: a pair of stars that slowly fades
| | |
|---|---|
| **Object** | Gaia DR4 5683319842414951936, 139.95098 -15.71917. A known eclipsing pair |
| **First idea** | its steady light sinks, perhaps because dark spots grow (weak) |
| **What we asked** | Is the fading real? What makes it? Has anybody described it? |
| **Main numbers** | From the 2017/18 to the 2024/25 season: red 0.106 +/- 0.006 mag, green 0.125 +/- 0.019 mag fainter, outside the eclipses. Of 100 like stars in the same part of the camera none changed as much (largest: 0.013 and 0.036). Period 6.92996 +/- 0.00003 days (TESS). Colour of the fading, green to red: 1.18 +/- 0.23, which decides nothing |
| **Stronger, weaker or gone?** | **The fading: stronger, clear in ZTF; two other surveys show a similar one, in tests less sensitive than we had required. "Growing spots" as its cause: weaker, now not settled.** A small wave in step with the orbit is likely from spots, but the infrared did not fade measurably, and spots predict that it should |
| **Three tests of 31 December, evening** | Rules written before each. Own measuring in 372 ZTF pictures, 2018 to 2024: red 0.092 +/- 0.011, green 0.118 +/- 0.018, none of 9 control stars as much; by the rule **open** (`pair-ztf-own-plan.md`). Second telescope DECam: **too rough**, 0.75 +/- 0.57 of the fading in ZTF (`pair-decam-plan.md`). Season 2025/26 minus 2024/25: +0.006 +/- 0.014, neither going on nor stopping is shown. ATLAS is running |
| **Two tests of 1 January 2027** | Conditions of the pictures fitted with the fading: it stays, red 0.104 +/- 0.010, green 0.130 +/- 0.017 (`pair-conditions-plan.md`). ASAS-SN: **too rough**, 0.089 +/- 0.064 in green (`pair-asassn-plan.md`). The plan for ATLAS was changed before any ATLAS number of the pair was loaded; the reasons stand in `pair-atlas-plan.md` |
| **Tests of 2 January 2027** | Same place on the chip, early against late: the fading stays (`pair-place-plan.md`). Images of two other surveys from NASA's archive, per six years: **ATLAS 0.082 +/- 0.010, Catalina 0.077 +/- 0.023, ZTF red 0.087 over the same seasons. Both tests missed the sensitivity that we had required beforehand (78.5% and 66% of made-up fadings found, 80% needed), so we do not call this a confirmation** (`pair-catch-plan.md`). In the same field 0 of 1,213 like objects changed as much (`pair-all-plan.md`) |
| **By our own rule** | clear in ZTF in both colours, no like star as much; two other surveys show a similar fading, but the third condition does not count as passed |
| **Check the main numbers yourself** | `python3 trials/candidates/check-abstract.py`, needs only numpy |
| **Ordinary causes still open** | spots, dust, a fading third star in the same light |
| **Is it known?** | The pair: yes (SIMBAD, VSX, Gaia). The slow fading: none found in SIMBAD, VSX, 44 catalogues at VizieR and arXiv (by three names). Also none found on SkyDex, GitHub and Zenodo. In the library ADS/SciX, asked by hand: no paper under its names. AAVSO: no observations. ZTF's automatic system has sent 119 alerts for this place since May 2020 (ZTF18adfbeqs); they do not describe a slow fading. Not searched: about 80 of 113 Gaia tables. So we do not say that nobody has described it |
| **What is missing** | a spectrum, a test with another telescope that reaches the required sensitivity, an astronomer |
| **Report, version 2** | Amir, S. (2027), *Slow fading of the eclipsing binary Gaia DR4 5683319842414951936 in ZTF data, 2017 to 2024*, technical report, not peer reviewed: [doi.org/10.5281/zenodo.25896716](https://doi.org/10.5281/zenodo.25896716) and [as PDF on the page](https://findintelligentlife.com/papers/fading-pair-v2.pdf) |
| **Report, version 1** | Amir, S. (2027), *Evidence for a slow fading of the known eclipsing binary Gaia DR4 5683319842414951936*, technical report, version 1, not peer reviewed: [doi.org/10.5281/zenodo.25860544](https://doi.org/10.5281/zenodo.25860544) and [as PDF on the page](https://findintelligentlife.com/papers/fading-pair-v1.pdf) |
| **To repeat it** | `trials/candidates/`: `pair-choose.py`, `pair-load.py`, then `pair-trend.py` (main test), `pair-wave.py`, `pair-ps1neo.py`, `pair-tess.py`. Note: `fading-pair.md`. Blind check by another AI: `outside/second-look/look-04-pair/` |

## Look 28: a blue star
| | |
|---|---|
| **Object** | Gaia DR4 5948368081061985536, 265.41683 -48.04885 |
| **First idea** | the note of the look: likely a white dwarf. The first version of the page: not settled, and as a hot subdwarf it "would be unusually fast" |
| **What we asked** | What kind of star is it, how fast does it move, is it on a list? |
| **Main numbers** | Motion 13.1 +/- 0.2 thousandths of an arcsecond a year (Gaia DR4). A photograph of 1975, without Gaia's motion of the star: -5.4 +/- 1.8 east, -10.5 +/- 1.9 north, the same within its errors. Parallax -0.27 +/- 0.29; an ordinary white dwarf of its colour would have about 1.7 to 2.0, which is 5.5 to 7.8 errors away. As a hot subdwarf: about 5 to 14 kiloparsecs away, 340 to 870 km/s seen from the Sun |
| **Stronger, weaker or gone?** | **An ordinary white dwarf: gone (likely, not proven). An extreme speed: weaker.** About half of the speed or less is the Sun's own, and a normal path in the halo of the Milky Way fits. A faster one is not excluded. **The motion itself: stronger** |
| **Ordinary causes still open** | hot subdwarf (fits best), hot old giant star, very light or stripped white dwarf, a pair in which one star draws gas. **The kind is not settled** |
| **Is it known?** | As a plain star, yes. No list that answered names a kind, but by their limits the three main lists of white dwarfs and hot subdwarfs could not have had it. Gaia's automatic sorting says "white dwarf", with a warning. Not asked or no answer: six of eight lists of fast stars, some ultraviolet and X-ray sources |
| **What is missing** | one spectrum, and the speed along the line of sight |
| **To repeat it** | `trials/candidates/`: `blue-known.py`, `blue-field-irsa.py`, `blue-plates.py`, then `blue-motion.py` (motion), `blue-light.py` and `blue-light-test.py` (colours), `blue-speed.py`, `blue-could-enter.py`. Note: `blue-star.md` |

## Look 10: red stars with too much green light
| | |
|---|---|
| **Objects** | first 297.03141 -56.25604, second 296.81788 -56.46601 (no names in the lists we asked); third 296.84994 -56.43883; fourth 296.63567 -56.41587, Gaia DR3 6448554371701022336 |
| **First idea** | both have more green light than a red star should, by 3.5 and 5.5 errors |
| **What we asked** | Is the green light real in every single exposure? If so, what makes it? |
| **Main numbers** | Our 3.5 and 5.5 were counted wrongly, in magnitudes. In light: first about 2 to 3 errors, second about 4 to 5. Without its best exposure the second falls to 2.0, where our limit was 3. Third star: 1.93 times the green light of a normal red star, 13.0 errors, four nights. Fourth: 2.41 times, 18.8 errors, four nights. SkyMapper, a second telescope, agrees for both. Parallax 1.78 +/- 0.20 and 1.20 +/- 0.43 |
| **Stronger, weaker or gone?** | **First star: weaker, noise is enough. Second star: not settled,** one good exposure carries nearly everything. **Third star, 296.84994 -56.43883: found by the second AI. Likely a red dwarf with a white dwarf; a spectrum is missing. Fourth star, 296.63567 -56.41587: found afterwards, the most extreme of 806. Likely a pair too; a spectrum is missing.** |
| **Ordinary causes still open** | for the first two: noise, a faint neighbour in the same light; for the other two an active red star or a star that draws gas is unlikely, not excluded |
| **Is it known?** | SIMBAD: none found within 10 arcseconds. For stars 3 and 4 we then searched the lists of such pairs themselves: none found. That says little, because by their limits of distance and brightness the main lists could not have had these two stars. Gaia DR4 calls both variable, star 3 with a rhythm of 0.4392 days, so that rhythm is not our find. Not searched or no answer: the library ADS, spectra at ESO, ultraviolet pictures (GALEX, Swift) |
| **What is missing** | for the second star a deep green picture, for the third and fourth a spectrum |
| **To repeat it** | `trials/candidates/`: `red-pull.py`, `red-chips.py`, `red-measure.py`, then `red-real.py` (main test); for the third and fourth `red-sky.py`, `red-fit.py`, `red-bprp.py`, `red-r4.py`, `red-r4fit.py`. The try with small Gaia spectra (`red-xpfit.py`) failed its own test. Note: `red-stars.md` |

## Look 2: a star that changes over years
| | |
|---|---|
| **Object** | Gaia DR4 140728898420995584, 43.6029 +36.8483 |
| **First idea** | a ten-year wave; several stars |
| **What we asked** | Is it real? What makes it? Is there a companion? |
| **Main numbers** | From the 2018 to the 2020 season fainter by 0.110 and 0.120 mag in green, 0.096 and 0.094 in red (two ZTF fields, each +/- 0.006); 0 of 59 like stars as much; infrared (W1) to red 0.38 +/- 0.07 |
| **Stronger, weaker or gone?** | **The change, and spots as its cause: stronger (likely). Ten-year wave: gone. Several stars: weaker, not settled** |
| **Ordinary causes still open** | bright patches; for its brightness: several stars, or one very young star |
| **Is it known?** | The star: yes (ATLAS, 2018). A slow change too: the ATLAS table already gives it a long term of 0.09 mag, so that is not our find. Its course since 2018: not described where we looked; SIMBAD did not answer that day, ADS was not searched |
| **What is missing** | a spectrum (lithium, double lines) |
| **To repeat it** | `trials/candidates/`: `slow-load.py` (asks for 52 MB), then `slow-trend.py` (main test). `slow-ratio.py` also needs `slow-neo.py` before it, and `slow-gaia-ztf.py` needs the Gaia curve from `trials/random/follow-up-gaia-pull.py`. These two also read files of looks 2 and 6 whose questions were not logged. Not yet repeated from this folder alone. Note: `slow-stars.md`. Blind check by another AI: `outside/second-look/look-02-06-stars/` |

## Look 6: a star that slowly brightens
| | |
|---|---|
| **Object** | Gaia DR4 2423782678018691712, 6.33235 -12.55082 |
| **First idea** | magnetic spots (weak) |
| **What we asked** | Is it real? What makes it? |
| **Main numbers** | From 2018 to 2025 brighter by 0.182 +/- 0.014 mag in green and 0.175 +/- 0.039 in red (4.4 errors; our limit was 5); 0 of 54 like stars as much; infrared (W1) to red 0.23 +/- 0.06 |
| **Stronger, weaker or gone?** | **The brightening: stronger, but red missed our limit. Spots: unchanged, weak** |
| **Ordinary causes still open** | spots; spots mixed with bright patches; a second star |
| **Is it known?** | The turning: yes (ASAS-SN, ATLAS). The brightening: none found where we looked, and the ATLAS table gives no long term for this star. SIMBAD did not answer that day, ADS was not searched |
| **What is missing** | a valid line width, spectra, two more years of light |
| **To repeat it** | as for look 2. Note: `slow-stars.md`. Blind check: as for look 2 |

## For all of them
- The questions to the archives are in `addresses.csv`, with time and SHA-256; `fetch_again.py` asks them again. Some programs also need files of looks 2, 4, 6 and 10, whose questions were not logged, so their list is not complete.
- **Nobody outside has repeated any of this yet.**
- What we got wrong on the way stands in the notes and in `CHANGELOG.md`.
