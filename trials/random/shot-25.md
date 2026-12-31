# Shot 25 · Pan-STARRS or Legacy Survey pictures · two archives that contradict each other about the same object

> **Working notes, not checked by an astronomer.** The page corrected some of them; if they differ, the page counts.

Place: 161.0882, -30.9389, circle of 0.2 degrees. Looking rules version 2 and the record rules.

## Plan (written 2026-12-30 21:28 UTC, before the first full picture)
So far: one tiny overview picture (180 by 180 pixels) to see that the Legacy Survey covers the place (it does; Pan-STARRS ends at -30 degrees), and three rows of its catalogue to see that the server answers.

**Only about 2.3 MB of my 250 MB are left**, so the big field is taken as one coarse picture and the fine pictures only for chosen objects.

- **Question:** about which object do the Legacy Survey (camera in Chile, pictures 2013 to 2021) and Gaia DR3 (space, 2014 to 2017) say different things?
- **Data:** Legacy Survey DR10 colour pictures (viewer server), its object list (NOIRLab, ls_dr10.tractor) down to r = 21; Gaia DR3 (IRSA copy).
- **Known weakness:** the Legacy Survey uses Gaia places as a starting point. So the two are not independent about *where* a star is, but they are about how bright it is and whether it is a point.
- **Thrown out:** RUWE above 1.4 or none, Gaia neighbour within 0.5 arcseconds; Legacy objects with a mask flag for a bright star or a saturated pixel (maskbits not 0). No period is searched.
- **Four kinds:**
  a. Gaia star brighter than G 20.5 with no Legacy object within 1.5 arcseconds.
  b. Legacy point (type PSF) with r between 16 and 19.5 and no Gaia object of any quality within 1.5 arcseconds.
  c. Legacy says "extended" (not PSF, half-light radius above 0.5 arcseconds), Gaia says "star" (parallax or motion above 6 sigma).
  d. Brightness: Gaia G against the G worked out from Legacy g, r, z (fit through the points of this field): off by more than 0.4 magnitudes and more than 6 times the usual scatter; both point-like, no other Legacy object within 3 arcseconds.
- **What I look at with my eyes:** the field at 1 arcsecond per pixel, 30 objects drawn by seed 25, the 6 most extreme of each kind.
- **What counts as odd:** passes a to d and the picture agrees that it is not a neighbour, a bright star's halo or a picture fault.
- **Further archive:** NSC DR2 or DECam single pictures, 2MASS, WISE, old plates. Then the lists.

### Plan changed (2026-12-30 21:36 UTC, after Gaia list and field picture arrived, before anything was looked at or compared)
- **Correction:** the "three rows of the catalogue" above were not rows but an error message of 617 bytes that my program took for an answer. The NOIRLab list did not come in five tries (four time limits or errors in two questions; stopped, as ordered, after three per question).
- So the Legacy Survey side is now **the picture itself**: my program finds the points of light in the field picture (1 arcsecond per pixel, JPG, three colours g, r, z) and measures place, light and width. The brightness scale of the picture is taken from the Gaia stars themselves (smooth curve through them, by colour), so only outliers count, not absolute values.
- a stays. b: a round point in the picture as bright as a star of G 16 to 19.5 with no Gaia object of any quality within 2 arcseconds. c: wider than the stars of the same light by more than 6 times the usual scatter, and a Gaia motion or parallax above 6 sigma. d: light off by more than 0.4 magnitudes and 6 times the usual scatter at this brightness, nothing else within 4 arcseconds. Stars whose picture is full (white) in all colours are left out.

