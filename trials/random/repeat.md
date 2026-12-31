# Repeat tests

| Date | Look | What was repeated | Result |
|---|---|---|---|
| 30 December 2026, about 22:00 | 5 | The main program of the look (`s5/a.py`: selection, search for rhythms, picture of the 36 strongest) in an empty folder, from only the kept raw data and programs, with the same software on the same Mac | The picture of the 36 stars came out identical, byte for byte. |

**What this does not show.** The download was not repeated, nor the comparison with other archives, nor the eye of the agent. The leading agent picked look 5 itself; it was not drawn by chance. Another computer or other software versions were not tried.

## Look 13, drawn by chance from looks 11 to 15 (rules 8 and 9)
The leading agent drew it on 30 December 2026, 23:30. The testing agent did this, not the agent that made the look.

### A. A second pair of eyes (saved 23:38, before reading the first answer)
**Seen before looking:** only the plan of shot 13 and its two notes on changes. Not opened: the first look, the checks, the summary of the batch, the log, the programs.
**Pictures:** the five that the first agent opened before it saved its first look (commit 90cfb29, 23:12:19): `motion.png`, `look_motion.png`, `look_speed.png`, `look_chance.png`, `look_pair.png`. Not opened: `odd3.png`; it is not in the list of opened pictures, and its name says that it shows chosen things.

My three odd things:
1. **Star ..7193984** (271.281939, -7.990088, G 14.2; `look_speed.png` no. 1, and the highest point in the right half of `motion.png`). About 700 km/s across the sky, by far the fastest. It is orange and its light changes by about 0.1 mag. My guess before any check: a far giant whose distance is wrong.
2. **Star ..8084608** (271.145349, -7.914985, G 18.4; `look_motion.png` no. 3). Its light seems to have two levels, about 18.43 and about 18.33, with little between. It jumps between them again and again.
3. **Star ..7340416** (271.413094, -7.736912, G 13.5; `look_motion.png` no. 19). It gets slowly and steadily brighter over five years, by about 0.01 mag, and it also moves unlike its neighbours.

Seen, but not among the three: ..4139136 (`look_chance.png` no. 5), a few deep drops to about 19.4, which looks like two stars covering each other; it was a chance star without an odd motion.

Small digits in the pictures are hard to read; the star positions above can be wrong in the last figures.

### B. The recalculation (30 December 2026, 23:43, after part A was saved as c6285f7, 23:38)
In a new folder, without network, on the same Mac with the same software versions (the installed Python was compared with `software.txt`: identical). Everything in one command: `trials/random/repeat-13.sh <new folder>`; it was run in a second new folder too, with the same result.

**Kept.** The archive has the SHA-256 from the list, and all 177 files in it have theirs. The Gaia list, the 135 pieces of the light-curve files, the field picture, the answers of the second archives, the look's own programs and the exact questions are there.

**Missing or in the wrong place**
1. **`data/epsizes.txt`, the list of file sizes, was kept nowhere:** not in an archive, not in the fingerprints, not in git. Without it three programs stop at once (`pages.py`, `sheet.py`, `c_numbers.py`): no light curves, no star pictures, no numbers of the three odd things. **With the kept things alone, as they are, the repeat fails here.** I could rebuild the five lines that this look needs from its kept question log. After that everything ran.
2. **The look's archive is not enough by itself.** It needs `lib.py`, `bulk.py`, `pages.py`, `sheet.py` and `hips.py` from look 11, and `c.py` and `gaiabulk.py`, which are in no look of this batch, only in `kept/programs`. `rows.py` from look 12 was not needed.
3. **The kept programs do not run where they lie.** In the kept copy the folder is written as `./data/random`, which works only from the project folder, while the other programs want to be started inside `s13`. A link was needed. In the archive of look 11 the same programs carry the full folder name of this Mac: there they would have read the old results instead of the new ones.
4. **The command lines are not in the archive.** I worked out those for `pages.py` and `sheet.py` from the programs; afterwards the log showed the same ones.
5. **Some numbers have no program** (marked "by hand" below), against rule 3. I calculated them with `repeat-13-numbers.py`.
6. The copy of SkyDex is not in the archive. For GitHub only the length of each answer is.

**Files:** `picked.csv`, `lc.npz`, `motion.png`, the four `look_` pictures and `odd3.png` came out identical, byte for byte.

