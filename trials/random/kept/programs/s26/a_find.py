# a_find.py : which VLASS pictures cover the place (CADC TAP)
from net import get
q="""SELECT o.observationID,p.productID,p.time_bounds_lower,p.time_bounds_upper,p.publisherID,a.uri,a.contentLength,p.dataRelease FROM caom2.Observation o JOIN caom2.Plane p ON o.obsID=p.obsID JOIN caom2.Artifact a ON a.planeID=p.planeID WHERE o.collection='VLASS' AND CONTAINS(POINT('ICRS',313.9901,10.1302),p.position_bounds)=1"""
b=get('https://ws.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/argus/sync','vlass_list.csv',release='VLASS at CADC',params=dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',QUERY=q))
print(b.decode() if b else b)
