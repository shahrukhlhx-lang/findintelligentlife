"""Turns looks/evidence/index.json and looks/methods.json into the report of each look. Used by build.py. Both files may be incomplete: what is missing is left out."""
import html as H, json, pathlib, re, shutil
here = pathlib.Path(__file__).resolve().parent
E = here / 'looks/evidence'; M = here / 'looks/methods.json'
FIGS = json.loads((E / 'index.json').read_text())['figures'] if (E / 'index.json').exists() else []
METHODS = {m['look']: m for m in json.loads(M.read_text())} if M.exists() else {}
e = H.escape
RESPONSIBLE = 'the author of findintelligentlife'   # build.py sets it
HELD = {'yes': 'The picture carries this cause.', 'partly': 'The picture carries this cause only in part.', 'no': 'The picture does not show the cause.'}
def link(u, t): return f'<a href="{e(u)}">{t}</a>'
MONTHS = 'January February March April May June July August September October November December'.split()
def named(look, places):
    """A name of its own for every link into an archive: what differs stands in it. The address decides, not our memory. places: the odd things first, so that place 1 is the first of them."""
    out, seen = {}, {}
    for f in FIGS:
        for u in f.get('source_links', []) if f['look'] == look else []: seen.setdefault(u['what'], []).append(u['url']) if u['url'] not in seen.get(u['what'], []) else None
    for what, urls in seen.items():
        for k, u in enumerate(urls):
            t = re.sub(r', 1 place\(s\)', ', one place', what); at = re.search(r'[?&](?:ra|r)=(-?[\d.]+)&(?:dec|d)=(-?[\d.]+)', u)
            if len(urls) > 1 and at:
                p = tuple(map(float, at.groups())); i = next((i for i, q in enumerate(places) if abs(q[0] - p[0]) < .004 and abs(q[1] - p[1]) < .002), None)
                if i is None: places.append(p); i = len(places) - 1
                here = f'place {i + 1} ({p[0]:.4f} {p[1]:+.4f})'; t, done = re.subn(r'three places|\d+ place\(s\)', here, t); t += '' if done else ', ' + here
            elif len(urls) > 1:
                if s := re.search(r'-s0*(\d+)[-_]', u): t = re.sub(r'sectors [\d, and]+\d', 'sector ' + s[1], t)
                elif s := re.search(r'source=(J/A%2BA/\d+/A\d+)', u): t = re.sub(r'J/\S+ and J/[^,]+', s[1].replace('%2B', '+'), t)
                elif s := re.search(r'VLASS(\d\.\d)\.', u): t = re.sub(r'passes [\d., and]+\d', 'pass ' + s[1], t)
                elif s := re.search(r'ztf_(\d{4})(\d\d)(\d\d)', u): t += f', picture of {int(s[3])} {MONTHS[int(s[2]) - 1]} {s[1]}'
                elif 'single pictures, ' in t: a, b = t.split('single pictures, ', 1); t = a + 'single picture, ' + b.split('; ')[k]
            out[what, u] = t
    assert len({t: 0 for t in out.values()}) == len(set(out)), f'look {look}: two links into an archive share a name'
    return out
NAMES = {}
def fig(f, n, small=False):
    src = '; '.join(dict.fromkeys(e(f'{s["archive"]}, {s["release"]}') for s in f.get('sources', [])))
    when = ', '.join(dict.fromkeys(e(s['downloaded']) for s in f.get('sources', []) if s.get('downloaded')))
    more = [f'<b>Data:</b> {src}.' + (f' Downloaded {when}.' if when else '')] if src else []
    if f.get('note'): more.append('<b>Note:</b> ' + e(f['note']))
    if f.get('numbers'): more.append('<b>Numbers behind it:</b> ' + ', '.join(link('evidence/' + c, e(c.split('/')[-1])) for c in f['numbers']))
    if f.get('source_links'): more.append('<b>Original in the archive:</b> ' + '; '.join(link(u['url'], e(NAMES[u['what'], u['url']])) for u in f['source_links']))
    if f.get('link_note'): more.append(e(f['link_note']))
    cr = ' '.join(e(c) for c in f.get('credit', []))
    if cr: cr = '<small class="rights">Rights: ' + (cr.replace('CC BY-NC-SA 4.0', link('https://creativecommons.org/licenses/by-nc-sa/4.0/', 'CC BY-NC-SA 4.0')).replace('CC BY-NC 3.0 IGO', link('https://creativecommons.org/licenses/by-nc/3.0/igo/', 'CC BY-NC 3.0 IGO')).replace('CC BY 4.0', link('https://creativecommons.org/licenses/by/4.0/', 'CC BY 4.0')).replace('Legacy Surveys /', link('https://www.legacysurvey.org', 'Legacy Surveys') + ' /').replace('unWISE /', link('https://unwise.me', 'unWISE') + ' /')) + '</small>'
    kind = e(f.get('label') or ('Seen by the agent during the look' if f['kind'] == 'original' else 'Drawn new from the data')).rstrip('.')
    held = f' <b>{HELD[f["carries_the_cause"]]}</b>' if f.get('carries_the_cause') in HELD else ''
    p = f'evidence/{f["file"]}'
    return (f'<figure class="ev" id="figure-{n}"><a href="{p}"><img src="{p}" width="{f["width"]}" height="{f["height"]}" loading="lazy" alt="{e(f["alt"])}"></a>'
            f'<figcaption><b>Figure {n}.</b> {e(f["caption"])}{held} <i>{kind}.</i>{cr}<details><summary>Data and numbers</summary>' + ''.join(f'<p>{m}</p>' for m in more) + '</details></figcaption></figure>\n')
