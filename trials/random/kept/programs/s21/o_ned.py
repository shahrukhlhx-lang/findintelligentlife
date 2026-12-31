# o_ned.py : NED within 12 arcmin of the glow: anything named a cluster or group, anything with a redshift, any type
from fetch import get; import csv,io
b=get('https://ned.ipac.caltech.edu/tap/sync','raw/ned12.csv','NED today',dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',QUERY="SELECT prefname,prefphytype,ra,dec,z FROM NEDTAP.objdir WHERE CONTAINS(POINT('J2000',ra,dec),CIRCLE('J2000',131.2662,-70.4793,0.2))=1"),tries=3)
if b:
    r=list(csv.DictReader(io.StringIO(b.decode()))); print(len(r),'entries; with type or redshift:'); [print(x) for x in r if x['prefphytype'].strip() or x['z'].strip()][:40]
