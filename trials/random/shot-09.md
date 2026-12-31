# Shot 9

> **Working notes, not checked by an astronomer.** The page corrected some of them; if they differ, the page counts.

Place 59.7401, +36.7843. Drawn: Hubble or Euclid pictures, "the strangest colour". **The drawn data do not exist here**: no Hubble or Webb picture within 0.35 degrees (MAST), no Euclid DR1 object within 0.2 degrees. "Hubble or Euclid" is the last kind on the list in draw.py, so I went on at the top: **Gaia DR4 light curves**, which also measure blue and red light at each visit.

Order: Gaia's server was overloaded for more than an hour after the internet break, so the first look of shot 10 was written and saved before this one. I had not checked shot 10 anywhere when I looked at this one.

## First look (before any list)
2,539 stars in the circle of 0.2 degrees. Thrown out by the rules (RUWE above 1.4, neighbour within 0.5 arcseconds): 425. For 2,063 I have the light curve in white, blue and red. Looked at: colour against brightness and distance, map by colour, curves of 9 stars with extreme colour, the 9 whose colour changes most, the 9 whose brightness changes most, and 30 random ones.

1. **59.51052, +36.81933 (Gaia DR4 220277847433997056), G 13.79.** Its colour swings by 0.2 mag, seven times more than its equals, always bluer when brighter. Brightness swings by 0.35 mag. 64 visits.
2. **59.71770, +36.69153 (220261973235075840), G 16.52, colour 2.82.** Very red, and swings by almost 0.5 mag; its equals by 0.02. Gaia gives it no distance and no RUWE, so the rule could not judge it. 50 visits.
3. **59.58384, +36.83328 (220278465909473408), G 18.19, colour 3.42.** The reddest of all, by 0.2 mag. With its distance it is much brighter than a normal star of this colour.

Seen and not counted: three other stars swing by 0.3 to 0.5 mag without changing colour; one very blue, faint, near star.

## Second archive, then the lists, then the likely reason (added later)
SIMBAD and VizieR were still down. Used: ZTF, NED, VSX, WISE, SkyDex copy, GitHub (third star).

1. **Known.** VSX: CSS_J035802.5+364909, two stars that touch and circle each other in 0.399 days. Gaia gives half of that, 0.1996 days, as usual when both halves of the curve look alike. ZTF sees the same swing (0.4 mag).
2. **Two archives disagree, and Gaia is the one that errs.** ZTF measured it 1,100 times in red from 2018 on: quiet, 0.02 mag. Gaia's own notes say its image changes with the direction in which Gaia scans across it (0.28; the third star has 0.007), and no movement could be fitted. Most likely two stars very close together, which Gaia measures differently each time. Not in VSX.
3. **Probably a young red dwarf.** Distance 278 parsec, in the direction of the Perseus star nurseries, whose groups lie at about 300 to 400 parsec (Pavlidou and others 2021, as given in search results; I did not open the paper). Young stars are larger and so brighter. Against it: of 11 stars at this distance here, none other moves with it. ZTF: 2,800 red points, no clear change beyond the noise. WISE has it, a little bright at 12 micrometres, weak. Not in VSX, no type in NED. "Young" is my guess; a spectrum would decide.

SkyDex: none within 0.02 degrees. Left over: nothing unexplained.