## First look (written 2026-12-30 21:41 UTC, before any check)
- **Numbers:** Gaia 1,527 stars in the circle; thrown out 232 (RUWE above 1.4 or none); 1,295 used. The picture has 4,598 points of light in the circle. Usual scatter of brightness 0.12 magnitudes, places agree to 0.23 arcseconds.
- **Tried:** a 1,110 stars, b 1,053 points, c 1,056, d 1,172. Passed: a 28, b 40, c 29, d 37. Not in the plan: a search for marks seen in only one of the three colours (36, of which 11 farther than 60 arcseconds from a very bright star), because my eye saw a green dash in the field picture.
- **Really looked at:** the whole field, 24 picks, 30 random points, 11 one-colour marks, 2 fine pictures with each colour alone; in 6 picture files (one of them a chart of the numbers).
- **By eye, none of the 24 picks is odd.** a: six stars so bright that the picture is burnt out. b: six small galaxies (Gaia does not list many of them). c: stars beside a brighter star or its stripe. d: close pairs which my coarse picture joins, and stars in the glare of the G 6.7 star.
- **Odd thing 1: a blue smudge that exists only in the g light.** 161.0640, -31.0301, 6.2 arcseconds long, 2.8 wide, lying nearly east to west; 12 times the noise in g, nothing in r and z. It looks like two or three short strokes side by side. No Gaia object within 20 arcseconds.
- **Odd thing 2: a green line, thin as a needle, only in the r light.** 160.9384, -30.9622 (middle of its brightest part), numbers in f_line.txt. Thinner than any star in the picture. Found by eye, not by the program.
- Programs: b_get.py, c_look.py (c_look.txt), d_cut.py, e_colour.py (e_colour.txt), f_two.py, f_line.py. Seed 25.

## After the look (written 2026-12-30 21:57 UTC)
Both marks are in **one single exposure each** and in no other. The Legacy Survey viewer shows every exposure alone (pic_single.png).
**1, the blue smudge: likely a cosmic ray, a particle that hit the camera chip.**
- It is in exposure g 614870 (31 January 2017, 06:58 UTC, 90 seconds): two sharp strokes that meet in a point, like a V, together 6.3 arcseconds long and at most 3 pixels thick. The r exposure 2 minutes later (614871) shows nothing there, and neither do the three others that cover the place.
- A moving body would leave one straight stroke, not a V. JPL's list has no known minor planet within about an arcminute at any of the five times. The camera's own fault map did not mark it, so the survey let it through.
**2, the green line: likely a cosmic ray too.**
- Exposure r 627871 (9 March 2017, 08:57 UTC, 100 seconds): a straight thin line that runs out of the small picture, with one brighter knot. In the colour picture it is 7.5 arcseconds long and 0.66 wide at half height, a star there 1.57. Light that came through the telescope cannot be sharper than a star; so it did not come from the sky. The three other exposures show nothing. JPL: no known minor planet.
- *Second archive:* none has a picture of the same minutes. Gaia has no star at either place; SIMBAD (Harvard copy), NED, VSX: nothing within 8 arcseconds; SkyDex offline copy nothing within 0.5 degrees. VizieR **not checked** (no answer), GitHub not asked. NSC, 2MASS, WISE and old plates, planned as further archives, were not asked: the single exposures settled it, and my download limit was used up.
- **Already public:** not in a list that I could open. The pictures are public.
- **Method effect for the list:** the Legacy Survey rejects cosmic rays by comparing exposures. With one good exposure per colour at a place it cannot, and the ray stays, in one pure colour. Also: small round galaxies without a Gaia entry, and burnt-out bright stars, are the first things "Legacy against Gaia" finds.
- Links (opened): https://www.legacysurvey.org/viewer/exposures/?ra=161.0640&dec=-31.0301&layer=ls-dr10 and https://www.legacysurvey.org/viewer/exposures/?ra=160.9384&dec=-30.9622&layer=ls-dr10
- Programs: g_exp.py, h_single.py (h_single.txt), i_shape.py (i_shape.txt), lists.py (lists.txt).

**Result: two odd marks, each in one single exposure, both likely cosmic rays in the camera. Gaia and the Legacy Survey do not contradict each other about any object I looked at.**

**Small correction:** the NOIRLab tries were three time limits and two error messages (five in all), not "four".