| Number in shot 13 | Comes out | |
|---|---|---|
| 4,523 sources; 4,207 after rule 1; 1,164 with a good distance | 4,523; 4,207; 1,164 | same |
| 75 beyond 5 spreads; 2 faster than 400 km/s; 1 pair | 75; 2; 1 | same |
| 20 + 10 (one in both) + 1 pair + 30 = 61 stars; 3,763 measurements | 61; 3,763 | same |
| Neighbours (-1.7, -4.2), spread 2.4 and 3.1 | (-1.67, -4.22), 2.43 and 3.07 | same |
| "The largest differences ... at 100 to 300 parsec" (by hand) | the 20 lie at 97 to 2,421 parsec; the first seven at 97 to 314, 11 of the 20 beyond 320 | **different** |
| Pair: 2.1 arcseconds, parallax 2.11 and 2.21 (by hand) | 2.15; 2.114 and 2.206 | same |
| "One slow fading of 0.03 mag" (by hand; star not named) | the only one that fits, ..6572672: 0.011 between the first and the last 400 days; middle 90% of all points 0.021 | **different** (another way of measuring; theirs is not written down) |
| Star 1: 13.64 (0.01) mas per year; parallax 0.089 +- 0.016; 723 (615 to 879) km/s | 13.637 (0.009); 0.089 +- 0.016; 723 (615 to 879) | same |
| Star 1: +99.6 +- 1.0 km/s; G 14.22 to 14.32; 63 measurements, error 0.001 | 99.63 +- 1.00; 14.224 to 14.318; 63; 0.0012 | same |
| Star 2: 11.36 (0.01); 0.117 +- 0.021; 462 (391 to 562) km/s | 11.362 (0.012); 0.117 +- 0.021; 462 (391 to 562) | same |
| Star 2: +56.5 +- 1.0; G 14.926 to 14.961; 64, error 0.001 | 56.54 +- 1.03; 14.926 to 14.961; 64; 0.0014 | same |
| Star 3: 61.4 (0.1); 21 spreads; 4.38 +- 0.18; 66 km/s; RUWE 1.354; double peak 3% | 61.411 (0.098); 20.9; 4.381 +- 0.179; 66; 1.354; 3 | same |
| Star 3: 42 at 18.438 (0.016), 10 at 18.340 (0.011), error 0.010; no jump in 22 close pairs | 42 at 18.438 (0.016), 10 at 18.340 (0.011); 0.0102; 0 of 22 | same |
| 2MASS, star 1: 0.23 away, expected 0.24, error 0.06 | 0.230; 0.248; 0.06 | nearly: they wrote only the north-south part |
| 2MASS, star 3: 1.26 away, expected 1.11, error 0.06 | 1.266; 1.117; 0.06 | nearly: same reason |
| DR3, star 1: parallax 0.138 +- 0.025, 466 km/s (by hand) | 0.1382 +- 0.0249; 466 | same |
| DR3, star 2: 0.129 +- 0.063; star 3 at about 230 parsec | 0.1294 +- 0.0626; 228 | same |
| J minus K 1.53, K 8.90 (star 1); 1.32 (star 2) | 1.53, 8.90; 1.32 | same |
| Star 1 at 7 to 11 kiloparsec: 330 to 550 km/s | 7.2 to 11.2: 327 to 551. **The same program also prints 701 km/s at 13.7 kiloparsec, inside the error of the distance; the shot file leaves that out** | same, but not complete |
| Star 2: 200 to 375 km/s | 200 to 375 | same |
| ZTF, star 2: 852 times in r, middle 90% within 0.05 | 852; 0.046 | same |
| Star 3: ZTF 22 times in r, error 0.07; Pan-STARRS 10 times, 18.93 to 19.05 | 22, 0.067; 10, 18.927 to 19.048 | same |
| A star of G 20.7 at 2.8 arcseconds (by hand) | G 20.75 at 2.81 | same |
| SIMBAD, VSX and VizieR: none | the kept answers are empty | same |
| SkyDex and GitHub: none | | SkyDex could not be calculated: its copy is not in the archive. GitHub: not the answers, only their length (3 characters each, as an empty list has) |
| Asking all archives again | | not done: this test had no network |

**Also seen**
- **One planned step was left out and not said:** throwing out the light rhythms of 31.4, 15.6 and 8.14 days. No program of this look does it, so "4,207 after rule 1" means only RUWE and near neighbours.
- "A neighbour within 0.5 arcseconds" was tested only against stars brighter than G 19, because only those were in the list.
- The first look says 23:20; git saved it at 23:12:19. The time in the file is wrong, the order is right. The list of opened pictures has times up to two minutes before the pictures existed (asked at 23:09, made at 23:11).

### C. My eye against the first look
| First look | Mine | |
|---|---|---|
| 1. Red variable at 720 km/s, ..7193984 | my no. 1 | agree |
| 2. Second fast star, 460 km/s, ..8722944 | not chosen | only theirs |
| 3. Near star with two brightnesses, ..8084608 | my no. 2 | agree |
| not named | my no. 3, slow brightening of ..7340416 | only mine |

