# j_lists.py : lists at the place: eRASS1 catalogue at HEASARC, HEASARC cluster and X-ray tables, SIMBAD (France, then Harvard copy), NED, VizieR (France, then Harvard copy)
from fetch import get,H; import io,sys
from astropy.table import Table
R,D=131.2662,-70.4793; T='https://heasarc.gsfc.nasa.gov/xamin/vo/tap/sync'
def tap(q,out,rel,url=T,fmt=None):
    b=get(url,out,rel,dict(REQUEST='doQuery',LANG='ADQL',QUERY=q,**(fmt or {})),post=True,timeout=120)
    if not b: print(out,'NOT CHECKED'); return
    try: t=Table.read(io.BytesIO(b),format='votable'); print('==',out,len(t)); return t
    except Exception as e: print(out,'unreadable',b[:300])
t=tap(f"SELECT * FROM erass1main WHERE CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',131.0582,-70.4024,0.25))=1",'raw/erass1main.vot','eRASS1 main catalogue at HEASARC')
if t is not None: print(t.colnames); k=[c for c in ('name','ra','dec','ext_arcsec','extent','extent_likelihood','ext_like','det_likelihood_0','det_like_0') if c in t.colnames]; t[k].pprint(max_lines=60,max_width=200)
for n in ('mcxc','plancksz2','xmmssc','ros2rxs','rass2rxs','rassvars','erass1hard','erass1cl','xraycollinfo'):
    t=tap(f"SELECT * FROM {n} WHERE CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',{R},{D},0.15))=1",f'raw/h_{n}.vot','HEASARC today'); 
    if t is not None and len(t): t.pprint(max_width=200)
q=f"SELECT main_id,ra,dec,otype,rvz_redshift,nbref FROM basic WHERE CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',{R},{D},0.1))=1"
for u,o in (('https://simbad.cds.unistra.fr/simbad/sim-tap/sync','simbad_fr'),('https://simbad.cfa.harvard.edu/simbad/sim-tap/sync','simbad_us')):
    t=tap(q,f'raw/{o}.vot','SIMBAD today',u); 
    if t is not None: t.pprint(max_lines=60); break
t=tap(f"SELECT prefname,pretype,ra,dec,z FROM NEDTAP.objdir WHERE CONTAINS(POINT('J2000',ra,dec),CIRCLE('J2000',{R},{D},0.08))=1",'raw/ned.vot','NED today','https://ned.ipac.caltech.edu/tap/sync')
if t is not None: t.pprint(max_lines=70)
