# a_avail.py : which X-ray telescopes looked here
from net import get
from astropy.coordinates import SkyCoord
c=SkyCoord(123.8805,48.6871,unit='deg'); print('galactic l,b',c.galactic.l.deg,c.galactic.b.deg,'-> eROSITA-DE public half is l>180:',c.galactic.l.deg>180)
U='https://heasarc.gsfc.nasa.gov/xamin/vo/tap/sync'
for t,cols,rad in(('chanmaster','obsid,name,ra,dec,time,exposure,detector,status',.45),('xmmmaster','obsid,name,ra,dec,time,duration,status',.5),('rosmaster','*',.9),('swiftmastr','obsid,name,ra,dec,start_time,xrt_exposure',.45)):
    b=get(U,f'{t}.xml',release='HEASARC '+t,params=dict(REQUEST='doQuery',LANG='ADQL',QUERY=f"SELECT {cols} FROM {t} WHERE CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',123.8805,48.6871,{rad}))=1"),bad=lambda b:b'value="ERROR"' in b)
    if not b: print(t,'NOT CHECKED'); continue
    from astropy.io.votable import parse_single_table
    import io; T=parse_single_table(io.BytesIO(b)).to_table(); print(t,len(T)); 
    if len(T): print(T[T.colnames[:8]])
