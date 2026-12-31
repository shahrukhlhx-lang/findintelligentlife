# Shot 20

> **Working notes, not checked by an astronomer.** The page corrected some of them; if they differ, the page counts.

RA 133.2220, Dec -55.1530 (J2000). Drawn data: Pan-STARRS or Legacy Survey pictures. Drawn way: "the strangest shape or pattern".

## 1. Plan (saved 2026-12-30 20:40 UTC, before any download)

**Question.** Within 0.2 degrees, what in the pictures has a shape or a pattern that nothing around it has?

**Data.** Pan-STARRS does not see this far south (its limit is about -30 degrees). First question: does the Legacy Survey (DR10, its newest) have a picture here? If yes, colour pictures of the whole circle. If not, the next kind on the list: radio. VLASS stops at -40, LoTSS is northern, so that means RACS: the pictures (Strasbourg's picture server or SkyView) and the source lists (CASDA; all frequencies). DECaPS2, which the same viewer shows, is another survey; it may serve only as a second archive.

**Selection.** Legacy: the whole circle in tiles of 4 arcminutes at 0.5 arcseconds per pixel, every tile looked at by eye. RACS: every source in the circle, and the picture of the whole circle.

**Numbers and limits.** Legacy: the eye first; then every odd place at full sharpness (0.262 arcseconds). RACS: a source is wide if total / peak is above 1.5 and that is more than 3 errors above 1; long if the axes differ by more than 1.6 after the beam is taken away; sources in a line or a ring: three or more within 2 arcminutes.

**How many.** All tiles or all sources; the 12 strangest at full sharpness; and 30 random places (numpy seed 20) at full sharpness.

**What counts as odd.** A shape that is not a round star, a common galaxy, a star's spikes, a satellite track or an edge of the camera at first sight. At most three.

**Limit on data.** 45 MB for this shot.

**Changes to the plan, 2026-12-30 20:57 UTC.** The Legacy Survey (DR10 and DR9) has no picture here: five test places, all empty. Pan-STARRS stops at about -30 degrees. So the next kind: RACS. Source lists from CASDA (five lists), pictures at 0.9 and 1.4 GHz from the picture server in Strasbourg; the 1.7 GHz picture is not there (400), so only its list was used.

## 2. First look (saved 2026-12-30 20:57 UTC, before any check)

**What was looked at.** All 14 places that any RACS list has in the circle (8 + 13 + 10 + 9 + 7 rows), the whole circle in two pictures, each place and 30 random places (seed 20) at 4 arcminutes in both: 90 pictures (`a4_shapes.py`, `a5_look.py`). **Tried:** width, length, lines and groups, blobs in no list, and the eye. Two blobs in no list have 4.5 and 4.7 times the noise; among some ten thousand beams that is expected by chance, so they do not count.

Nearly everything is a round point as wide as the beam. The low picture has faint upright stripes at the top; they come from the telescope. Two lists give wide sizes to weak sources (below 6 times the noise), where a size means little.

**Odd thing 1. A double: two blobs side by side.** Places 2 and 3, about RA 133.272, Dec -55.088. In the low picture 4.02 and 3.52 mJy (noise 0.21), 24 arcseconds apart, direction 30 degrees; in the mid picture 2.12 and 1.53 mJy (noise 0.14), 23 arcseconds apart, direction 23 degrees (`a6_double.py`). The mid list adds a wide glow of 9.58 mJy, 55 x 33 arcseconds, on top of the two; the same data in the wider beam give 7.31 +- 0.73 mJy for everything, so the glow is doubtful. The high list has only the southern blob. Two measured pictures, five lists.

**Odd thing 2. A wide pale patch.** Place 11, RA 133.42187, Dec -55.23751, only in the low2 list: peak 0.90, total 2.15 +- 0.61 mJy, noise 0.18, 25 x 11 arcseconds without the beam. In the low picture 1.04 mJy (5.0 times the noise), in the mid picture 0.49 mJy (3.6 times). Weak.

Seen, but it is no shape and so does not count: place 5 (133.21349, -55.05413) is brightest at the highest frequency, 3.45 +- 0.52, 2.73 +- 0.31 and 4.24 +- 0.51 mJy at 0.94, 1.37 and 1.66 GHz.

## 3. Checks (added 2026-12-30 20:58 UTC; the first look above stays as it was saved)

**Not checked:** VizieR (404 and a circle of redirects).

1. **The double: proven, likely a known kind, a radio galaxy with two lobes.** Second archive: SUMSS (another telescope, 0.84 GHz) has one source at this place, 9.27 mJy, 8.7 times its noise; its beam is too wide to split it. Such pairs are the two ends of jets from a galaxy far behind; that is the common reading, not a proof. No host galaxy can be picked: the optical picture shows only a crowd of Milky Way stars between the blobs (`b1_second.png`). The glow of 9.58 mJy in the mid list is weak: it exceeds what the wider beam measures for the whole source. Already public in the RACS lists as a source; SIMBAD, VSX, SkyDex: none found; NED has only infrared points there.
   Links: [RACS mid picture](https://alasky.cds.unistra.fr/hips-image-services/hips2fits?hips=CSIRO/P/RACS/mid/I&width=300&height=300&projection=TAN&coordsys=icrs&format=jpg&ra=133.272&dec=-55.0884&fov=0.0667), [SUMSS picture](https://skyview.gsfc.nasa.gov/current/cgi/runquery.pl?Position=133.272,-55.0884&Survey=SUMSS%20843%20MHz&Coordinates=J2000&Return=FITS&Pixels=60&Size=.1667)
2. **The pale patch: likely an ordinary spiral galaxy.** The optical picture (DECaPS2) shows a galaxy seen nearly from the side at that place, lying in the same direction as the patch. SIMBAD: LEDA 411358, a galaxy; NED gives redshift 0.08219 for a source 3 arcseconds away. Gas and young stars in a disc shine weakly in radio. SUMSS is too weak to see it (0.46 mJy, 0.5 times its noise). Already in public lists: yes.
   Link: [optical picture](https://www.legacysurvey.org/viewer/cutout.jpg?ra=133.42187&dec=-55.23751&layer=decaps2&pixscale=0.262&size=300)

**Result: two odd things, none unexplained: a double radio source, likely a far radio galaxy, and the pale radio light of a spiral galaxy seen from the side.**
