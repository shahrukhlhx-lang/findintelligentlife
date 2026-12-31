# lists.py name ra dec radius_arcsec [words...] : one place in the public lists: SIMBAD (Harvard copy, else Strasbourg), VSX, VizieR (Harvard copy, all catalogues), NED, SkyDex (offline copy of 30 December), GitHub code for the words
import sys,re,json,math,subprocess; from net import *
nm,r,d,s=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),float(sys.argv[4]); print('=====',nm,r,d)
def t(b): return (b or b'NOT CHECKED (no answer)').decode('utf8','replace')
q=f"SELECT main_id,ra,dec,otype,sp_type,rvz_redshift,rvz_radvel,nbref FROM basic WHERE CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',{r},{d},{s/3600}))=1"
b=None
for h in('simbad.cfa.harvard.edu','simbad.cds.unistra.fr'):
    b=get(f'https://{h}/simbad/sim-tap/sync',dict(request='doQuery',lang='adql',format='csv',query=q),f'raw/list/{nm}_simbad.csv',h,'SIMBAD',tries=2,timeout=60)
    if b: break
    if h.startswith('simbad.cfa'):
        b=get(f'https://{h}/simbad/sim-coo',{'Coord':f'{r} {d:+}','Radius':s,'Radius.unit':'arcsec','output.format':'ASCII','CooFrame':'ICRS'},f'raw/list/{nm}_simbad.txt',h,'SIMBAD form',tries=2,timeout=60)
        if b: break
print('SIMBAD:',t(b)[:900].strip())
print('VSX:',t(get('https://vsx.aavso.org/index.php',dict(view='api.list',ra=r,dec=d,radius=s/3600,format='json'),f'raw/list/{nm}_vsx.json','VSX today','VSX',tries=2,timeout=60))[:500])
b=None
for h in('vizier.cfa.harvard.edu','vizier.cds.unistra.fr'):
    b=get(f'https://{h}/viz-bin/asu-tsv',{'-source':'','-c':f'{r} {d:+}','-c.rs':s,'-out.max':3,'-out.form':'mini'},f'raw/list/{nm}_viz.txt',h,'all catalogues',tries=1,timeout=100)
    if b: break
v=t(b); T='';C=set()
for l in v.splitlines():
    if l.startswith('#Title:'): T=l[7:].strip()
    if l.startswith('#Table') or l.startswith('#Name:'): C.add(l.split()[1].rstrip(':')+' '+T[:90])
print('VizieR:',len(C),'tables;' if b else v,'\n   '+'\n   '.join(sorted(C)) if C else '')
print('NED:',t(get('https://ned.ipac.caltech.edu/tap/sync',dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',QUERY=f"SELECT prefname,ra,dec,z FROM NEDTAP.objdir WHERE CONTAINS(POINT('J2000',ra,dec),CIRCLE('J2000',{r},{d},{s/3600}))=1"),f'raw/list/{nm}_ned.csv','NED today','NED',tries=2,timeout=80))[:600])
h=(HERE/'skydex/home.html').read_text(); hit=[]
for m in re.finditer(r'\\?"ra\\?":(-?[\d.]+),\\?"dec\\?":(-?[\d.]+)',h):
    a,c=float(m[1]),float(m[2]); x=math.hypot(((a-r+180)%360-180)*math.cos(math.radians(d)),c-d)
    if x<.1: hit.append((round(x*3600),a,c))
print('SkyDex within 0.1 deg:',hit or 'none found')
for w in sys.argv[5:]:
    a=(HERE/'skydex/x_llms.txt').read_text().count(w)+h.count(w); g=subprocess.run(['gh','search','code',w,'--limit','5','--json','repository,path'],capture_output=True,text=True); log(datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),'GitHub code search',w,'exit %d'%g.returncode,len(g.stdout),'','GitHub today','',g.stderr[:100].strip()); print(f'word {w}: SkyDex {a}, GitHub {g.stdout.strip()[:300] or "NOT CHECKED "+g.stderr[:100]}'); time.sleep(7)
