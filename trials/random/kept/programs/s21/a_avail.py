# a_avail.py : is there X-ray data here? Asks HEASARC only for table names and observation lists.
from fetch import get
R,D=131.0582,-70.4024; T='https://heasarc.gsfc.nasa.gov/xamin/vo/tap/sync'
def adql(q,out,rel): 
    b=get(T,out,rel,dict(REQUEST='doQuery',LANG='ADQL',QUERY=q),post=True); from astropy.table import Table; import io; print(out); Table.read(io.BytesIO(b),format='votable').pprint(max_lines=40,max_width=250) if b else None
adql("SELECT table_name,description FROM TAP_SCHEMA.tables WHERE table_name LIKE '%ero%' OR table_name LIKE '%erass%'",'raw/tables.vot','HEASARC today')
for t in ('xmmmaster','chanmaster','swiftmastr','rosmaster'): adql(f"SELECT * FROM {t} WHERE CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',{R},{D},0.5))=1",f'raw/obs_{t}.vot','HEASARC today')
