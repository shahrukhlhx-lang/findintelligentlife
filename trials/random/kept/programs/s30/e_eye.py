# e_eye.py : eye.csv, one line for each of the 60; share of the circle that my pieces really show; place in the ranking
import csv,numpy as np
from PIL import Image
D={1:('blue star','single, round, clean'),2:('blue star','single, round, clean; next star 10 arcsec away'),3:('red star','single, round, clean, reddest of all'),4:('blue star','single, faint'),5:('blue star','single, clean'),6:('beside overexposed star','8 arcsec from a burnt-out star; hardly anything to see at the place itself'),7:('blue star','single'),8:('red star','single, clean'),9:('red star','single'),10:('blue star','single; a dark stripe runs through in one colour'),11:('pair','slightly long, two bright stars touch; third star 6 arcsec away'),16:('pair','two red stars, 1.5 arcsec apart'),22:('ordinary star','red neighbour 4 arcsec south'),24:('ordinary star','looks normal; catalogue z rests on one measurement'),27:('red star','small beside two bright stars'),30:('red star','blue-white neighbour 5 arcsec west')}
RN={38:'beside the rays of a bright star',41:'bright neighbour',47:'neighbour touches',57:'pair, green stripe near by',43:'dark stripe near by'}
P=list(csv.DictReader(open('picks.csv'))); W=csv.writer(open('eye.csv','w')); W.writerow('n ra dec class reason'.split()); c={}
for p in P:
    n=int(p['n']); k=D.get(n) or (('red star' if float(p['g-i'])>2 else 'ordinary star','single, round') if n<=30 else ('ordinary star',RN.get(n,'single, round'))); W.writerow([n,p['ra'],p['dec'],*k]); q=('extreme' if n<=30 else 'random',k[0]); c[q]=c.get(q,0)+1
print(c)
seen=tot=0
for k in range(9):
    a=np.asarray(Image.open(f'raw/piece{k+1}.jpg').convert('RGB')).min(2)<=250; e0,n0=-(k%3-1)*480.2,(1-k//3)*480.2
    try: b=np.asarray(Image.open(f'raw/piece{k+1}b.jpg').convert('RGB')).min(2)<=250; b[400:]=False; a=a|b
    except FileNotFoundError: pass
    a=np.array([[a[j:j+20,i:i+20].mean()>.5 for i in range(0,960,20)] for j in range(0,960,20)]); y,x=np.mgrid[:48,:48]; ins=np.hypot(e0+240-(x+.5)*10,n0+240-(y+.5)*10)<720; tot+=ins.sum(); seen+=(a&ins).sum()
print('part of the circle in my pictures %.0f %%'%(100*seen/tot))
