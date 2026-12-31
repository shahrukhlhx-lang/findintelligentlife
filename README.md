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
| `trials/random/kept/programs/` | the programs of the looks, as they ran |
| `trials/random/figures*.py` | draw the figures of the page |
| `trials/random/repeat*` | our own repeat tests of looks 5, 13, 17, 21 and 28, with what did not fit |
| `trials/random/follow-up*` | a later try to settle open things in looks 2, 9, 15, 18 and 28, in two rounds |
| `trials/injection/` | how much five looks miss: a test with made-up signals |
| `trials/candidates/` | the follow-up of 31 December on looks 4, 10 and 28 |
| `outside/second-look/` | programs and numbers of second looks by another AI |
| `site/` | the page: `python3 site/build.py` writes it to `site/public/` (needs Pillow) |
| `addresses.csv` | the questions to the archives that we have: address, time, size, SHA-256 |
| `fetch_again.py` | asks the archives again, slowly |
| `make_epsizes.py` | makes `data/epsizes.txt`, which looks with Gaia light curves need |
| `files.sha256` | a fingerprint of every file here |

## Repeat one look, step by step
Example: look 13. Work in this folder. The programs were run on a Mac.
1. **Software.** Python 3.13. `python3 -m venv env`, then `env/bin/pip install -r requirements.txt`.
2. **Read** `LOOKS.md`, `RULES.md` and `trials/random/shot-13.md`. The plan says what was searched and what counts as odd.
3. **Data.** `python3 fetch_again.py 13 --list` shows what would be asked. `python3 fetch_again.py 13` fetches it to `data/random/s13/` and compares each file with our fingerprint. It asks one question at a time and stops when an archive refuses twice.
4. **List of file sizes.** `python3 make_epsizes.py` writes `data/epsizes.txt`.
5. **Programs.** `cp -R trials/random/kept/programs/. data/random/`, then run those of the look in the order of their names: a, b, c. Some want to be started in this folder, some in their own; `trials/random/repeat-13.sh` shows how we did it.
6. **Compare.** Your files against `trials/random/kept/files-11-15.csv`, your numbers against the note and the page.

## Known gaps
- **Nobody has repeated a look with only this folder, on another computer.** We ran some of the programs from it on our own.
- **Archives change.** Lists such as SIMBAD, VSX and NED grow. Another fingerprint then does not mean a fault.
- **The eye of the agent.** What seemed odd was chosen by an AI. It may choose something else next time.
- **Looks 1 to 10** kept no log of their questions. Their list of addresses is not complete.
- **The repeat tests** (`repeat-NN.sh`) need our kept archives of raw data, which are not here. They use `sandbox-exec`, a program of the Mac.
- **Small spots:** `figures-*.py` write to `site-next/looks/evidence/`, not over the pictures of the page.
- **Only five looks were tested with made-up signals.** For the other 25 we do not know how much they missed.
- **Not here:** the work logs of the agents, and the newest notes on looks 2 and 6, because they are still being checked.

## Found a mistake?
Write to hello@findintelligentlife.com. Please name the look, the file, and what you got instead. What we correct stands on the page of the look, under "What we changed later". A star or an object of your own is not something we can check for you.

## Who did what
Author: Shahrukh Amir. The idea, the choice to draw by lot and the main decisions came from the author, who read the reports and answers for this page. AI agents (Claude, made by Anthropic; for some checks Codex, made by OpenAI) did the looking, the checking, the figures and most of the words. No astronomer has checked it, it is not peer reviewed, and no person has recalculated the numbers. Neither Anthropic nor the archives have checked or support it.

**A check by another AI is not a peer review.** Where a note says "checked", "second look" or "another agent", a program did it, not a human expert.

## Rights
Programs: MIT (`LICENSE`). Our words: CC BY 4.0. Our drawings and our part of the figures: CC BY-NC-SA 4.0. Data from archives keep the rights of their archive, and we claim none in them. The name and the logo are not given. The details are in `LICENSES.md`. To cite: `CITATION.cff`.