**2 of 3 agree.** This is not two independent people: both of us are AIs of the same maker, saw the same prepared pictures and read the same plan, which says beforehand that more than 400 km/s is odd. By that plan their no. 2 was the better choice than my no. 3: I missed it, although its point stands above 400 in `motion.png`. My brightening is real in the numbers but smaller than I wrote: 0.005 mag, not 0.01 (error of one measurement 0.0008). The star with deep drops (..4139136, 19.42 and 19.07 against 18.6 normally) is not named in the first look, which calls the 30 chance stars "nothing special" apart from two others.

### Could an outsider repeat this look?
**Not with what was kept as it stands: one small list was missing and the light-curve programs stop without it; somebody who can read the programs can rebuild it, and then almost every number comes out the same, two do not, and the choice of what is odd agrees in two of three.**
Not shown: another computer, other software versions, or a fresh download.

## Look 17, drawn by chance from looks 16 to 20
The leading agent drew it. The testing agent did this, not the agent that made the look.

### A. A second pair of eyes (written 31 December 2026, 01:14, before reading the first answer)
**Seen before looking, so this eye was not fully blind:** the plan of shot 17 and its note on changes, which already says that "a grey band" was seen; and the title of a saved step in the list my order came with: "look 17: the band lies in the row of two bright stars at the edge of the chip". My no. 1 is therefore not an independent find. Not opened: the first look, the checks, the summary of the batch, the log, the programs, the second look from outside.
**Pictures:** `a3.png`, `a5_passing.png`, `a5_motion.png`, `a6_band.png`, `a5_random.png`, `a7_lc.png` (list of opened pictures, up to 20:18 UTC). The versions now in the folder; two of them had been opened twice, and an earlier version could have looked different. Not opened: `b2_band_second.png` (20:25, made for the checks).

My three odd things:
1. **The grey band** at about 129.669, 34.586 (`a5_passing.png`, first row; `a6_band.png`, exposures 1 and 3). About 50 arcseconds long and 10 wide, lying along the rows of the camera, at the same place on 8 November 2018 and 25 April 2019, and in none of the other ten exposures. Something in the sky would not lie so straight along the camera twice. My guess: light or charge from a bright star, a fault of the camera.
2. **Star at 129.6826, 34.6545** (r 17.8, `a7_lc.png`, row 5, first). It gets brighter by about 0.05 mag between 2019 and 2021 and stays so until 2026. Its neighbours stay level.
3. **Star at 129.6787, 34.8252** (r 15.8, `a7_lc.png`, row 1, second). A slow wave of about 0.02 mag: brightest in 2021, faintest around 2024, bright again in 2026. It is also among the ten largest motions.

Seen, but not among the three: the two points that lost 0.4 mag in `a3.png` (129.7530, 34.7304 and 129.7479, 34.7382) lie in the rays of a very bright star, so I take them for false; the short black line at 129.5967, 34.6467 (12 December 2018) and the single dark points look like cosmic rays.

Small digits in the pictures are hard to read; the last figures of the positions can be wrong.

### B. The recalculation (31 December 2026, 01:15, after part A was saved as 8775688, 01:14)
In a new folder, without network, on the same Mac with the same software (compared with `software.txt`: identical). One command: `trials/random/repeat-17.sh <new folder>`; it also runs `repeat-17-numbers.py`. Run in two new folders, same result, about half a minute each.

**Kept.** The archive has the SHA-256 from the list, and so have all 331 files in it and all 33 shared files. The programs in git are the same as in the archive. Star lists, Gaia rows, cut-outs, light curves, answers of the lists and the copy of SkyDex are there. Nothing from the shared archives was needed. The faults of look 13 (a missing file, programs in other folders) did not come back.

**Missing, or not running as kept**
1. **`a2_get.py` (the choice of the 12 exposures) stops without network:** it asks IRSA for the size of each star list although the lists are kept. Its result `epochs.json` is kept, so the rest could go on. Repair in my script: the size of the kept file is given instead. Then it makes the same `epochs.json`.
2. `shared-16-20.tar.gz` has no fingerprint of its own in the lists and is not set to read-only. Its contents are all right.
3. The order of the commands is only in the log, not in the archive. The printed answers of `a2_get.py`, `a5_pics.py`, `b2_second.py`, `b1b_second.py` and `lists.py` are only in the log too.
4. `g_src.py` prints "Gaia DR4" when it reads the kept file. The rows are DR3, as the shot file and the question log say. Somebody who repeats the look is told the wrong release.
5. GitHub: only the length of the answer is kept. VizieR was never answered. The quotation from the ZTF notes and the links were not opened again (no network).

