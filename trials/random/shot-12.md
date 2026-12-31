# Shot 12 · 334.1274, +64.8894 · Pan-STARRS or Legacy Survey pictures · what is too regular

> **Working notes, not checked by an astronomer.** The page corrected some of them; if they differ, the page counts.

## 1. Plan (saved before the first download)
**Question.** Is there something within 0.2 degrees of this place that looks laid out: equal distances, equal brightness, straight rows, repeating patterns?

**Data.** Pan-STARRS DR1 stacked pictures from MAST (`ps1images.stsci.edu`, filters g, i, y), a square of 0.4 x 0.4 degrees in four tiles at 0.5 arcseconds per picture point; the red, green and blue channel are y, i, g. The Pan-STARRS DR1 mean catalogue (VizieR II/349), same circle. The Legacy Survey is not expected so near the Milky Way; one question to its viewer will show it.

**Steps.**
1. By eye: the four tiles at full size, each cut into quarters, so 16 pieces.
2. By program: stars with i 14 to 19 in the circle, at least 3 measurements in i. All rows of five or more stars on a straight line with equal steps (each star within 1.0 arcsecond of its ideal place, steps 5 to 60 arcseconds). The same count is made for 200 made-up fields (same star density on a scale of 3 arcminutes, places shaken by up to 20 arcseconds, seed 12), so that we know what chance gives. Second count: rows of four whose brightness agrees within 0.15 mag.
3. By program: the most regular ring or square is not searched by number, only by eye. The Fourier picture of the i tile shows repeating patterns; peaks at the known steps of the camera are noted as such.
4. 30 objects by chance (seed 12), each in a small picture of 30 arcseconds, beside the 20 most regular rows.

**What counts as odd.** A row, ring or pattern that is seen in the picture itself, not only in the list, and that chance gives in fewer than 1 of 20 made-up fields; or a pattern in the picture that is not a known mark of a bright star or of the camera. At most three.

**Expected by chance.** Thousands of stars make many short rows. A row of five by itself means nothing.

Raw check: the single filters g, r, i, z, y one by one. Second archive: DSS2 or 2MASS pictures, and Gaia DR4 distances (stars at different distances are not a group).
Programs in `data/random/s12/`, questions in `data/random/s12/queries.csv`.

### Changes to the plan, with time and reason
- 22:47. The four MAST tiles are turned a little and leave gaps between them (seen in shot 11). Looked at instead: one picture of the whole field from CDS hips2fits, same Pan-STARRS DR1 stacks, colours i, r, g, 2880 x 2880 points of 0.5 arcseconds. The catalogue came from MAST, because VizieR gave 404 twice. The Legacy Survey was not asked, since Pan-STARRS was there.
- 22:51. The search for rows of five or more gave none, so there was nothing to look at. Added: rows of four of any brightness (`a2_rows.py`, same 200 shaken fields, same seed), only to have pictures.
- 22:53. For the repeating pattern the step was measured in all three colours (`c_odd.py`).

## 2. First look (30 December 2026, 22:55, before any check)
**How much.** 8,772 entries in the list, 2,829 stars used for rows. Looked at by eye: the whole field in 16 pieces, 10 rows, 30 objects by chance, 1 Fourier picture and 3 close-ups. Tried: 5 kinds of rows, then 2 more, against 200 shaken fields each.

**Rows.** Five in a row with equal steps: 0 found; shaken fields give 0 to 2 (middle 0). Four in a row: 10 found; shaken fields give 3 to 27 (middle 12), 74% of them as many or more. Four of equal brightness: 0. So the stars are not more regular than chance.

**The general picture.** A normal field near the Milky Way. Seen and put aside as known marks: straight green lines and purple blocks at right angles beside a bright star at 334.36, +64.72; dark holes in bright stars; faint coloured stripes; a few short single-colour streaks (one picture of a moving thing or a scratch). The 30 by chance: all plain stars, one lost in the glare of a bright star.

