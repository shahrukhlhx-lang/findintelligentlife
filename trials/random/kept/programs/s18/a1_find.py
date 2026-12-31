# a1_find.py : which VLASS pictures (CADC) and which RACS sources (CASDA) lie at the place
from net import *; import csv,io
RA,DE=253.3258,-31.7403
b=get('https://ws.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/argus/sync',dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',QUERY=f"SELECT Observation.observationID, Plane.productID, Plane.time_bounds_lower, Plane.calibrationLevel, Plane.publisherID FROM caom2.Plane AS Plane JOIN caom2.Observation AS Observation ON Plane.obsID = Observation.obsID WHERE Observation.collection='VLASS' AND INTERSECTS(CIRCLE('ICRS',{RA},{DE},0.2),Plane.position_bounds)=1"),'raw/cadc.csv','VLASS at CADC today','picture list',timeout=150)
print((b or b'no answer').decode()[:3500])
b=get('https://casda.csiro.au/casda_vo_tools/tap/sync',dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',QUERY="SELECT table_name,description FROM TAP_SCHEMA.tables WHERE table_name LIKE '%racs%'"),'raw/casda_tables.csv','CASDA today','table list',timeout=100)
print((b or b'no answer').decode()[:4000])