**Files:** of 17 results, 14 are identical, byte for byte: `epochs.json`, `stars.csv`, `pick.json`, `passing.json`, `curves.npz`, `a3.txt`, `a4.txt` and all seven pictures. `a6.txt`, `a7.txt` and `b1.txt` differ only in the last line, the megabytes loaded by all five looks together.

**Numbers:** about 78 in sections 2 and 3 (counted by hand); 75 agree, 3 differ.

| Number in shot 17 | Comes out | |
|---|---|---|
| 12 lists, 4 + 4 + 4; 319 judged, 304 kept, 15 thrown out | the same | same |
| 19 + 17 + 30 pictures twice, band in 12: 144; 53 light curves (sums by hand) | 144; 53 | same |
| Difference to Gaia 2.2 and 1.8; common offset 1.9 and 4.9 mas/yr | 2.19, 1.83; 1.92, 4.88 | same |
| The ten fastest move as Gaia says; no brightness change beyond the limit (by hand) | largest difference 2.0 errors; largest score 3.75, limit 5 | same |
| 48 passing points, 34 within 35 arcseconds of a bright star (by hand) | 48; 34 (one of them at just over 35.0) | same |
| 5 sharp hits, 1 track, 4 on the band (by eye) | 5, 1, 4 | same |
| **"4 pieces of a neighbour star" (by eye)** | **3. The fourth point has no Gaia star within 16.8 arcseconds; see below** | **different** |
| Band: 129.667, 34.586; 59 x 14, 16.0, noise 5.6; 70 x 14, 25.6, noise 6.4; within 2 arcseconds; not in ten | the same; 1.8 arcseconds | same |
| Star 2: place, r 16.06, 12 measurements; +6.1, +3.0, error 1.7; 4.4 and 4.0 errors; one in 266, next 3.2 | the same | same |
| Star 2: 1719 points, scatter 0.013, error 0.013 | the same | same |
| Star 2, Gaia: RUWE 1.00; 0.53 +- 0.05, -9.35 +- 0.04; CatWISE -16 +- 10, -31 +- 11 (by hand) | 1.003; 0.530 +- 0.051, -9.347 +- 0.037; -15.6 +- 10.0, -31.2 +- 10.6 | same |
| **"84 further exposures"** | **82: the exposures of 2018-11-08 11:08 and 2019-04-25 03:39 are the two in which the band was found. Without them 6 of 19, not 8 of 21** | **different** |
| **8 of 21 "between May 2018 and 1 May 2019"** | 8 of 21, but **the first of the 21 is from 1 November 2018** | **different** |
| 0 of 19 later; 0 of 44 in the other fields; 38 errors at 11:08, -1 at 11:55; no at 09:18, yes at 10:44 | the same | same |

**Also seen**
- **One point was sorted wrongly and not followed up.** 129.66273, 34.66742, r 19.04, only in the exposure of 25 April 2019, 03:39 UTC. It has the shape of a star in ZTF's own list (sharp -0.05, chi 0.88; the five sharp hits have chi 5.8 to 9.9). So it is neither a sharp hit nor a piece of a neighbour. By the plan a passing point is odd if it is "no known asteroid and no camera fault". **No program of this look asks for asteroids, and the shot file does not say so.** An asteroid is my first guess, only a guess. It has to be asked; I had no network. I missed it too: in part A I called the single dark points cosmic rays.
- "Gaia's false rhythms" stand in the plan as a reason to throw stars out. No program does it, and the shot file does not say so. The same was found in look 13.
- The plan asks for a brightness change above 5 errors in the exposures and in the ready light curve. For the light curves no program works out errors.
- "NED only as an infrared source" (star 2): the kept answer also has SDSS J083741.41+344904.2, about 4 arcseconds away. At the band NED has three infrared sources within 40 arcseconds; the shot file names only the lists that have none.
- The times in the shot file agree with git (first look 00:18:42, checks 00:25:54, local time).

### C. My eye against the first look
| First look | Mine | |
|---|---|---|
| 1. Grey band | my no. 1 | agree, but I had been told of a band before |
| 2. Star ..42233, ZTF and Gaia differ | not chosen | only theirs; it is found by a number, hardly by eye |
| not named | my no. 2, brighter since 2019 (129.68245, 34.65449) | only mine |
| not named | my no. 3, slow wave (129.67873, 34.82522) | only mine |

**1 of their 2 agrees, and that one is not independent.** By the plan my two stars are not odd: in the 12 exposures they changed by only 1.4 and 0.1 errors. In the ready light curves both changes are there. No. 2 changes by 0.060 mag between its yearly medians (error 0.003 to 0.007), more than any of 23 random stars (0.004 to 0.028). No. 3 changes by 0.026 mag (error 0.001 to 0.005), more than the nine random stars brighter than r 16.5 (at most 0.011), but four fainter ones change as much. Likely ordinary variable stars; not checked in any list. The first look does not mention them. Both of us are AIs of the same maker and saw the same prepared pictures.

