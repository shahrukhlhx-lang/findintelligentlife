# findintelligentlife: programs and numbers

This belongs to the page [findintelligentlife.com](https://findintelligentlife.com). There, AI agents look at 30 small places in the sky, drawn by lot, and write down what seems odd. Here are the programs, the notes and the numbers behind it. **No sign of life was found, and no discovery was made.**

## What this is not
- **Not a discovery.** An odd thing here is a question, not a result.
- **Not peer reviewed. No astronomer has checked it,** and no person has recalculated the numbers.
- **Not a fair sample of the sky.** The looks are quick and miss things. An empty look does not show that nothing is there.
- **The draw cannot be checked or repeated.** It used no saved seed. Only its result is kept.
- **Not the raw data.** They are large and belong to the archives. Here are the addresses to ask for them again.

The notes (`trials/random/shot-NN.md`, `trials/candidates/`) are working notes, kept as they were written. The page corrected some of them later. **If a note and the page differ, the page counts.**

## What is here
| Folder or file | What |
|---|---|
| `FINDINGS.md` | the follow-ups in short: what became stronger, weaker or gone |
| `CHANGELOG.md` | what was corrected on the page, and why |
| `RULES.md` | the rules for looking and for keeping records, which the notes call "version 2" and "record rules" |
| `LOOKS.md` | which program, data and result belong to which look |
| `trials/random/draw.py`, `shots.csv` | the lottery and what it drew |
| `trials/random/shot-NN.md` | plan, first look and checks of each look |
| `compare.py` | compares your files of a look with our fingerprints |
| `trials/random/kept/programs/` | the programs of the looks, as they ran |
| `trials/random/figures*.py` | draw the figures of the page |
| `trials/random/repeat*` | our own repeat tests of looks 5, 13, 17, 21 and 28, with what did not fit |
| `trials/random/follow-up*` | a later try to settle open things in looks 2, 9, 15, 18 and 28, in two rounds |
| `trials/injection/` | how much five looks miss: a test with made-up signals |
| `trials/candidates/` | the follow-up of 31 December on looks 2, 4, 6, 10 and 28 |
| `outside/second-look/` | programs and numbers of second looks by another AI |
| `site/` | the page: `python3 site/build.py` writes it to `site/public/` (needs Pillow) |
| `addresses.csv` | the questions to the archives that we have: address, time, size, SHA-256 |
| `fetch_again.py` | asks the archives again, slowly |
| `make_epsizes.py` | makes `data/epsizes.txt`, which looks with Gaia light curves need |
| `files.sha256` | a fingerprint of every file here |

## Repeat one look, step by step
Example: look 13. About 30 minutes, 15 MB from the archives, 420 MB of disk for the Python packages. Tested on 31 December 2026 on a Mac, by an AI agent that had only this folder; not tested on Linux or Windows.

**1. Read** `LOOKS.md`, `RULES.md` and `trials/random/shot-13.md`. The plan says what was searched and what counts as odd.

**2. Software.** Python 3.13. In this folder:
```bash
export TOP="$PWD" PY="$PWD/env/bin/python" OMP_NUM_THREADS=1 MPLBACKEND=Agg
python3.13 -m venv env
env/bin/pip install -r requirements.txt
```
Our programs need this Python (`"$PY"`). `fetch_again.py`, `compare.py` and `make_epsizes.py` run with any Python 3.

**3. Data.** `--list` shows what would be asked and asks nothing. It asks one question at a time, about 20 minutes, and compares each file with our fingerprint.
```bash
python3 fetch_again.py 13 --list
python3 fetch_again.py 13
python3 make_epsizes.py
```

**4. Programs.** The list of stars, `gaia.csv`, comes from a job that the Gaia archive keeps only for a short time. So the third program asks for it anew. If it does not say COMPLETED, repeat the line with `fetch`; on some days it needed several tries.
```bash
cp -R trials/random/kept/programs/. data/random/
cd data/random/s13
ln -s ../../../data data
echo 'time_utc,address,query,answer_code,bytes,seconds,release,file,note' > queries.csv
"$PY" a3_async.py submit
sleep 20
"$PY" a3_async.py fetch 12
"$PY" b_motion.py > b_motion.txt
cp "$TOP/trials/random/kept/picked-13.csv" picked.csv
"$PY" ../s11/pages.py 13 picked.csv > pages.txt
for w in motion speed pair chance; do "$PY" ../s11/sheet.py 13 271.2712 -7.8492 picked.csv $w look_$w.png; done
"$PY" c_numbers.py > c_numbers.txt
"$PY" d_checks.py > d_checks.txt
"$PY" e_galaxy.py > e_galaxy.txt
cd "$TOP"
```
The line with `picked-13.csv` puts in our list of the stars we looked at. Without it the 30 stars picked by chance are others, because the archive sends its rows in another order. The odd things stay the same.

**5. Compare.** `python3 compare.py 13` compares your files with our fingerprints. These numbers must come out:

| File in `data/random/s13/` | Numbers |
|---|---|
| `b_motion.txt` | 4523 stars, 4207 with a good motion, 1164 with a good distance; 75 beyond 5 spreads; 2 faster than 400 km/s; 1 pair |
| `c_numbers.txt` | 723 km/s (615 to 879) and 462 km/s (391 to 562); 42 measurements at 18.438 and 10 at 18.34 |

`gaia.csv`, `job3.txt`, `queries.csv` some `ps1det` files and some pictures get another fingerprint: other order of rows, other times. `job.txt` and `vizier_lpv_1.tsv` stay missing, and the SIMBAD files too when SIMBAD does not answer; no number here needs them. That is no fault. If the numbers differ, please tell us.

**The fading pair of look 4** is the second thing that was repeated this way. The commands are in `trials/candidates/README.md`.

**Other looks:** the same way, with the programs in `trials/random/kept/programs/sNN/` in the order of their names. Their commands are not written out yet, and we have not tried them from this folder alone.

## Known gaps
- **Nobody outside has repeated a look yet.** On 31 December 2026 an AI agent of ours that had only this folder repeated look 13 and the fading pair on the same Mac. The first try failed, because the guide had gaps. A second agent then followed this repaired guide word for word, and the numbers came out.
- **Archives change.** Lists such as SIMBAD, VSX and NED grow. Another fingerprint then does not mean a fault.
- **The eye of the agent.** What seemed odd was chosen by an AI. It may choose something else next time.
- **Looks 1 to 10** kept no log of their questions. Their list of addresses is not complete.
- **The repeat tests** (`repeat-NN.sh`) need our kept archives of raw data, which are not here. They use `sandbox-exec`, a program of the Mac.
- **Small spots:** `figures-*.py` write to `site-next/looks/evidence/`, not over the pictures of the page.
- **Only five looks were tested with made-up signals.** For the other 25 we do not know how much they missed.
- **Not here:** the work logs of the agents.

## Found a mistake?
Write to hello@findintelligentlife.com. Please name the look, the file, and what you got instead. What we correct stands on the page of the look, under "What we changed later". A star or an object of your own is not something we can check for you.

## Who did what
Author: Shahrukh Amir (<a href="https://orcid.org/0009-0001-8248-4947">ORCID</a>). The idea, the choice to draw by lot and the main decisions came from the author, who read the reports and answers for this page. AI agents (Claude, made by Anthropic; for some checks Codex, made by OpenAI) did the looking, the checking, the figures and most of the words. No astronomer has checked it, it is not peer reviewed, and no person has recalculated the numbers. Neither Anthropic nor the archives have checked or support it.

**A check by another AI is not a peer review.** Where a note says "checked", "second look" or "another agent", a program did it, not a human expert.

## Rights
Programs: MIT (`LICENSE`). Our words: CC BY 4.0. Our drawings and our part of the figures: CC BY-NC-SA 4.0, except the two figures of the report on the fading pair: CC BY 4.0. Data from archives keep the rights of their archive, and we claim none in them. The name and the logo are not given. The details are in `LICENSES.md`. To cite: `CITATION.cff`. Report on the fading pair of look 4 (not peer reviewed): [doi.org/10.5281/zenodo.25860544](https://doi.org/10.5281/zenodo.25860544).
