# c_tile.py : which eROSITA sky tile holds the place, and how big are its files (HEASARC directory pages)?
from fetch import get; import io,re
from astropy.table import Table
R,D=131.0582,-70.4024; T='https://heasarc.gsfc.nasa.gov/xamin/vo/tap/sync'
b=get(T,'raw/tile.vot','HEASARC erassmastr, DR1',dict(REQUEST='doQuery',LANG='ADQL',QUERY=f"SELECT * FROM erassmastr WHERE CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',{R},{D},3))=1"),post=True)
t=Table.read(io.BytesIO(b),format='votable'); print(t.colnames); t.pprint(max_lines=20,max_width=300)
for p in ('','131/','131/160/','131/160/EXP_010/','131/160/EXP_010/EXP_010/'):
    pass
b=get('https://heasarc.gsfc.nasa.gov/FTP/erosita/dr1/','raw/dir_root.html','eROSITA DR1'); print(re.findall('href="([^"]+)"',(b or b'').decode()))
