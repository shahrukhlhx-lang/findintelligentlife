# package for a blind second reader: our star and the 40 nearest comparison stars under random numbers, raw ZTF rows (all flags), no names, no places, no hint; key kept outside the package
import runpy,pathlib,csv,random,hashlib
D=pathlib.Path(__file__).resolve().parent; N=runpy.run_path(str(D/'pair-net.py')); H=N['H']; O=H/'blind'; O.mkdir(exist_ok=True)
S=[('314112200003297','314212200006514')]+[(c['oid_g'],c['oid_r']) for c in list(csv.DictReader(open(D/'pair-comparison.csv')))[:40]]; random.Random(20261231).shuffle(S); I={o:(n,b) for n,p in enumerate(S,1) for o,b in zip(p,('green','red'))}
K='hjd mjd mag magerr catflags chi sharp limitmag magzp magzprms clrcoeff airmass exptime expid'.split(); n=0
with open(O/'light.csv','w') as f:
    w=csv.writer(f); w.writerow(['star','colour']+K)
    for p in sorted((H/'raw/zc').glob('*.csv')):
        for r in csv.DictReader(open(p)):
            if r['oid'] in I: w.writerow([*I[r['oid']]]+[r[k] for k in K]); n+=1
(O/'question.txt').write_text('41 stars seen by one camera from 2018 to 2025, in green and red. Same chip corner, like brightness and colour. Columns as in the public ZTF light curve files (dates in days, brightness in magnitudes: larger is fainter; catflags 0 is good).\nDoes any star behave differently from the others? In what way, how sure, and what could be the reason? Write your limits down before you open light.csv. Say so if there is nothing.\n')
with open(H/'blind-key.csv','w') as f: csv.writer(f).writerows([('star','oid_g','oid_r')]+[(i,*p) for i,p in enumerate(S,1)])
print(n,'rows',[(p.name,p.stat().st_size,hashlib.sha256(p.read_bytes()).hexdigest()) for p in sorted(O.iterdir())])
