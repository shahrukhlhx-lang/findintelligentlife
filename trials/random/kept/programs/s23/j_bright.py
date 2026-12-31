# j_bright.py : how many of the picked stars of kinds a, b, c have a star brighter than G 14 within 15 arcsec, and the same for all used stars; and the ZTF effect
import csv,pathlib,numpy as np
from scipy.spatial import cKDTree
H=pathlib.Path(__file__).parent; S=[(float(r['ra']),float(r['dec']),float(r['phot_g_mean_mag'] or 99)) for r in csv.DictReader(open(H/'raw/gaia3.csv'))]; f=np.cos(np.radians(-12.33))*3600; b=cKDTree([(a*f,d*3600) for a,d,g in S if g<14])
for n in ('pick.csv','table.csv'):
    for k in 'abcd': q=[r for r in csv.DictReader(open(H/n)) if r['kind'][0]==k]; d=np.array([b.query((float(r['ra'])*f,float(r['dec'])*3600),k=2)[0] for r in q]); d=np.where(d[:,0]<.3,d[:,1],d[:,0]); print(n,k,'with a star brighter than 14 within 15":',(d<15).sum(),'of',len(q))
d=b.query([(a*f,c*3600) for a,c,g in S],k=1)[0]; print('all stars',(d<15).sum(),'of',len(S),round(100*(d<15).mean(),1),'%')