**Odd things** (`odd.png`, `fourier.png`, `pattern_map.png`)
1. **A fine grid over the whole picture.** Invisible to the eye, but clear in the Fourier picture: two waves with steps of 2.043 and 2.045 arcseconds, almost at right angles to each other, 12 and 7 times stronger than their surroundings, and finer ones at 1.415 and 1.151 arcseconds (25 times). The same steps in all three colours. Spread over the whole field, not at one place. Error of the step: about 0.003 arcseconds (one Fourier cell). Measured on 1 picture in 3 colours.
2. **A straight needle.** 334.01163, +64.84191. An orange, perfectly straight, thin streak with pointed ends, about 17 x 4 arcseconds (at a quarter of the peak; error about 1 arcsecond), direction 148 degrees from north through east. The only stretched object among all in the field, and seen in g, r, i, z and y (i 19.4, 18 measurements in i; error of the brightness not useful for a long shape).

Not chosen: a chain of four touching stars at 333.738, +64.917 (different brightness and colour).

## 3. Checks (30 December 2026, 23:05, after the first look was saved)
Programs: `d_checks.py`, `f_hipsfits.py`, `lists2.py` and `g_links.py` (the last two in s11). `e_fits.py` failed: MAST gave no FITS cutouts today (three times "FITS file not found").

1. **The fine grid: made by the machines, not by the sky. The 2.04 arcsecond part: likely; the finer part: likely.** The step of 2.04 arcseconds is only in the coloured JPEG version at CDS. It is missing in the measured numbers of the same survey at the same place (FITS, i and g), in the MAST pictures and in the DSS2 plates: so it comes from making or squeezing the coloured picture. The finer steps (1.15 and 1.42 arcseconds) are also in the measured numbers, at CDS and (1.41) at MAST, and stronger in g (46 times) than in i (12 times). They are missing in the DSS2 plates. A real pattern on the sky would be there too, so the camera or the adding of its pictures makes them. Which part of the camera does it was not found out.
2. **The needle: a galaxy seen from its edge. Proven.** It is in four archives with different telescopes: DSS2 (old plates), 2MASS, AllWISE and Pan-STARRS, at the same place and in the same direction. 2MASS lists it as an extended object: 2MASX J22160268+6450307, K 12.90, width to length 0.32, direction -30 degrees (the same as our 148 within 2 degrees). Orange, because the dust of our Milky Way lies in front.

**Was it in a public list?** 1: nobody lists it, as far as we looked (only our own pictures; papers about the camera were not searched: **not checked**). 2: yes, in the 2MASS list of extended objects. SIMBAD (Harvard mirror) within 12 arcseconds: none found. VSX: none. SkyDex copy: none. NED: failed three times, **not checked**. VizieR mirror: empty answer, **not checked**. Gaia DR3: failed three times, **not checked**.

**Result: 2 odd things, 1 likely, 1 proven, 0 unexplained.**

**New camera effect, for the list:** Pan-STARRS stacks carry a very weak fine grid (steps about 1.15 and 1.42 arcseconds), strongest in g; the CDS colour version adds one of 2.04 arcseconds. Only a Fourier picture shows them. Whoever searches for regular patterns must know them.

**Links to the originals** (each opened once)
- Needle: https://ps1images.stsci.edu/cgi-bin/ps1cutouts?pos=334.01163+%2B64.84191&filter=color
- Whole field: https://alasky.cds.unistra.fr/hips-image-services/hips2fits?hips=CDS/P/PanSTARRS/DR1/color-i-r-g&width=2880&height=2880&projection=TAN&coordsys=icrs&format=jpg&ra=334.1274&dec=64.8894&fov=0.4

**Added 30 December 2026, 23:32.** The failure at NED was my own mistake (the question named a column that NED does not have). Asked again rightly (`h_ned.py` in s15): NED lists the needle as 2MASX J22160268+6450307, redshift 0.0452. So its distance is known too: a galaxy.
