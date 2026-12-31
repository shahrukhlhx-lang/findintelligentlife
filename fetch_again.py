#!/usr/bin/env python3
"""Asks the archives again for the data of a look, slowly, and compares each answer with our fingerprint.

    python3 fetch_again.py 13 --list        shows what would be asked, asks nothing
    python3 fetch_again.py 13               fetches it, at most 200 MB (--max-mb)
    python3 fetch_again.py 13 --only ned    only lines with these letters in the address or file name
    python3 fetch_again.py follow-up        a part instead of a look (figures: 21-25; also follow-up2, fading-pair, blue-star, red-stars, slow-stars)

One question at a time, 5 seconds between two (--pause, never below 3). After two refusals it leaves that archive alone and goes on with the others: then wait some hours.
Files that are there already are not asked for again and not overwritten. Nothing about you is sent, only the question. Needs only Python 3."""
import argparse, csv, hashlib, pathlib, sys, time, urllib.error, urllib.request
csv.field_size_limit(10 ** 9)
a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
a.add_argument('look'); a.add_argument('--list', action='store_true'); a.add_argument('--only', default=''); a.add_argument('--max-mb', type=float, default=200); a.add_argument('--pause', type=float, default=5)
a = a.parse_args(); here = pathlib.Path(__file__).resolve().parent
R = [r for r in csv.DictReader((here / 'addresses.csv').open(newline='')) if a.look in (r['look'], r['part']) and r['save_as'] and r['can_be_asked_again'] == 'yes' and a.only in r['address'] + r['save_as']]
R = list({r['save_as']: r for r in R}.values())   # the same file asked twice: the last answer is the one kept
gone = sorted({r['save_as'] for r in csv.DictReader((here / 'addresses.csv').open(newline='')) if a.look in (r['look'], r['part']) and r['save_as'] and r['can_be_asked_again'] != 'yes' and int(r['bytes'] or 0)} - {r['save_as'] for r in R})
for n in gone if not a.only else []: print('NOT FETCHED by this program, the programs of the look ask for it themselves (see README.md):', n)
if not R: print('No question with a file name is kept for this. Looks 1 to 10 kept no log; their addresses stand in addresses.csv under 01-05 and 06-10, and in the programs.')
print(len(R), 'files, about %.1f MB' % (sum(int(r['bytes'] or 0) for r in R) / 1e6))
if a.list:
    for r in R: print(r['method'], r['bytes'], r['save_as'], r['address'])
    sys.exit()
no = {}; skipped = same = other = 0; got = 0; last = 0
for r in R:
    f = (here / r['save_as']).resolve()
    if not f.is_relative_to(here / 'data'): sys.exit('refused: a file outside data/: ' + r['save_as'])
    if f.exists(): print('there already ', r['save_as']); continue
    if got + int(r['bytes'] or 0) > a.max_mb * 1e6: sys.exit('stopped: more than --max-mb')
    host = urllib.request.urlparse(r['address']).hostname
    if no.get(host, 0) >= 2: skipped += 1; print('left out, the archive refused twice', r['save_as']); continue
    time.sleep(max(0, last + max(3, a.pause) - time.time()))
    q = r['query']; post = r['method'] == 'POST'; url = r['address'] + ('' if post or not q else ('&' if '?' in r['address'] else '?') + q)
    head = {'User-Agent': 'python-urllib'} | ({'Range': 'bytes=' + r['range']} if r['range'] else {})
    try:
        with urllib.request.urlopen(urllib.request.Request(url, data=q.encode() if post else None, headers=head), timeout=180) as x: b = x.read(int(a.max_mb * 1e6 - got) + 1)
    except urllib.error.HTTPError as e:
        last = time.time(); print('no answer', e.code, r['save_as'])
        if e.code in (401, 403, 408, 429) or e.code >= 500: no[host] = no.get(host, 0) + 1
    except OSError as e: last = time.time(); print('no answer', e, r['save_as']); no[host] = no.get(host, 0) + 1
    else:
        last = time.time(); got += len(b)
        if got > a.max_mb * 1e6: sys.exit('stopped: more than --max-mb')
        f.parent.mkdir(parents=True, exist_ok=True); f.write_bytes(b); h = hashlib.sha256(b).hexdigest()
        if h == r['sha256']: same += 1; print('same          ', r['save_as'])
        else: other += 1; print('no fingerprint' if not r['sha256'] else 'DIFFERENT     ', r['save_as'], f'{len(b)} bytes, then {r["bytes"]}')
print(f'same {same}, different or without fingerprint {other}, refused {sum(no.values())}, left out {skipped}, {got / 1e6:.1f} MB')
if skipped or no: print('For what is missing: wait some hours and start it again. What is there is not asked for twice.')
