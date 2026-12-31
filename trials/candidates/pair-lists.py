# is the pair known, and is a slow change named? SIMBAD, VSX, VizieR (all catalogues, 5 arcsec), Gaia tables
import runpy,pathlib,csv,io,json,re
N=runpy.run_path(str(pathlib.Path(__file__).with_name('pair-net.py'))); get,tap,ESA,SID,RA,DE=[N[k] for k in('get','tap','ESA','SID','RA','DE')]
for n,q in (('simbad',f"SELECT b.main_id,b.otype,b.ra,b.dec,b.nbref,i.ids FROM basic b JOIN ids i ON i.oidref=b.oid WHERE CONTAINS(POINT('ICRS',b.ra,b.dec),CIRCLE('ICRS',{RA},{DE},0.0028))=1"),('simbad_bib',f"SELECT b.main_id,r.bibcode,r.title FROM basic b JOIN has_ref h ON h.oidref=b.oid JOIN ref r ON r.oidbib=h.oidbibref WHERE CONTAINS(POINT('ICRS',b.ra,b.dec),CIRCLE('ICRS',{RA},{DE},0.0028))=1")):
    for u in ('https://simbad.cds.unistra.fr/simbad/sim-tap/sync','https://simbad.cfa.harvard.edu/simbad/sim-tap/sync'):
        a=tap(u,n+'.csv',q,timeout=60,tries=1)
        if a: print(n,a); break
b=get('https://vsx.aavso.org/index.php','vsx.json',{'view':'api.list','ra':RA,'dec':DE,'radius':'0.003','format':'json'},timeout=60); print('VSX',b and b.decode()[:1500])
for u in ('https://vizier.cds.unistra.fr','https://vizier.cfa.harvard.edu','https://vizier.idia.ac.za'):
    b=get(u+'/viz-bin/asu-tsv','vizier_all.tsv',{'-c':f'{RA}{DE:+}','-c.rs':'5','-out.all':'1','-out.max':'5','-source':''},timeout=200,tries=1)
    if b: break
if b:
    T=b.decode('utf8','replace')
    for blk in re.split(r'(?m)^#RESOURCE=',T)[1:]:
        L=blk.split('\n'); ti=[x[7:] for x in L if x.startswith('#Title:')]; D=[x for x in L if x and not x.startswith('#')]; print(L[0],'|',ti[:1],'rows',max(0,len(D)-3))
    print(len(T),T[-300:])