### Could an outsider repeat this look?
**Partly: every measurement comes out the same, after one small repair to a step whose result was kept. What was sorted and counted by hand does not all hold: three numbers differ, and one point that was sorted wrongly still has to be checked against the known asteroids.**
Not shown: another computer, other software versions, or a fresh download.

## Look 21, drawn by chance from looks 21 to 25
The leading agent drew it. The testing agent did this, not the agent that made the look.

### A. A second pair of eyes (written 31 December 2026, 01:58, before reading the first answer)
**Seen before looking, so this eye was not blind for the glow:** my order says that a glow may be involved, a picture is called `pic_glow.png`, and that picture has a circle drawn around it. My no. 1 is therefore not an independent find. File names also told me that Swift, an optical picture and lists were used later. Read: only the plan of shot 21. Not opened: the first look, the checks, the summary of the batch, the log, the programs, the second look from outside.
**Pictures:** `pic_field.png`, `pic_cuts.png`, `pic_glow.png` (list of opened pictures, up to 20:01 UTC). `pic_glow.png` was opened twice, at 19:55 and 20:01; only the version of 20:01 is in the folder, so I cannot see what the first one showed. Not opened: `pic_swift.png` and `pic_optical.png` (20:05, made for the checks).

My three odd things (places read by eye, good to about 20 arcseconds; offsets in arcseconds from the middle of the field, east and north positive):
1. **A wide, faint glow** at about +250, -275 (131.266, -70.479), about 200 to 300 arcseconds across, longer from upper left to lower right. Seen at 0.6 to 2.3 keV, weakly at 0.2 to 0.6, not at 2.3 to 5 keV. No sharp middle. It is wider than any point source here. My guess: hot gas, such as a group of galaxies, or several faint sources together.
2. **A chain of hard photons** at about x -340, from y +150 down to -350 (middle about 130.776, -70.430), some 500 arcseconds long and narrow, nearly north to south, only at 2.3 to 5 keV. In `pic_field.png` it is a row of spots, in `pic_glow.png` a line. My guess: chance, or background along the direction of the scans; at these energies most photons are background.
3. **Blob 1 has a companion**: beside the source at -596, -61 there is a second, fainter group of photons about 50 west and 50 north of it, at about -646, -11 (130.523, -70.406), with a few photons between the two. My guess: two separate sources close together.

Seen, but not among the three: blob 3 (-424, -433) looks a little long and is strongest in the softest band; blob 6 (-2, 28) and blob 2 are strongest at 1 to 2.3 keV.

### B. The recalculation (31 December 2026, 02:03, after part A was saved as 64eaf00)
In a new folder, without network, on the same Mac with the same software (compared with `software.txt`: identical). One command: `trials/random/repeat-21.sh <new folder>`; it also runs `repeat-21-numbers.py`. Run in two new folders, same comparison both times, about a minute each.

**Kept.** The archive has the SHA-256 from the list, and so have all 70 files in it and all 33 shared files. The programs in git are the same as in the archive. Nothing from the shared archive was needed. **All 18 programs run as kept, without any repair.** That is better than looks 13 and 17.

**Missing or unclear in what was kept**
1. `shared-21-25.tar.gz` has no fingerprint of its own in the lists and is not read-only (same fault as in looks 16 to 20). Its contents are all right.
2. The order of the commands is only in the log. So are the printed answers of 13 programs, among them the Swift numbers (`k_swift.py`) and the NED search (`o_ned.py`). They come out again.
3. GitHub (asked for two of the three names) and the web search have no kept answer except in the log. Not repeated, no network.
4. `lists_glow.txt` was made with an earlier version of `lists.py`, which was changed afterwards. It says "NED NOT CHECKED"; NED was asked later by `o_ned.py`. The shot file is right. The first, slow version of `g_glow.py` is only in the log too.
5. The list of opened pictures counts `pic_glow.png` twice. The log shows that the first try, at 19:55, failed: the picture did not exist yet. So my remark in part A about an earlier version was wrong; the picture in the folder is the only one that was seen.

**Files:** of 14 results, 12 are identical, byte for byte: `field.npz`, `blobs.csv`, `cuts.csv`, `g_glow.txt`, `h_excess.txt`, `m_match.txt`, `raw.sha256` and all five pictures. `n_rest.txt` and `lists_glow.txt` differ only in the error lines of servers that did not answer.

**Numbers:** about 80 in the first look and the checks (counted by hand); 3 differ, the others agree. Two of the three had already been corrected in the shot file.

