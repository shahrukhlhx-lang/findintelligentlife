# lists by name for A and B: SIMBAD (with papers), VSX, all catalogues of VizieR (South African copy), X-ray lists; small answers only
import runpy,pathlib,re,csv,io,time,sys
D=pathlib.Path(__file__).resolve().parent; N=runpy.run_path(str(D/'slow-net.py')); get,tap,S=N['get'],N['tap'],N['S']; SIM='https://simbad.cfa.harvard.edu/simbad/sim-tap/sync'
for s,v in S.items():
    a=tap(SIM,f'simbad_{s}.csv',f"SELECT main_id,otype,sp_type,nbref,rvz_radvel FROM basic WHERE CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',{v['ra']},{v['de']},0.0014))=1",timeout=60); print(s,'SIMBAD',a)
    a=tap(SIM,f'simbad_ref_{s}.csv',f"SELECT r.bibcode,r.title FROM ref AS r JOIN has_ref AS h ON r.oidbib=h.oidbibref JOIN basic AS b ON b.oid=h.oidref WHERE CONTAINS(POINT('ICRS',b.ra,b.dec),CIRCLE('ICRS',{v['ra']},{v['de']},0.0014))=1",timeout=60); print(a)
    b=get('https://vsx.aavso.org/index.php',f'vsx_{s}.xml',{'view':'api.list','ra':v['ra'],'dec':v['de'],'radius':'0.003','format':'json'},timeout=60); print(s,'VSX',(b or b'none').decode()[:700])
    b=get('https://vizier.idia.ac.za/viz-bin/asu-tsv',f'viz_{s}.tsv',{'-source':'','-c':f"{v['ra']}{v['de']:+}",'-c.rs':'5','-out.max':'3','-out.add':'_r'},timeout=110,maxmb=4)
    if b:
        t=b.decode('utf8','replace'); L=re.findall(r'#Name: (\S+).*?\n#Title: ([^\n]*)',t,re.S); print(s,'VizieR tables',len(L)); print('; '.join(f'{x}|{y[:60]}' for x,y in L if '/' in x and re.search('var|Var|rotat|activ|flar|X-ray|Chandra|binar|spot|young|YSO|emission|RAVE|LAMOST|perio|ASAS|TESS|lithium|metal|member|moving',y)))
    time.sleep(2)
