# two packages for a blind second reader (field one = A in ZTF field 654, field two = B): the star and its 40 nearest comparison stars under random numbers, ZTF rows with all flags, no names or places, no hint. Brightness is given relative to each star's own middle, because B would stand out by its colour. Keys lie outside the packages
import runpy,pathlib,csv,random,hashlib,statistics,collections
D=pathlib.Path(__file__).resolve().parent; N=runpy.run_path(str(D/'slow-net.py')); H=N['H']; C=list(csv.DictReader(open(D/'slow-comparison.csv')))
K='hjd mjd mag magerr catflags chi sharp limitmag magzp magzprms clrcoeff airmass exptime expid'.split(); O=H/'blind'; O.mkdir(exist_ok=True); rng=random.SystemRandom(); names=['one','two']; rng.shuffle(names)
if list(O.glob('*.csv')): raise SystemExit('exists already')
rows=collections.defaultdict(list)
for p in sorted((H/'raw/zc').glob('*.csv')):
    for r in csv.DictReader(open(p)): rows[r['oid']].append(r)
for nm,go in zip(names,('654116200001114','345102100003767')):
    c=[x for x in C if x['of_g']==go]; S=[(go,c[0]['of_r'])]+[(x['oid_g'],x['oid_r']) for x in c[:40]]; rng.shuffle(S)
    with open(O/f'field-{nm}.csv','w') as f:
        w=csv.writer(f); w.writerow(['star','colour']+K); n=0
        for i,p in enumerate(S,1):
            for o,b in zip(p,('green','red')):
                m=statistics.median(float(r['mag']) for r in rows[o] if r['catflags']=='0')
                for r in rows[o]: w.writerow([i,b]+[round(float(r['mag'])-m,4) if k=='mag' else r[k] for k in K]); n+=1
    csv.writer(open(H/f'blind-key-{nm}.csv','w')).writerows([('star','oid_g','oid_r')]+[(i,*p) for i,p in enumerate(S,1)]); print(nm,len(S),n)
(O/'question.txt').write_text('Two fields, 41 stars each, seen by one camera from 2018 to 2025 in green and red. Within a field: same chip corner, similar brightness. Columns as in the public ZTF light curve files (dates in days; brightness "mag" relative to the middle of each star in each colour, larger is fainter; catflags 0 is good).\nDoes any star behave differently from the others in its field? In what way, how sure, and what could be the reason? Write your limits down before you open the files. Say so if there is nothing.\n')
for p in sorted(O.iterdir()): print(p.name,p.stat().st_size,hashlib.sha256(p.read_bytes()).hexdigest())
