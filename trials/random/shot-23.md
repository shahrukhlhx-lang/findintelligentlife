# Shot 23 · drawn: Hubble or Euclid pictures, taken: Gaia DR4 light curves · two archives that contradict each other about the same object

> **Working notes, not checked by an astronomer.** The page corrected some of them; if they differ, the page counts.

Place: 285.9258, -12.3291, circle of 0.2 degrees. Looking rules version 2 and the record rules.

## Plan (written 2026-12-30 20:49 UTC, before the first data download)
**Change of data, by the rule of the lottery:** within 30 arcminutes MAST has no Hubble, Webb or Euclid *picture*, only six Hubble spectrograph exposures of comet Hale-Bopp, all more than 17 arcminutes away; IRSA has no Euclid data here. "Hubble or Euclid" is the last kind on the list, so the next one is the first: Gaia DR4 light curves.

**Smaller than the circle, because of the download limit:** this is a crowded field near the Milky Way. The circle lies in seven pieces of the DR4 files, about 155 MB for the G light alone. I take the two pieces with the most of the circle: 411 of its 677 sky pixels (61%), 53 MB. Chosen by size only, before any light curve was seen.

- **Question:** about which star here do Gaia and ZTF (Palomar) say different things?
- **Data:** Gaia DR4 G light curves (file store, region 710202, files 005 and 006, first piece each); positions, colours and RUWE from Gaia DR3 (IRSA table gaia_dr3_source; ids are the same objects); ZTF object list DR24 (IRSA table ztf_objects_dr24) in g and r.
- **Thrown out (rules version 2):** RUWE above 1.4, neighbour within 0.5 arcseconds, rhythms of 31.4, 15.6 and 8.14 days. Also needed: 15 or more G measurements; ZTF object within 1.5 arcseconds with 30 or more good measurements.
- **Four kinds of contradiction, each for every star:**
  a. ZTF says it changes, Gaia says it is quiet. "Changes" = scatter 3 times the middle scatter of stars of the same brightness (half magnitude steps); "quiet" = below 1.3 times.
  b. The other way round.
  c. The brightness does not fit: ZTF r against the r worked out from Gaia G and BP-RP (straight fit through the stars of this field): more than 0.5 magnitudes and more than 6 times the usual scatter.
  d. Gaia G brighter than 18.5 and no ZTF object within 1.5 arcseconds.
- **What I look at with my eyes:** 30 stars drawn by seed 23 (Gaia light curve), the 6 most extreme of a, b and c, with Gaia light curve and picture (Pan-STARRS), and up to 6 of d.
- **What counts as odd:** passes a to d, is still there in the single measurements of both archives, and no neighbour within 4 arcseconds that could mix into ZTF's wider image.
- **Second (here third) archive:** Pan-STARRS, ATLAS or ASAS-SN as fits. Then the lists.

## First look (written 2026-12-30 20:58 UTC, before any check)
- **Numbers:** 34,487 stars in the circle, light curves fetched for 21,948; thrown out 5,090 (RUWE above 1.4 or missing), 1 (neighbour), 8 (fewer than 15 measurements); **16,849 used**, 14,165 of them with a ZTF object in r. No clock was searched, so nothing was thrown out for rhythms.
- **Tried:** four kinds of contradiction for each star. Passed: a 122, b 210, c 198, d 98. Without a Gaia neighbour within 4 arcseconds: a 30, b 57, c 17, d 9.
- **Really looked at:** 54 Gaia light curves (30 random, 24 picked), 18 Pan-STARRS pictures, 1 overview, in 4 picture files.
- **By eye, kinds a and c mostly sit 5 to 14 arcseconds from a very bright star** (seen in 9 of 12 pictures). Kind d: three stars of magnitude 10, too bright for ZTF, and three stars 4 arcseconds from another. No odd thing chosen from these.
- **Odd thing 1: a star that all but vanishes, twice.** 285.85766, -12.30062, G 18.17, Gaia 4198645099569044096. 67 measurements; two have only 8.0 +- 2.3% and 6.6 +- 2.1% of the usual light (DR4 days 1753.85 and 2129.40), the others stay within 9%. ZTF says it is steady (scatter 0.047 magnitudes in 877 measurements, 0.9 times the usual).
- **Odd thing 2: a star that is half as bright again in some weeks and not in others.** 286.09977, -12.35416, G 18.85, Gaia 4198641732320470016. 72 measurements: 1.46 to 1.55 times the usual light at days 3059, 3157 and 3244 (errors 0.01 to 0.06), between them back near 1.0. ZTF: steady (0.052 magnitudes, 1054 measurements), but 0.56 magnitudes brighter than Gaia lets expect.
- **Odd thing 3: two stars 15 arcminutes apart that jump in the same two days.** 286.08113, -12.27083 (G 17.92) is 1.19 to 1.22 times brighter in 7 measurements of days 3249.1 to 3249.9; 285.84102, -12.32153 (G 17.44) is 1.12 to 1.14 times brighter in 8 measurements of days 3248.6 to 3249.7. Five days earlier both were normal. ZTF: both steady.
- **Seen on the way** (h_common.py, 6,136 stars brighter than 19): only 11 passages with less than 20% of the light, in 10 stars; two pairs of them at the very same moment (days 2129.398 and 3009.149).
- Programs: c_get.py, f_look.py (f_look.txt), g_detail.py (g_detail.txt), h_common.py (h_common.txt). Seed 23.

