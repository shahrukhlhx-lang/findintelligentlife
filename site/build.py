"""Writes public/ from results.json and source/. Run: python3 site/build.py"""
import csv, json, pathlib, re, sys, html as H
sys.dont_write_bytecode = True
import skymap, evidence

# ============================== PLACE FOR THE LOGO ==============================
LOGO = '<svg class="logo" aria-hidden="true" width="54" height="59" viewBox="-8 -18 118 128"><path d="M20 9L41 2L42 47L80 51L63 62L22 56L20 9M22 56L42 47M22 56L19 98M63 62L65 103M80 51L82 90" fill="none" stroke="currentColor" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/><g fill="currentColor"><circle cx="20" cy="9" r="5.6"/><circle cx="22" cy="56" r="5.6"/><circle cx="42" cy="47" r="5.6"/><circle cx="80" cy="51" r="5.6"/><circle cx="63" cy="62" r="5.6"/><circle cx="19" cy="98" r="5.6"/><circle cx="65" cy="103" r="5.6"/><circle cx="82" cy="90" r="5.6"/></g><path d="M41 -16Q43.3 -.3 59 2Q43.3 4.3 41 20Q38.7 4.3 23 2Q38.7 -.3 41 -16Z" fill="#ffd35c"/></svg>'
FAVICON = 'icon.svg'
# ================= PLACE FOR CREDITS AND PRIVACY ===============
# Both stand at the bottom of every page except 404. Plain HTML; empty means nothing is shown.
CREDITS = '<p>Data: from the archives named under each figure, among them Gaia (ESA/Gaia/DPAC), the NASA/IPAC Infrared Science Archive and the Digitized Sky Survey. <a href="how-we-look.html#data">Full credits</a></p>'
# True only while Cloudflare's Web Analytics, bot and challenge features are off.
PRIVACY = '<p><b>Privacy.</b> No cookies, no scripts. Cloudflare, a company in the USA, delivers this page and processes technical data such as your IP address. <a href="how-we-look.html#privacy">{more}</a>.</p>'
# ============= WHO IS RESPONSIBLE, AND WHERE TO WRITE ========
# One setting each. While empty: "the author of findintelligentlife", and no address is shown. Fill CONTACT only when the mailbox exists,
# and add a line about letters to PRIVACY on the same day.
RESPONSIBLE = 'Shahrukh Amir, findintelligentlife'
CONTACT = 'hello@findintelligentlife.com'
PRIVACY = PRIVACY.replace('{more}', 'More, and your rights' if CONTACT else 'More about privacy')   # rights are named there only when there is an address to write to
# ================================================================================

here = pathlib.Path(__file__).resolve().parent
src, out = here / 'source', here / 'public'
r = json.loads((here / 'results.json').read_text())
looks = [x for f in sorted((here / 'looks').glob('[0-9]*.json')) for x in json.loads(f.read_text())]
states = [o['state'] for x in looks for o in x['odd']]
STATES = ('explained', 'not_settled', 'unexplained_in_two_archives')
assert set(states) <= set(STATES), 'unknown state'
assert [x['look'] for x in looks] == list(range(1, len(looks) + 1)), 'looks must be numbered 1, 2, 3 ... without a gap'
assert all(len(x['odd']) <= 3 for x in looks) and len(looks) <= r['looks_planned']
r |= {k: states.count(k) for k in STATES} | dict(looks_done=len(looks), odd_things=len(states))
assert r['unexplained_in_two_archives'] == 0, 'the page says "found nothing": new words are needed before this number changes'