def rows(pairs): return '<dl class="facts">' + ''.join(f'<div><dt>{k}</dt><dd>{v}</dd></div>' for k, v in pairs if v) + '</dl>\n'
def report(x):
    n, F, m = x['look'], [f for f in FIGS if f['look'] == x['look']], METHODS.get(x['look'], {})
    num = {id(f): f'{n}.{i}' for i, f in enumerate(sorted(F, key=lambda f: (f['kind'] == 'original', f['odd'])), 1)}
    pick = lambda kind, odd=None: ''.join(fig(f, num[id(f)]) for f in F if f['kind'] == kind and (odd is None or f['odd'] == odd))
    NAMES.clear(); NAMES.update(named(n, [tuple(map(float, w.split())) for q in x['odd'] for w in q['where'] if re.fullmatch(r'-?[\d.]+ [+-][\d.]+', w)]))
    o = '<section class="look one">\n'
    lo = x['place'].split()
    if m.get('abstract'): o += f'<p class="abstract">{e(m["abstract"])}</p>\n'
    o += f'<p class="small">A field at {float(lo[0]):.2f} {float(lo[1]):+.2f}, {e(x["drawn"])}. Looked at on {e(x["looked"])} by an AI agent (Claude Opus 5.6). Author and responsible: {e(RESPONSIBLE)} (<a href="../how-we-look.html#who">who did what</a>). Version {e(x["version"])}.' + (' <a href="#changes">What we changed later</a> stands at the end.' if x.get('changes') else '') + '</p>\n'
    data = ''.join('<p class="item">%s</p>' % e(', '.join(str(d[k]) for k in ('what', 'release', 'source', 'size') if d.get(k))) for d in m.get('data', [])) or e(x['used'])
    o += '<h2>Question and data</h2>\n' + rows((('Question', e(m.get('question', ''))), ('Place', f'<span class="at">{e(x["place"])}</span>, ' + (f'a circle of {x["size"]:g} degree radius' if x['shape'] == 'circle' else f'a square of {x["size"]:g} degree' + (', cut from a circle of 0.2 degree radius' if x['look'] == 8 else '')) + ', drawn by chance'),
        ('Data drawn', e(x['drawn'])), ('Way of looking, drawn', e(x['way'])), ('Data used', data), ('Sample', e(m.get('sample', '') or x['seen'])), ('Left out or not loaded', e(m.get('excluded', '') or x['missing']))))
    o += pick('redrawn', 0)
    if m.get('steps'):
        o += '<h2>Method</h2>\n<ol class="steps">' + ''.join(f'<li>{e(s)}</li>' for s in m['steps']) + '</ol>\n' + rows((('What counted as odd', e(m.get('odd_rule', ''))), ('How much was tried', e(m.get('tried', ''))), ('Checks', ''.join(f'<p class="item">{e(c)}</p>' for c in m.get('checks', [])))))
    orig = [f for f in F if f['kind'] == 'original']
    if orig:
        o += '<h2>What the agent looked at</h2>\n<p>These are its own working pictures, as they were during the look. They are rough.</p>\n' + fig(orig[0], num[id(orig[0])])
        if orig[1:]: o += f'<details class="all"><summary>Show {len(orig) - 1} more working picture{"s" if len(orig) > 2 else ""}</summary><div class="grid">' + ''.join(fig(f, num[id(f)]) for f in orig[1:]) + '</div></details>\n'
    o += '<h2>What seemed odd</h2>\n' if x['odd'] else '<p>Nothing odd.</p>\n'
    how = {tuple(c['where']): c for c in m.get('checks_on_odd', [])}
    for i, q in enumerate(x['odd'], 1):
        c = how[tuple(q['where'])] if m else {}
        o += (f'<article class="odd" id="odd-{i}"><h3>Odd thing {i}: <span class="at">' + '</span>, <span class="at">'.join(map(e, q['where'])) + '</span></h3>\n<div class="said">'
              + rows((('Object', e(c.get('object', '')) + (f'<br>Other names: {e(c["other_names"] if isinstance(c["other_names"], str) else ", ".join(c["other_names"]))}' if c.get('other_names') else '')), ('What seemed odd', e(q['what'])), ('Most likely cause', ('<b>Not settled.</b> ' if q['state'] == 'not_settled' else '') + e(q['cause'])), ('How sure we are', f'<b>{e(c["strength"].capitalize())}</b>' if c.get('strength') else ''), ('The list SIMBAD', e(c.get('simbad', '')))))
              + (f'<details class="checked"><summary>Show how it was checked, with the numbers</summary><p>{e(c["how"])}</p></details>' if c.get('how') else '') + '</div>\n'
              + pick('redrawn', i) + '</article>\n')
    if x.get('second'): o += '<h2 id="second">Second look by another AI</h2>\n' + ''.join(f'<p>{e(t)}</p>' for t in x['second'])
    if m.get('limits'): o += f'<h2>What this look could miss</h2>\n<p>{e(m["limits"])}</p>\n'
    if m.get('references'): o += '<h2>Sources, and how much of each we read</h2>\n<ul class="refs">' + ''.join(f'<li>{link(q["url"], e(q["text"]))} ({"read in full" if q["read"] == "whole" else "read in part" if q["read"] == "part" else "only the page of the service was read" if q["read"] == "page" else "only the summary was read"})</li>' for q in m['references']) + '</ul>\n'
    o += '<h2>To repeat it</h2>\n<p>The programs, our notes and the addresses of the data are public at <a href="https://github.com/shahrukhlhx-lang/findintelligentlife">GitHub</a>. What is still missing there is named there. The raw data and the work log of the agent are kept, but not public; most of the data can be asked for again at the archives. What was not written down at the time is marked “not recorded”. So an outsider can repeat much, but not everything. The numbers behind each new figure are linked under it.</p>\n'
    return o + '</section>\n'
