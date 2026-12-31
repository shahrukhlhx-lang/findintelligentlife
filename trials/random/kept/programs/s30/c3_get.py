# c3_get.py : replaces the second half of c_get.py: JPG colour pictures (y,i,g and z,r,g) and all single measurements (DR2 detection table) of the 30 extremes; JPG of 30 randoms; upper halves of pieces 4-6
import csv
from net import get,total
P=list(csv.DictReader(open('picks.csv'))); F={}
for l in[l.split() for l in open('raw/ps1_files_all.txt').read().splitlines()[1:]]: F.setdefault((l[2],l[3]),{})[l[4]]=l[7]
F={(round(float(a),5),round(float(b),5)):v for (a,b),v in F.items()}; U='https://ps1images.stsci.edu/cgi-bin/fitscut.cgi'; J=lambda b:b[:2]!=b'\xff\xd8'
def jpg(n,a,d,s,o,f,c): return get(U,n+'.jpg',release='Pan-STARRS DR2 stack',params=dict(ra=a,dec=d,size=s,output_size=o,format='jpg',red=f[c[0]],green=f[c[1]],blue=f[c[2]],asinh='True',autoscale=99.5),bad=J)
for k in(4,5,6):
    a=[x for x in open('c_get.py').read().split('\n') if 0]; import numpy as np
    ra=round(91.7855-((k-1)%3-1)*.1334/np.cos(np.radians(-15.197)),5); jpg(f'piece{k}b',ra,-15.197,1920,960,{b:f'/rings.v3.skycell/0988/020/rings.v3.skycell.0988.020.stk.{b}.unconv.fits' for b in'grizy'},'yig')
for p in P:
    n,a,d=int(p['n']),float(p['ra']),float(p['dec']); f=F[(a,d)]; jpg(f'p{n}',a,d,120,360,f,'yig')
    if n<=30:
        jpg(f'p{n}zrg',a,d,120,360,f,'zrg')
        get('https://catalogs.mast.stsci.edu/api/v0.1/panstarrs/dr2/detection.csv',f'det{n}.csv',release='Pan-STARRS DR2 detection',params=dict(objID=p['objID'],pagesize=1000,columns='[obsTime,filterID,psfFlux,psfFluxErr,psfQfPerfect,ra,dec,infoFlag,infoFlag2,imageID]'))
print('MB',total()/1e6)