| Number in shot 21 | Comes out | |
|---|---|---|
| 3705 photons, 47 scans, 7.7 days; 9 blobs, 21 empty places | the same; 2747 of the photons lie in the circle, 958 in the margin | same |
| Glow: middle 131.266, -70.479; 168 photons in 200 arcseconds, 69 too many | the same | same |
| **"+- 15" and "4.7 sigma" (first look)** | **+- 14 and 4.9 sigma; the shot file corrects both itself** | **different** |
| 112 against 54.9; 0 of 1000 made-up skies; hard band 24 against 22.2 | the same. The 24 belong to a place 80 arcseconds south of the 112; at the same place 23 | same |
| Blob 4: 1.87 +- 0.30, 26 photons, 2.9 sigma (by hand); most in one scan 6 of 37 | the same | same |
| 35 scans, at most 12 in one; 1.75 and 1.46 | the same | same |
| Three points, 11 to 14 photons, likelihood 6.6 to 9.9, no width | 11.1 to 13.7; 6.6 to 9.9; 0 | same |
| 52 +- 13 (3.9), 42 +- 12 (3.4) | the same. The program also cuts out a fourth point, not named; without that the result does not change | same |
| Swift: 2258 s, 9 arcminutes, 25 against 13.3, 11.7 +- 5.2 | the same | same |
| **Swift "2.2 sigma" (by hand, no program)** | **2.27, so 2.3** | **different** |
| NED 3166, nothing with redshift inside the ring; 0.062 and 0.082 at 9 arcminutes or more | 3166; 268 inside, none with type or redshift; 9.1 and 10.4 arcminutes | same |
| VSX two K stars; 2RXS 7.6 arcminutes; SkyDex 2950, none | the same | same |
| 8 blobs within 12 arcseconds; blob 8: 18 photons, 4.3 expected, 28% hard; galaxy 6 arcseconds from blob 4 | largest 11.8; the same; 5.8 | same |

**Not done, and not named as not done**
- **The width of the blobs was never compared with a point.** The plan calls a blob odd if it is "wider or longer than a point by more than 3 sigma". `f_blobs.py` measures widths, but no program and no line in the log compares them with anything. The shot file says "the other 8 blobs look like points" and "Planned but not done: nothing left out". The second sentence is not right. I made a simple comparison, each blob against the mean of the others: none is wider by more than 1.7 sigma. So the result stands, but it had not been tested.

**Also seen**
- **"It comes from many scans, not from one" was written before it was counted.** The log shows the first look and the first run of `h_excess.py` in one and the same command, so the text was finished before the count was there. The count (35 scans) then agreed.
- The middle of the glow is called "a guess by eye". It is the number that `g_glow.py` worked out.
- Blob 4: a round blob never measures exactly 1. With the same distances and directions thrown by chance, 69 of 10,000 round blobs are as long. With nine blobs tried that is no surprise. "Not odd" holds.
- The made-up skies spread the photons evenly. That is fair here: the catalogue gives 583 seconds of exposure at the glow and 584 in the middle of the field.
- The eROSITA list has 17 sources in the circle; the look found 8 of them and does not give this number.
- Three HEASARC tables that were asked (`erass1cl`, `ros2rxs`, `xraycollinfo`) do not exist there. The shot file does not say so; it does say that the cluster list was not checked.
- The times agree with git (first look 00:01:42, checks 00:18:02, local time).

### C. My eye against the first look
| First look | Mine | |
|---|---|---|
| 1. The wide glow | my no. 1, same place and shape | agree, **but not independent**: I had been told of a glow, and the picture has a ring around it |
| not named | my no. 2, the chain of hard photons | only mine, and it is chance: 24 photons in the box, 13.0 expected, but 944 of 1000 made-up skies have a box as full somewhere |
| not named | my no. 3, the companion of blob 1 | only mine, and it is real |

**1 of their 1 agrees, and it is not independent. Of my other two, one falls and one stands.**
**The companion** lies at 130.5178, -70.4053, 76 arcseconds from blob 1: 13 photons in 25 arcseconds, 1.8 expected (chance about 1 in 10 million at this one place, chosen by eye). The eROSITA list has it, 11 arcseconds away: 1eRASS J084203.6-702408, likelihood 6.2. So it is a known weak source and nothing new. The blob program missed it; a likely reason is that its background ring (60 to 120 arcseconds) takes in the bright blob 1. The first look does not mention it. Both of us are AIs of the same maker and saw the same prepared pictures.

### Could an outsider repeat this look?
**Yes, for the calculation: every program runs from what was kept, and every measured number comes out the same. Three numbers worked out by hand differ slightly, two of them already corrected. One planned test, the width of the blobs, was not made and not named.**
This says nothing about what the glow is; that stays not settled. Not shown: another computer, other software versions, or a fresh download.

