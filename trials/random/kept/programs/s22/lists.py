# lists.py ra dec radius_arcsec tag : the lists at one place. SIMBAD (Harvard copy, then France), NED, VSX, VizieR (all catalogues; France, then Harvard), SkyDex (offline copy in the folder of the shot). Prints NOT CHECKED when an archive does not answer.
import sys,re,math,shutil; from fetch import get,H
ra,de,rad=map(float,sys.argv[1:4]); tag=sys.argv[4]; c=f'{ra:.5f}{de:+.5f}'
def show(n,b,f): print('==',n,'NOT CHECKED' if b is None else f(b.decode('utf8','replace')))
b=None
for u,o in (('https://simbad.cfa.harvard.edu/simbad/sim-coo','us'),('https://simbad.cds.unistra.fr/simbad/sim-coo','fr')):
    if b is None: b=get(u,f'raw/l_{tag}_simbad_{o}.txt','SIMBAD today',{'Coord':c,'Radius':rad,'Radius.unit':'arcsec','output.format':'ASCII','output.max':60},timeout=60,tries=2)
show('SIMBAD',b,lambda s:s[-3500:])
b=get('https://ned.ipac.caltech.edu/tap/sync',f'raw/l_{tag}_ned.csv','NED today',dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',QUERY=f"SELECT prefname,prefphytype,ra,dec,z FROM NEDTAP.objdir WHERE CONTAINS(POINT('J2000',ra,dec),CIRCLE('J2000',{ra},{de},{rad/3600}))=1"),timeout=60,tries=2)
show('NED',b,lambda s:f'{s.count(chr(10))-1} rows\n'+s[:2500])
b=get('https://vsx.aavso.org/index.php',f'raw/l_{tag}_vsx.json','VSX today',dict(view='api.list',ra=ra,dec=de,radius=rad/3600,format='json'),timeout=60,tries=2); show('VSX',b,lambda s:s[:1500])
b=None
for u,o in (('https://vizier.cds.unistra.fr/viz-bin/asu-tsv','fr'),('https://vizier.cfa.harvard.edu/viz-bin/asu-tsv','us')):
    if b is None: b=get(u,f'raw/l_{tag}_vizier_{o}.txt','VizieR today',{'-source':'','-c':c,'-c.rs':rad,'-out.max':3,'-out.form':'mini'},timeout=60,tries=1)
show('VizieR',b,lambda s:'\n'.join(sorted(set(re.findall('^#Title: *(.*)',s,re.M))))[:4000])
f=H/'skydex_home.html'
if not f.exists(): shutil.copy2(H.parent/'skydex/home.html',f)
t=f.read_text(); n=0; hit=[]
for m in re.finditer(r'\\?"ra\\?":(-?[\d.]+),\\?"dec\\?":(-?[\d.]+)',t):
    n+=1; a,b=float(m[1]),float(m[2]); s=math.hypot(((a-ra+180)%360-180)*math.cos(math.radians(de)),b-de)
    if s<.5: hit.append((round(s,4),a,b))
print('== SkyDex offline copy:',n,'positions, within 0.5 deg:',hit)