sure = [c['strength'] for m in evidence.METHODS.values() for c in m['checks_on_odd']]
assert len(sure) == len(states) and sure.count('not settled') == r['not_settled'], 'methods.json and looks/ do not fit together'
r |= {k: sure.count(k) for k in ('proven', 'likely', 'weak')}
r['ordinary'] = r['proven'] + r['likely']
WORDS = 'zero one two three four five six seven eight nine ten eleven twelve'.split()
word = lambda n: WORDS[n] if n < len(WORDS) else str(n)
assert r['weak'] > 1 and r['not_settled'] > 1, 'the pages use the plural: change these words'
r |= dict(weak_word=word(r['weak']), not_settled_word=word(r['not_settled']).capitalize())
assert r['ordinary'] + r['weak'] + r['not_settled'] + r['unexplained_in_two_archives'] == r['odd_things'], 'the boxes on the first page do not add up'
# Looks that are finished in our own records, shown here or not. A shot is finished when its file has its checks: "**Result:" since shot 11, before that a heading.
shots = sorted((here.parent / 'trials/random').glob('shot-[0-9]*.md'))
finished = [f for f in shots if re.search(r'^\*\*Result:|^## (After the first look|Second archive|Second source)', f.read_text(), re.M)]
r['looks_finished'] = len(finished)
r['finished_words'] = f"All {r['looks_planned']} looks are done." if len(finished) == r['looks_planned'] else f"At least {len(finished)} of {r['looks_planned']} looks are done."
r['letters'] = ('<p>You can ask what we hold about you, have it corrected or deleted, or object. Write to ' + CONTACT + '. We use your letter only to answer you, and delete it after 12 months at the latest. It reaches us through Cloudflare and lies in a mailbox at Microsoft, also a company in the USA. You can also complain to the data protection authority of your country.</p>') if CONTACT else ''   # must stand there before going live
assert r['looks_finished'] == r['looks_done'], 'the pages say that all finished looks are shown: change these words'
with open(here / 'looks/evidence/look-05/1-rhythms.csv') as f: same = sum(31 < float(q['best_period_days']) < 31.9 for q in csv.DictReader(f))
assert f'One rhythm in {same} Gaia entries' in looks[4]['title'] and looks[4]['odd'][0]['where'][3] == f'and {same - 3} more', 'look 5: the number of stars with the same rhythm does not fit'
with open(here / 'looks/evidence/look-01/3-speeds.csv') as f: v = [(q['which'], float(q['speed_across_the_sky_km_per_s'])) for q in csv.DictReader(f)]
own = next(s for w, s in v if w == 'this star')
assert f'{sum(s > own for _, s in v)} of the {len(v) - 1} other stars' in looks[0]['odd'][2]['what'], 'look 1: the number of faster stars does not fit'

SITE = 'https://findintelligentlife.com'
NAME = LOGO + '<span class="words">find<br>intelligent<br>life</span>'
SHARE = 'Dusk on a hill. People sit around a fire and look up at the stars. Beside them: Is anyone out there? A search. No sign of life so far.'

