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
| **Stronger, weaker or gone?** | **The fading: stronger, it is real. "Growing spots" as its cause: weaker, now not settled.** A small wave in step with the orbit is likely from spots, but the infrared did not fade measurably, and spots predict that it should |
| **Ordinary causes still open** | spots, dust, a fading third star in the same light |
| **Is it known?** | The pair: yes (SIMBAD, VSX, Gaia). The slow fading: none found in SIMBAD, VSX, 44 catalogues at VizieR and arXiv (by three names). Did not answer or not searched: the library ADS, about 80 of 113 Gaia tables. So we do not say that nobody has described it |
| **What is missing** | a spectrum, a second camera after 2019 (from then on the fading rests on ZTF alone), new measurements, an astronomer |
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
| **Is it known?** | SIMBAD: none found within 10 arcseconds. Five lists were not in the copy we asked, one of them the main list of such pairs. We do not know whether an ultraviolet telescope looked here |
| **What is missing** | for the second star a deep green picture, for the third and fourth a spectrum |
| **To repeat it** | `trials/candidates/`: `red-pull.py`, `red-chips.py`, `red-measure.py`, then `red-real.py` (main test); for the third and fourth `red-sky.py`, `red-fit.py`, `red-bprp.py`, `red-r4.py`, `red-r4fit.py`. The try with small Gaia spectra (`red-xpfit.py`) failed its own test. Note: `red-stars.md` |

## Look 2: a star with a slow wave
Gaia: 43.6029 +36.8483, third odd thing of look 2. **Still being checked.** The page says today: probably more than one star; the cause of the slow wave is not settled.

## Look 6: a star that slowly brightens
6.33235 -12.55082, first odd thing of look 6. **Still being checked.** The page says today: seen by two archives; perhaps magnetic spots, which is only our guess.

## For all of them
- The questions to the archives are in `addresses.csv`, with time and SHA-256; `fetch_again.py` asks them again. Some programs also need files of looks 4 and 10, whose questions were not logged, so their list is not complete.
- **Nobody outside has repeated any of this yet.**
- What we got wrong on the way stands in the notes and in `CHANGELOG.md`.
