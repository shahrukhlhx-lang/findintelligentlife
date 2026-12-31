# b_get.py : all VLASS Quick Look pictures touching the circle, cut to 0.21 degrees around the place (CADC)
import csv,io
from net import get,total
RA,DE=313.9901,10.1302
q=f"""SELECT o.observationID,p.time_bounds_lower,p.dataRelease,a.uri,a.contentLength FROM caom2.Observation o JOIN caom2.Plane p ON o.obsID=p.obsID JOIN caom2.Artifact a ON a.planeID=p.planeID WHERE o.collection='VLASS' AND INTERSECTS(CIRCLE('ICRS',{RA},{DE},0.2),p.position_bounds)=1 AND p.productID LIKE '%quicklook' AND a.uri LIKE '%tt0.subim.fits'"""
b=get('https://ws.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/argus/sync','vlass_ql.csv',release='VLASS at CADC',params=dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',QUERY=q))
R=list(csv.DictReader(io.StringIO(b.decode())))
for r in sorted(R,key=lambda r:r['observationID']):
    print(r['observationID'],r['time_bounds_lower'],r['dataRelease'],r['uri'])
    n=r['uri'].split('/')[-1]
    x=get('https://ws.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/raven/files/'+r['uri'],'ql_'+n,release='VLASS Quick Look, '+r['observationID'],params=dict(CIRCLE=f'{RA} {DE} 0.21'),maxmb=20,bad=lambda b:b[:6]!=b'SIMPLE')
    print('   bytes',len(x) if x else None)
print('MB so far',total()/1e6)