## Look 28, drawn by chance from looks 26 to 30
The leading agent drew it. The testing agent did this, not the agent that made the look.

### A. A second pair of eyes (written 31 December 2026, 02:48, before reading the first answer)
**Seen before looking, so this eye was not blind for the blue stars:** my order says that the look names three very blue stars and calls them "likely" hot subdwarf or white dwarf. The pictures of the extremes carry the first agent's labels ("bluest", "distance"), and its list of picks and two of its programs (`f_cut.py`, `g_own.py`) were opened. My no. 1 is therefore not an independent find. Read of shot 28: only the plan. Not opened: the first look, the checks, `eye.csv`, the printed results, the Gaia, SkyMapper and SIMBAD answers, the log.
**What I did:** a program of my own on the raw catalogue (21,470 objects in the circle, r 14 to 20), all 9 pieces of the colour picture and the three pages of extremes. Not opened: `randoms.png`, `colours.png`.

My three odd things (g-r and so on are differences of brightness in two colours, in magnitudes):
1. **The three bluest stars, as one group:** 265.12949, -48.05766 (r 17.26, g-i -0.68), 265.22359, -48.19010 (r 19.05, g-i -0.62), 265.41683, -48.04885 (r 19.82, g-i -0.46). The usual star here has g-i +0.97. All three are blue in every colour step and in the pictures, with steady brightness. The first stands beside an overexposed star, the second has a close neighbour. My guess: hot, small stars.
2. **A star whose brightness changes:** 265.27901, -48.19694, r 16.26. Its single measurements scatter by 18% in i and z and 10% in Y, but only 3% in g and r; stars of this brightness scatter by 1 to 2%. Its colours are off too (r-i -0.02, about 0.2 too blue; z-Y +0.18). No bright neighbour in the numbers (99% of the light is its own). My guess: a variable star, measured at different times in different colours.
3. **Seven stars that are too faint in Y only,** by 0.5 to 1.1 magnitudes, and normal in g, r, i, z, for example 265.10202, -47.97311 and 265.42579, -48.12140. Their Y measurements disagree with each other by more than the brightness itself. Six stand alone. My guess: a fault in single Y exposures, not the stars.

Seen, but not among the three: a small red galaxy at about 265.0634, -48.0461; many close pairs with one wrong colour, where the catalogue gave the light to the wrong star.

### B. The recalculation (31 December 2026, 02:56, after part A was saved as f7b3c47, 02:48)
In a new folder, without network, same Mac, same software (identical to `software.txt`). One command: `trials/random/repeat-28.sh <new folder>`; it also runs `repeat-28-numbers.py`. About 11 seconds. The programs of the look ran three times, same outcome each time; only my own numbers program was mended and extended in between.

**Kept.** All 197 files of the look and all 33 shared files have the SHA-256 from the lists; both archives agree with `archives.sha256` (the shared one now has a fingerprint too, an old fault mended). Programs in git = programs in the archive.
**Programs:** 10 of 11 run without repair. `d_cat.py` stops, as it did in the look: that question failed then, and `d2_cat.py` replaced it.
**Results:** 23 of 25 are identical, byte for byte, all catalogue tables and 14 pictures among them. `j_dist.txt` differs only in the words about VSX, which did not answer. `extremes.png` is not made: it comes from an earlier version of `g_own.py` that is only in the log; `extremes1..3.png` replaced it.
**Flaws in the files:** the head line of `own.csv` has four names too many, so a program that reads it by name gets wrong columns. `eye.csv` is written out by hand inside `h_eye.py`; it comes out again, but that does not test the eye.

**Numbers:** 171 number signs in the first look and checks (counted by a program, without the picture links; names such as "No. 23" and "DR3" count too). I compared the measured ones by eye with the printed results. **One differs:** "21,159 rated in 4 colour differences each" is 21,066 in four and 93 in fewer.

### C. My eye against the first look
| First look | Mine | |
|---|---|---|
| No. 23, 24, 25, the blue stars | my no. 1 | agree, **but not independent**: my order named them |
| not named | my no. 2, the star at 265.27901, -48.19694 | only mine, real, and known: Gaia calls it variable, an eclipsing pair with a period of 0.334 days; SIMBAD "EB*" was in the answer the look had kept. It was 648th of the 875 |
| five stars with one wrong value in r or z | my no. 3, seven stars with a wrong Y | the same fault in another colour. Among the 875 there are 20 with only Y wrong |

