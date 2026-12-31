# c_get.py : Pan-STARRS stack pictures: 9 colour pieces of the circle (y,i,g), small colour pictures of the 60 picks, FITS in g r i z y for the 30 extremes
import csv,io,numpy as np
from net import get,total
RA,DE=91.7855,-15.1970; cd=np.cos(np.radians(DE)); P=list(csv.DictReader(open('picks.csv')))
X=[(f'piece{k+1}',round(RA-(k%3-1)*.1334/cd,5),round(DE+(1-k//3)*.1334,5)) for k in range(9)]+[('p'+p['n'],float(p['ra']),float(p['dec'])) for p in P]
bd='xxBOUNDxx'; body=''.join(f'--{bd}\r\nContent-Disposition: form-data; name="{k}"\r\n\r\n{v}\r\n' for k,v in(('filters','grizy'),('type','stack')))+f'--{bd}\r\nContent-Disposition: form-data; name="file"; filename="list.txt"\r\nContent-Type: text/plain\r\n\r\n'+'\n'.join(f'{a} {b}' for _,a,b in X)+f'\r\n--{bd}--\r\n'
b=get('https://ps1images.stsci.edu/cgi-bin/ps1filenames.py','ps1_files_all.txt',release='Pan-STARRS DR2 stack pictures',data=body.encode(),headers={'Content-Type':'multipart/form-data; boundary='+bd}); L=[l.split() for l in b.decode().splitlines()]; h=L[0]; F={}
for l in L[1:]: d=dict(zip(h,l)); F.setdefault((round(float(d['ra']),5),round(float(d['dec']),5)),{})[d['filter']]=d['filename']
print('places with files',len(F)); U='https://ps1images.stsci.edu/cgi-bin/fitscut.cgi'
for n,a,d in X:
    f=F.get((a,d)); 
    if not f: print(n,'no files'); continue
    s,o=(1920,960) if n[1]=='i' else (120,360)
    get(U,n+'.jpg',release='Pan-STARRS DR2 stack',params=dict(ra=a,dec=d,size=s,output_size=o,format='jpg',red=f['y'],green=f['i'],blue=f['g'],asinh='True',autoscale=99.5),bad=lambda b:b[:2]!=b'\xff\xd8')
    if n[0]=='p' and n[1]!='i' and int(n[1:])<=30:
        for c in'grizy': get(U,f'{n}_{c}.fits',release='Pan-STARRS DR2 stack',params=dict(ra=a,dec=d,size=240,format='fits',red=f[c]),bad=lambda b:b[:6]!=b'SIMPLE')
print('MB',total()/1e6)