def page(title, desc, body, path, root='', index=True):
    icon = root + FAVICON if FAVICON else 'data:,'
    meta = (f'<link rel="canonical" href="{SITE}{path}">\n<meta property="og:type" content="website">\n<meta property="og:site_name" content="findintelligentlife">\n'
            f'<meta property="og:title" content="{title}">\n<meta property="og:description" content="{desc}">\n<meta property="og:url" content="{SITE}{path}">\n'
            f'<meta property="og:image" content="{SITE}/share.png">\n<meta property="og:image:width" content="1200">\n<meta property="og:image:height" content="630">\n'
            f'<meta property="og:image:alt" content="{SHARE}">\n<meta name="twitter:card" content="summary_large_image">') if index else '<meta name="robots" content="noindex">'
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} · findintelligentlife</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#070d30">
{meta}
<link rel="icon" href="{icon}">
<link rel="stylesheet" href="{root}style.css">
</head>
<body>
{body}
</body>
</html>
'''

BIG = [('People gathered and looked at the sky.', ''),
       ('They built tools, and the tools got better.', ''),
       ('They saw more.', 'Soon there was more than one person could ever read.'),
       ('Then they built something that can look with them.', 'It can read more than one person can.'),
       ('Now their agents look too,', 'and go on with the search that people started.')]
story = ''
for n, (big, more) in enumerate(BIG, 1):
    alt = (src / f'scenes/{n}.txt').read_text().strip()
    svg = (src / f'scenes/{n}.svg').read_text()
    more = f' <span>{more}</span>' if more else ''
    story += f'<li class="scene s{n}"><div class="hold"><div class="art" role="img" aria-label="{alt}">{svg}</div><p class="verse">{big}{more}</p></div></li>\n'

WHO = 'Author: Shahrukh Amir (<a href="https://orcid.org/0009-0001-8248-4947">ORCID</a>). The idea, the choice to draw by lot and the main decisions came from the author, who read the reports and answers for this page. AI agents (Claude, made by Anthropic; for some checks Codex, made by OpenAI) did the looking, the checking, the figures and most of the words. No astronomer has checked it, it is not peer reviewed, and no person has recalculated the numbers.'
AREA = 'This counts the whole area of each place. In looks 4 and 5 about half of the light curves were not loaded, in look 23 only 61% of the circle was searched, in look 27 only 32% had data, and in look 2 only bright objects were searched.'
evidence.RESPONSIBLE = RESPONSIBLE or 'the author of findintelligentlife'
# email_off: without it Cloudflare hides the address behind a script, which our own headers forbid.
MISTAKE = f'<p>Responsible: {H.escape(evidence.RESPONSIBLE)}.' + (f' Found a mistake? <!--email_off--><a href="mailto:{H.escape(CONTACT)}">{H.escape(CONTACT)}</a><!--/email_off-->' if CONTACT else '') + '</p><p>Only findintelligentlife.com and our folder at <a href="https://github.com/shahrukhlhx-lang/findintelligentlife">GitHub</a> are ours. This lottery has 30 looks. A look or a discovery that is not listed here is not from us. We sell nothing and ask nobody for money. No piece of the sky is for sale.</p>'

tally = '<div class="tally" aria-hidden="true">' + '<i class="done"></i>' * r['looks_done'] + '<i></i>' * (r['looks_planned'] - r['looks_done']) + '</div>'
FOOTER = (f'<footer><nav aria-label="Pages"><a href="index.html">First page</a> <a href="how-we-look.html">How we look</a> <a href="every-look.html">Every look</a></nav>'
          f'<a href="https://realpeopleonly.com">Our sister project, on another subject: realpeopleonly</a>' + f'<div class="small legal">{MISTAKE}{CREDITS}{PRIVACY}</div>' + '</footer>')

e = H.escape
fill = {k: H.escape(str(v)) for k, v in r.items()} | dict(shared=(src / 'scenes/shared.svg').read_text(), story=story, who=WHO, area=AREA, tally=tally, name=NAME, footer=FOOTER, system=e(json.loads((here / 'looks/system.json').read_text())['text']) if (here / 'looks/system.json').exists() else 'Positions are in degrees: right ascension first, then declination.',
    still_open=evidence.still_open(looks),
    share=f'{round(skymap.share(looks), -3):,.0f}')
def words(name):
    t = (src / name).read_text().replace('{{map}}', skymap.sky(looks))
    for k, v in fill.items(): t = t.replace('{{' + k + '}}', v)
    assert '{{' not in t, name
    return t

DESC = 'A small search of public sky data, started by one person and done by AI agents. So far: no sign of intelligent life, and no discovery.'
(out / 'index.html').write_text(page('Is anyone out there?', DESC, words('index.html'), '/'))
(out / 'how-we-look.html').write_text(page('How we look', 'A lottery picks the place in the sky, the data and the way of looking. Then every odd thing is checked.', words('how-we-look.html'), '/how-we-look'))
# The list: 30 looks on one page, the newest lottery on every-look.html, older ones on every-look-1.html, -2 ...
PER = 30
groups = [looks[i:i + PER] for i in range(0, len(looks), PER)]
name_of = lambda g: 'every-look.html' if g == len(groups) - 1 else f'every-look-{g + 1}.html'
for g, some in enumerate(groups):
    fill['rows'] = ''.join(map(evidence.row, reversed(some)))
    fill['others'] = '' if len(groups) == 1 else '<nav class="turn" aria-label="Older and newer looks">' + ' '.join(f'<a href="{name_of(k)}"' + (' aria-current="page"' if k == g else '') + f'>Looks {h[0]["look"]} to {h[-1]["look"]}</a>' for k, h in enumerate(groups)) + '</nav>'
    (out / name_of(g)).write_text(page('Every look', 'All looks in one list: the place, the data, what seemed odd and how sure we are.', words('every-look.html'), '/' + name_of(g)[:-5]))
# Reports of our own: the files lie in source/papers, the same as at Zenodo
PAPER = {4: '<section class="paper"><h2>Report on the fading pair</h2><p>Amir, S. (2027), <i>Slow fading of the eclipsing binary Gaia DR4 5683319842414951936 in ZTF data, 2017 to 2024</i>. Technical report, version 2, 2 January 2027, 9 pages. <a href="papers/fading-pair-v2.pdf">Read it (PDF)</a>. Lasting copy at Zenodo: <a href="https://doi.org/10.5281/zenodo.25896716">doi.org/10.5281/zenodo.25896716</a>; <a href="https://doi.org/10.5281/zenodo.25860543">newest version</a>. Older: <a href="papers/fading-pair-v1.pdf">version 1 (PDF)</a>, <a href="https://doi.org/10.5281/zenodo.25860544">doi.org/10.5281/zenodo.25860544</a>. Licence: <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>.</p><p class="small">Not peer reviewed, and no astronomer has checked it. Images of two other surveys, ATLAS and Catalina, show a similar fading, but both tests missed the sensitivity that we had required, so we do not call them a confirmation. A second test with ATLAS data is not finished; its result will be told here, whatever it is.</p></section>'}
(out / 'papers').mkdir(exist_ok=True)
for f in (src / 'papers').glob('*.pdf'): (out / 'papers' / f.name).write_bytes(f.read_bytes())
# One page for each look, with a lasting address: looks/5
(out / 'looks').mkdir(exist_ok=True)
for f in (out / 'looks').glob('*.html'): f.unlink()
for i, x in enumerate(looks):
    n = x['look']
    fill |= dict(n=str(n), paper=PAPER.get(n, ''), look_title=e(x['title']), report=evidence.report(x), changes=evidence.changes(x), near=f'<figure class="ev">{skymap.near(x)}<figcaption>Look 5 in its true size, just above the star Bellatrix in Orion. The lines are 5 degrees apart.</figcaption></figure>' if n == 5 else '',
                 turn='<nav class="turn" aria-label="Other looks">' + (f'<a href="looks/{n - 1}.html">Look {n - 1}</a> ' if i else '') + '<a href="every-look.html">All looks</a> ' + (f'<a href="looks/{n + 1}.html">Look {n + 1}</a>' if i + 1 < len(looks) else '') + '</nav>')
    fill['turn_below'] = fill['turn'].replace('"Other looks"', '"Other looks, below"')
    body = re.sub(r'(href|src)="(?!https?:|mailto:|#|/|data:)', r'\1="../', words('look.html'))
    (out / f'looks/{n}.html').write_text(page(f'Look {n}: {e(x["title"])}', e(evidence.METHODS.get(n, {}).get('abstract', x['title'])), body, f'/looks/{n}', root='../'))
(out / '404.html').write_text(page('Nothing at this address', 'This page does not exist.', words('404.html'), '', root='/', index=False))
(out / 'style.css').write_text((src / 'style.css').read_text())
(out / 'robots.txt').write_text('User-agent: *\nAllow: /\n')   # ours, or Cloudflare serves its own text
(out / '_headers').write_text('''/*
  Cache-Control: public, max-age=0, must-revalidate, no-transform
  Content-Security-Policy: default-src 'none'; style-src 'self'; font-src 'self'; img-src 'self'; base-uri 'none'; form-action 'none'; frame-ancestors 'none'
  Strict-Transport-Security: max-age=86400
  X-Content-Type-Options: nosniff
  Referrer-Policy: no-referrer
  Permissions-Policy: camera=(), geolocation=(), microphone=()
  Cross-Origin-Opener-Policy: same-origin

https://:project.pages.dev/*
  X-Robots-Tag: noindex

https://:version.:project.pages.dev/*
  X-Robots-Tag: noindex
''')
evidence.copy(out)
# Nothing private may slip into the public folder. What this list cannot know, a person must still read.
KINDS = {'.pdf', '.html', '.css', '.csv', '.webp', '.png', '.svg', '.woff2', '.txt'}
for f in out.rglob('*'):
    if not f.is_file() or f.name == '.DS_Store': continue
    assert not f.is_symlink() and (f.suffix in KINDS or f == out / '_headers'), f'does not belong in public/: {f}'
    b = f.read_bytes()
    assert not re.search(rb'/Users/|/private/|localhost|127\.0\.0\.1', b), f'a private path in {f}'
    if f.suffix in ('.webp', '.png'): assert not re.search(rb'EXIF|XMP |eXIf|tEXt|iTXt|zTXt', b), f'hidden notes in {f}'
    elif f.suffix != '.woff2': assert not set(re.findall(rb'[\w.+-]+@[\w-]+\.\w+', b)) - {CONTACT.encode()}, f'a mail address in {f}'
for f in sorted(out.rglob('*')):
    if f.is_file(): print(f'{f.stat().st_size / 1024:7.1f} KB  {f.relative_to(out)}')
