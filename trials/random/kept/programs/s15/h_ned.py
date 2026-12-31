# h_ned.py : NED asked again for shots 12 and 15. The error 400 before was my own mistake (a column that NED does not have)
import sys; sys.path.insert(0,'../s11'); from lib import *
for n,k,r,d,s in ((12,'needle',334.01163,64.84191,10),(15,'1',41.16670,1.75789,5),(15,'2',41.28674,1.76654,5),(15,'3',41.26321,1.74944,5)):
    f=get(n,'https://ned.ipac.caltech.edu/tap/sync',f'ned2_{k}.csv',dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',QUERY=f"SELECT prefname,ra,dec,z FROM NEDTAP.objdir WHERE CONTAINS(POINT('J2000',ra,dec),CIRCLE('J2000',{r},{d},{s/3600}))=1"),release='NED, live',timeout=90); print(n,k,f.read_text() if f else 'NOT CHECKED')
