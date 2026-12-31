# Shot 24 · SPHEREx DR1 colours · two archives that contradict each other about the same object

> **Working notes, not checked by an astronomer.** The page corrected some of them; if they differ, the page counts.

Place: 141.9927, -28.0370, circle of 0.2 degrees. Looking rules version 2 and the record rules.

## Plan (written 2026-12-30 21:05 UTC, before the first picture of the field)
So far: the list of SPHEREx pictures here (259 in DR1, in six detectors D1 to D6) and one cut-out of 6 by 6 pixels, opened only for the build of the file.

- **Question:** about which star do SPHEREx (2025 and later) and the older infrared sky surveys 2MASS (about 2000) and WISE (2010) say different things?
- **Data:** SPHEREx DR1 level 2 pictures (IRSA), cut out to 0.4 by 0.4 degrees, only the light and the flags. My download limit is 250 MB for five shots and 36 MB are left, so 48 pictures: 12 each of D2 (near J and H), D3 (near Ks), D4 (near W1) and D6 (near W2), drawn by seed 24 from all in DR1. D1 and D5 are left out. AllWISE catalogue with its 2MASS brightness (IRSA, allwise_p3as_psd).
- **Stars:** in the circle, W1 between 7 and 13.5, measured in J, H, Ks, W1 and W2, no neighbour brighter than own + 2.5 within 15 arcseconds.
- **Measurement:** light in a circle of 2.5 pixels (15 arcseconds) minus the middle value of a ring of 5 to 8 pixels; pixels with bad flags make the measurement void. Expected light: straight line in log(light) against log(wavelength) through J, H, Ks, W1, W2. In each picture all stars together give the zero point and a straight dependence on J-Ks; what is left is the star's own difference.
- **Three kinds of contradiction:**
  a. *Too bright or too faint in one detector:* 5 or more good pictures, middle difference above 25% and above 6 times its uncertainty.
  b. *Missing:* expected light above 10 times the noise, and nothing (below 3 times) in 3 or more pictures of a detector.
  c. *Extra:* a point of light above 10 times the noise in 3 or more pictures of one detector within 1 pixel, with no AllWISE object within 9 arcseconds.
- **What I look at with my eyes:** one full cut-out of each detector, 30 stars drawn by seed 24 (own colours over wavelength), the 6 most extreme of each kind with picture.
- **What counts as odd:** passes a, b or c and is there in the single pictures.
- **Further archive:** unWISE or NEOWISE by time, 2MASS and Pan-STARRS or Legacy pictures. Then the lists.

## First look (written 2026-12-30 21:16 UTC, before any check)
- **Numbers:** 3,418 AllWISE objects around the place; 116 stars pass the selection (21 more were not alone), 113 measured; 48 pictures, 425 star-and-detector pairs with 5 or more good pictures. Kind a: 13 pairs, which are 6 stars. Kind b: none. Kind c: 2, both the same point.
- **Really looked at:** 4 full cut-outs, close-ups of 7 places in 4 detectors (28), 30 random stars and the 6 stars of kind a as light over wavelength; in 4 picture files.
- SPHEREx and the old surveys agree well here: for the whole field the ratio lies between 0.94 and 1.06 in D2, D3 and D4, with a scatter of 3 to 10% per star and picture. D6 lies 0.84 to 1.03.
- **Odd thing 1:** 141.82442, -27.96995 (AllWISE J092717.86-275811.8, W1 12.29). SPHEREx sees 3.83 +- 0.13 times the expected light at 1.1 to 1.6 micrometres (11 pictures), 2.88 +- 0.14 times at 1.65 to 2.4 (10 pictures), less and less towards 5.
- **Odd thing 2:** 141.86772, -28.00104 (J092728.25-280003.7, W1 13.40). 3.76 +- 0.32 times (D2, 10 pictures), 2.63 +- 0.27 (D3, 8), 2.79 +- 0.27 (D4, 7). The single pictures jump about, which the other stars do not do.
- **Odd thing 3:** 142.16490, -28.01153 (J092839.57-280041.5, W1 13.18). 1.92 +- 0.02 times (D2, 10), 1.82 +- 0.04 (D3, 11), 1.34 +- 0.07 (D4, 8): a smooth curve, twice too bright, in spring 2025 as well as later. By eye a single round point.
- Also passed, about 1.3 to 1.4 times: 142.01743, -27.85650; 141.89200, -28.10060; 141.96169, -27.88925. The extra point (kind c, 141.8311, -27.9569; 3 pictures in D2, 5 in D3) lies 10 arcseconds from an AllWISE object.
- Programs: c_get.py, d_wave.py, e_measure.py (e_measure.txt), f_draw.py. Seed 24 for the pictures and for the 30 stars.