## After the look (written 2026-12-30 21:03 UTC)
**Correction:** by my count with a program (j_bright.py) 10 of the 12 pictures of kinds a and c hold a star brighter than magnitude 14 within 15 arcseconds, not 9. The two jumping stars are 14.4 arcminutes apart (above rounded to 15). The bright stars explain a and c: ZTF's wider image is disturbed by the bright star. Among all stars here only 6.5% have one so near.

**1, the vanishing star: a lost or wrongly assigned passage of Gaia. Likely.**
- At day 2129.398, when it was "gone", another star 6.7 arcminutes away (285.96993, -12.32456) was "gone" too, at the same moment to a thousandth of a day. A second pair does the same at day 3009.149. Two stars do not go out together; a camera or its book-keeping can lose both.
- Among 6,136 stars there are 11 such passages. A single star with two is not strange enough to need more.
- *Second archive:* ZTF, 853 points in r and 243 in g, from 2018 on: never below half its light. The two dips were in 2014 and 2015, before ZTF, so ZTF cannot test those very moments. SIMBAD (Harvard copy), VSX, SkyDex: nothing. NED: only the star 2MASS J19032582-1218013.

**2, the star that is half as bright again: most likely two stars very close together. Likely.**
- *Second archive:* ZTF was looking on days 3059 and 3157 and saw nothing (0.99 and 0.87 of its middle). So the star itself did not brighten.
- *Boring reason:* a companion closer than about 2 arcseconds which the Gaia list does not have. ZTF always sees both and measures 1.67 times what Gaia usually sees; Gaia sees both only when it scans along the pair, and then measures 1.52 (middle of its high values).
- *Test of this idea, made afterwards:* among 57 lone stars of kind b, those where ZTF sees more light than Gaia are also those with the highest upper Gaia level (rank correlation 0.51; 0 of 10,000 shuffles as high). No picture here is sharp enough to show the companion: not proven.
- SIMBAD, VSX, NED, SkyDex: nothing at the place.

**3, two stars that jump on the same two days: the same reason. Likely.**
- ZTF sees 1.21 and 1.17 times the usual Gaia light; Gaia's jumps are 1.20 and 1.13. In those two days Gaia crossed the field again and again in nearly the same direction. (That direction itself I did not look up.) ZTF has no point within 2 days of the jump.
- SIMBAD, VSX, SkyDex: nothing. NED: only their infrared names (WISEA J190419.49-121613.3, WISEA J190321.89-121917.3).

**Not checked:** VizieR (no answer), GitHub, ATLAS and ASAS-SN (planned as a third archive, left out because ZTF settled it).
**Not planned but done:** h_common.py (how many vanish, and when), k_pair.py (the companion test).
**New camera effects:** (1) single Gaia passages with 3 to 15% of the light, sometimes in two stars at the same moment; (2) in crowded fields Gaia light jumps by a fixed step when a hidden neighbour falls into the scan; (3) ZTF scatter near stars brighter than magnitude 14.
Links: ZTF https://irsa.ipac.caltech.edu/cgi-bin/ZTF/nph_light_curves?POS=CIRCLE%20286.09977%20-12.35416%200.0003&BANDNAME=r&FORMAT=CSV&BAD_CATFLAGS_MASK=32768 (opened; same form for the others); Pan-STARRS https://ps1images.stsci.edu/cgi-bin/ps1cutouts?pos=286.09977+-12.35416&filter=color (the picture itself was opened through fitscut on the same server). Raw blocks: data/random/s23/raw/blocks, SHA-256 in blocks.sha256.

**Result: three odd things, all likely Gaia effects (a lost passage, hidden close neighbours). None was in a public list as odd. Nothing unexplained.**
