# lists2.py <shot> "<label>:<ra>:<dec>:<radius arcsec>[:word;word]" ... : SIMBAD, VSX, VizieR (all catalogues), NED at a place; SkyDex and GitHub for the given words
SIMBAD_ADDR='https://simbad.cfa.harvard.edu/simbad/sim-tap/sync'; VZ='http://vizier.china-vo.org/viz-bin/asu-tsv'  # CDS in Strasbourg is off (its page: a cybersecurity incident); these are the mirrors CDS names
import sys,re,subprocess,json; from lib import *
n=sys.argv[1]
for p in sys.argv[2:]:
    q=p.split(':'); k,r,d,s=q[0],float(q[1]),float(q[2]),float(q[3]); print(f'## {k} {r} {d} within {s}"')
    f=tap(n,SIMBAD_ADDR,f"SELECT main_id,ra,dec,otype,nbref FROM basic WHERE CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',{r},{d},{s/3600}))=1",f'simbad_{k}.csv',release='SIMBAD, live',timeout=60); print('SIMBAD:',f.read_text().split('\n')[1:6] if f else 'NOT CHECKED')
    f=get(n,'https://vsx.aavso.org/index.php',f'vsx_{k}.json',dict(view='api.list',ra=r,dec=d,radius=s/3600,format='json'),release='VSX, live',timeout=60); print('VSX:',f.read_text()[:400] if f else 'NOT CHECKED')
    f=get(n,VZ,f'vizier_{k}.tsv',{'-source':'','-c':f'{r} {d}','-c.rs':s,'-out.max':3,'-out.form':'mini'},release='VizieR, live',timeout=100)
    if f: t=f.read_text(errors='replace'); print('VizieR tables:',sorted(set(re.findall(r'^#Name:\s*(\S+)',t,re.M)))[:80] or 'answer without tables')
    else: print('VizieR: NOT CHECKED')
    if len(q)<=4: continue
    if q[4]=='ned': f=get(n,'https://ned.ipac.caltech.edu/tap/sync',f'ned_{k}.csv',dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',QUERY=f"SELECT prefname,ra,dec,pretype,z FROM NEDTAP.objdir WHERE CONTAINS(POINT('J2000',ra,dec),CIRCLE('J2000',{r},{d},{s/3600}))=1"),release='NED, live',timeout=90); print('NED:',f.read_text()[:500] if f else 'NOT CHECKED'); q=q[:4]+q[5:]
    for w in (q[4].split(';') if len(q)>4 else []):
        t=(W/'skydex/x_llms.txt').read_text(errors='replace')+(W/'skydex/home.html').read_text(errors='replace'); g=subprocess.run(['gh','search','code',w,'--limit','5','--json','repository,path'],capture_output=True,text=True)
        with (W/f's{n}/queries.csv').open('a',newline='') as h: csv.writer(h).writerow((time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime()),'gh search code',w,'ok' if g.returncode==0 else 'failed '+g.stderr[:80],len(g.stdout),'','GitHub, live','',''))
        print('SkyDex copy',w,t.count(w),'| GitHub',w,g.stdout.strip()[:300] if g.returncode==0 else 'NOT CHECKED '+g.stderr[:80]); time.sleep(7)