## After the look (written 2026-12-30 21:24 UTC)
**1: proven, a galaxy measured with too small a ruler.** 2MASS has the place in two lists: as a point (J 14.90) and as an extended object (2MASX J09271784-2758118, J 13.62). AllWISE carries the point value. The whole galaxy plus a star 9.8 arcseconds away gives 3.65 times the point value; SPHEREx sees 3.83 +- 0.13. The Pan-STARRS picture shows a galaxy with one curved arm. SIMBAD: LEDA 139193, a galaxy with an active centre (Seyfert 2), redshift 0.0734. **Already public:** yes.
**2: proven, neighbours.** Two stars twice as bright (J 13.61 and 13.14) lie 16.2 and 16.7 arcseconds away, just outside my limit of 15, and Gaia sees three stars inside 3 arcseconds. How much of the neighbours falls into the circle depends on where the star sits on the big SPHEREx pixels, so the values jump. Not in SIMBAD.
**3: proven, a double star.** Pan-STARRS and Gaia show two nearly equal stars (G 15.34 and 15.62) less than 4 arcseconds apart. AllWISE has joined them to one object but took the 2MASS light of only one. All 2MASS stars within 8 arcseconds together give 1.93 times; SPHEREx sees 1.92 +- 0.02. Different distances and motions in Gaia (parallax 0.93 and 0.32): not a true pair. Not in SIMBAD.
**The others:** 142.017, -27.857 and 141.962, -27.889 are close doubles too (Gaia); 141.892, -28.101 has a second star 9.5 arcseconds away that my selection missed, because AllWISE does not list it (then 1.38 times, SPHEREx 1.40). The extra point 141.8311, -27.9569 is a star of 2MASS (J 16.5) and Gaia (G 18.5) that AllWISE lacks at its place.
- *Lists:* VSX nothing at 1, 2, 3; NED names only; SkyDex offline copy nothing within 0.5 degrees. VizieR **not checked** (no answer), GitHub not asked.
- *Further archives used:* 2MASS point and extended lists, Gaia DR3, Pan-STARRS. The Legacy Survey has no picture here. **Planned but not done:** NEOWISE over time, because nothing was left to explain.
- *New effect for the list:* AllWISE joins its own light with the 2MASS light of only one star of a close pair, or with a point value of a galaxy. So "SPHEREx against 2MASS+WISE" finds doubles and galaxies first. My "alone" test must use Gaia, not AllWISE.
- Links: SPHEREx picture (answers with a cut-out; used here): see the addresses in data/random/s24/cuts.csv, for example https://irsa.ipac.caltech.edu/ibe/data/spherex/dr1/level2/2025W18_2B/l2b-v27-2026-197/3/level2_2025W18_2B_0442_1D3_spx_l2b-v27-2026-197.fits?center=141.8244,-27.96995&size=0.05 ; Pan-STARRS https://ps1images.stsci.edu/cgi-bin/ps1cutouts?pos=141.82442+-27.96995&filter=color

**Result: three odd things, all explained and proven: a known galaxy, crowded neighbours, a double star. SPHEREx and the older surveys do not contradict each other here.**
