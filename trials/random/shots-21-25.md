# Shots 21 to 25 · what came out

Written 2026-12-30 21:57 UTC by an AI agent. The five shots were taken in order, without reading shots 1 to 20. Looking rules version 2 and the record rules.

| Shot | Data, way of looking | Used and seen | Odd thing | Boring reason | How sure | Already public? |
|---|---|---|---|---|---|---|
| 21 | X-rays (eROSITA DR1), strangest shape | 3,705 photons, 9 blobs | 1. a wide weak glow without a point in it, 131.266, -70.479 | gas of a group of galaxies, or several weak points | **not settled**; excess likely real | three weak points in it yes, the glow not found |
| 22 | Gaia DR4, too regular | 382 stars, 68,533 pairs | 1. a clock of 53.9 days | Gaia's scan direction on a close pair | likely | no |
| | | | 2. two objects that change alike | chance; one is a quasar | proven | the quasar yes, the pair no |
| 23 | no Hubble or Euclid picture here, so Gaia DR4; two archives that contradict | 16,849 stars | 1. a star that vanishes twice | a lost passage of Gaia | likely | no |
| | | | 2. a star half as bright again in some weeks | hidden close neighbour | likely | no |
| | | | 3. two stars that jump on the same days | the same | likely | no |
| 24 | SPHEREx DR1 colours, two archives that contradict | 113 stars, 48 pictures | 1. 3.8 times too bright | a galaxy measured as a point | proven | yes |
| | | | 2. 3.8 times too bright, jumping | two bright neighbours | proven | not found as odd |
| | | | 3. 1.9 times too bright | double star | proven | not found as odd |
| 25 | Legacy Survey pictures, two archives that contradict | 1,295 Gaia stars, 4,598 points of light | 1. a blue smudge | cosmic ray in one exposure | likely | no |
| | | | 2. a green line | cosmic ray in one exposure | likely | no |

**Sum:** 11 odd things. 4 proven boring, 6 likely boring, **1 not settled** (the X-ray glow of shot 21). Nothing "unexplained" that two archives agree on. By record rule 10 the glow is the one for the second look by Codex. What would settle it: a deep picture of galaxies there, the later eROSITA surveys, or a longer X-ray pointing.

"No" in the last column means: not found in the lists that answered. VizieR did not answer in any of the five shots, so nothing here is "nobody knows it".

## What went badly
- **Servers.** VizieR never answered; SIMBAD only through the copy at Harvard, and not at all for shot 21. Gaia at ESA and Heidelberg gave 503; the DR4 file store worked. NOIRLab timed out in shots 21 and 25. The German eROSITA server was down, NASA's copy worked.
- **An error message taken for data.** In shot 25 I wrote "three rows" where the server had sent an error of 617 bytes with the code 200. Corrected in the file. The code 200 alone proves nothing.
- **Shot 23 covers only 61% of its circle**, because the field is crowded and the download limit was near. All five shots together used 249 MB of 250.
- **Shot 25 was measured on a coarse colour picture**, not on the survey's own list, because that list did not come.
- **Changes after the plan** stand in each file: the wide search in shot 21, the error floor in shot 22, the companion test in shot 23, the one-colour search in shot 25. All were tried after I had seen something.
- **Small number errors** in first looks of shots 21, 23 and 25 were corrected below, not written over.
- A few first probes of servers for shot 21 and some file-store lists were typed by hand; they are noted in queries.csv only in one line, without the exact time of each. GitHub was asked only in shot 21.
- One helper program of the common folder that I read before starting holds pieces of shots 9 and 10 (places, no results). It steered nothing that I know of.

## New camera and method effects
1. Gaia: single measurements with a very small stated error make false clocks. An error floor removes them.
2. Gaia: 53.9 days as a false rhythm of a close pair; the number ipd_gof_harmonic_amplitude warns of it.
3. Gaia: single passages with 3 to 15% of the light, sometimes in two stars at the same moment (11 in 6,136 stars).
4. Gaia in crowded fields: light jumps by a fixed step when a hidden neighbour lies along the scan. ZTF then sees the higher value all the time.
5. ZTF: large false scatter within 15 arcseconds of stars brighter than magnitude 14.
6. AllWISE: 2MASS light of only one star of a pair, or the point value of a galaxy. "Alone" must be tested with Gaia.
7. Legacy Survey: cosmic rays stay as marks of one pure colour where only one good exposure exists.
8. eROSITA: the catalogue cuts a wide weak glow into points of width zero.

The rules are not changed by this before shot 30.

## For whoever repeats it
Everything lies in data/random/s21 to s25: programs, shared files, every question with time and answer code (queries.csv), raw answers, pictures. Files above 20 MB: the eROSITA photon list (55,759,453 bytes, SHA-256 1ebd68cb08c7fa68c06b42f3fe69e71951aac59303b47275b51c45ee735b08ff); the fingerprints of all raw files are in raw.sha256 or blocks.sha256. I ran the main measuring program of shots 21, 23, 24 and 25 again from a copy in an empty folder: the tables were identical. Shot 22 was not run again.