def changes(x): return f'<h2 class="minor" id="changes">What we changed later</h2>\n<p class="small">{e(x["changes"])}</p>' if x.get('changes') else ''
def thumb(x):
    """A small picture for the list. Made once per build from the overview of the look."""
    f = next((f for f in FIGS if f['look'] == x['look'] and f['kind'] == 'redrawn' and f['odd'] == 0), None)
    return f'<img src="evidence/small/{x["look"]}.webp" width="160" height="160" loading="lazy" alt="">' if f else '<span class="none"></span>'
def sure(x):
    c = [q['strength'] for q in METHODS.get(x['look'], {}).get('checks_on_odd', [])]
    return ', '.join(f'{c.count(k)} {k}' for k in ('proven', 'likely', 'weak', 'not settled') if k in c) or 'not rated yet'
def row(x):
    n = x['look']
    return (f'<li><a href="looks/{n}.html">{thumb(x)} <span class="t"><b>Look {n}: {e(x["title"])}</b> <span>{e(x["drawn"])}. {e(x["way"])}.</span> '
            f'<span class="sure">{len(x["odd"])} odd thing{"" if len(x["odd"]) == 1 else "s"}' + (f': {sure(x)}' if x['odd'] else '') + '</span></span></a></li>\n')
def still_open(looks):
    out = ''
    for x in looks:
        for i, q in enumerate(x['odd'], 1):
            if q.get('open'): w, c = (q['open'].split('. ', 1) + [''])[:2]; w += '.'
            elif q['state'] != 'explained': w, c = q['what'], q['cause']
            else: continue
            out += f'<li><a href="looks/{x["look"]}.html#odd-{i}">Look {x["look"]}: {e(w)}</a> {e(c)}</li>\n'
    return f'<ul>{out}</ul>' if out else '<p>Nothing at the moment.</p>'
def copy(out):
    t = out / 'evidence'
    if t.exists(): shutil.rmtree(t)
    for f in FIGS:
        for p in [f['file'], *f.get('numbers', [])]:
            assert '..' not in p; q = t / p; q.parent.mkdir(parents=True, exist_ok=True); q.write_bytes((E / p).read_bytes())
    from PIL import Image
    (t / 'small').mkdir(parents=True, exist_ok=True)
    for f in FIGS:
        if f['kind'] == 'redrawn' and f['odd'] == 0:
            im = Image.open(E / f['file']).convert('RGB'); w, h = im.size; im.crop((0, h - w, w, h)).resize((320, 320)).save(t / 'small' / f'{f["look"]}.webp', quality=70)