### D. What was overlooked, and what is wrong in shot 28
1. **A fourth real blue star is passed over in silence.** The text says that 6 stars are below g-i -0.3 and that two of them are false. That leaves four, but three are named. The fourth: 265.13046, -48.29121, r 19.98, g-i -0.36, all light its own, steady. It is in the printed list of `h_eye.py`, and SIMBAD's kept answer has it as "WD?". Gaia (asked by me): parallax 2.34 +- 0.50, true brightness 11.7. A fifth, 265.03441, -48.22774 (g-i -0.19): parallax 2.85 +- 0.57, true brightness 12.2, also "WD?" in the kept answer. **These two fit a white dwarf by a measured distance, better than No. 24 and 25 do.** The plan allows three odd things; it does not allow leaving out the fourth without a word.
2. **The plan's own test was not met, and the file does not say so.** Odd is only what stays strange "against at least 10 neighbours". The program used 3 neighbours for No. 23, 2 for No. 24, 1 for No. 25, and never more than 7 for any of the 60. With one neighbour there is no scatter to judge by. The colours are still right, because Gaia agrees.
3. **The search for strange colours was mostly a search for faults.** Of the 875, 802 share their light with a neighbour, 358 have a wild single measurement, and only 62 have neither. The 20 looked at were all false. So "which object has the strangest colour" is answered only for the blue and red ends. The median columns were recommended as a lesson, but the search was not done again with them.
4. "In the plan, not done" names 2MASS, WISE, VPHAS+ rightly. The limit "4 times the scatter" for "two colours off" and an added error of 0.01 magnitudes are in the program, not in the plan or the text.

**The ratings, by the words in record.md**

| Star | Shot 28 | The numbers | My rating |
|---|---|---|---|
| No. 23 | likely hot subdwarf | parallax 5.1 sigma. Dust on the whole line of sight is E(B-V) 0.19 (IRSA), so about 0.5 magnitudes in G at most: true brightness 5.0 becomes 4.5, colour even bluer. An ordinary hot star of brightness 1 would be 4.0 sigma off, a white dwarf of 8 or fainter more than 20 | **likely is right.** The missing test, a spectrum, should be named |
| No. 24 | likely one of two | 1.6 sigma. Brightness 4.5 is 0.9 sigma off, 8 is 1.9 sigma off | a hot small star: likely. Which kind: **not settled**, for two causes are open |
| No. 25 | likely white dwarf | the file's example, a white dwarf of brightness 10 at 0.9 kiloparsecs, needs a parallax of 1.15; measured is -0.10 +- 0.37. **That is 3.4 sigma off, 4.3 with dust.** One of brightness 8 is 1.9 sigma off (106 km/s), a subdwarf of 4.5 only 0.6 (529 km/s with dust, 680 without) | **not settled.** The speed speaks for a white dwarf, the parallax against the one named. Gaia's own classifier says white dwarf, but it has no class for subdwarfs that I know of |

The dust step (0.55 magnitudes in G for E(B-V) 0.186) is my own rule of thumb.

**What would a professional name first?** For such colours hot subdwarf or white dwarf, yes. The other causes:
- **Dust correction:** none was used, and dust makes stars redder. It cannot make a false blue star.
- **Blend:** no. Gaia sees one point each (RUWE 0.97 to 1.06); the neighbour of No. 24 is redder and would hide the blue. No. 23 stands 7 arcseconds from a bright star; only Y is disturbed.
- **Quasar:** no. All three move, by 3.1, 5.0 and 13.1 milliarcseconds a year, each more than 15 times the error. Shot 28 has these numbers for its use but never speaks of a quasar.
- **Binary that draws gas from its partner (cataclysmic variable):** not named, still open. The catalogue paper of hot subdwarfs ([Culpan and others 2022](https://ar5iv.labs.arxiv.org/html/2203.07938), read in part) names white dwarfs, ordinary A and B stars and "a few cataclysmic variables" as its main contaminants. For it: hardly anything. In Gaia No. 23 scatters more than 96% of stars as bright (1.7% against 1.3%), which the bright neighbour may cause; No. 24 more than 90%. Against it: steady to 1.5% in DECaPS for No. 23 and to 1% in g and r for No. 24.
- "In a public list" is no second proof. The candidate lists of that paper are chosen by Gaia's own colour and brightness, the same numbers used here. I did not find out which paper named these two stars.

**Asked by me, coordinates and Gaia numbers only:** IRSA (Gaia, dust), ESA Gaia archive, SIMBAD at Harvard (references: no answer), VizieR (down: subdwarf, white dwarf, VPHAS+ and VSX lists not checked). 3 megabytes. These answers are in `data/repeat-28-eye/net/`, not in an archive.

### Could an outsider repeat this look?
**Yes: every program that worked then works now, and every measured result comes out the same. The three blue stars are real. But there are at least four, the plan's test with 10 neighbours was not made, and "likely white dwarf" for No. 25 is said too strongly.**
Not shown: another computer, other software versions, or a fresh download.
