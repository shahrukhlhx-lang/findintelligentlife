# b2b_panels.py : g and r pictures of single DECam exposures (Legacy viewer) at odd thing 1, by date; light of the point against the star 13 arcsec south of it, both in the same picture (these are screen pictures with an unknown brightness scale, so only a rough comparison)
from net import *; import re,io,numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from PIL import Image
t=(HERE/'raw/second/odd1_exposures.html').read_text(); O=[]
C=dict(re.findall(r'exposure_panels/ls-dr10/(\d+)/(\w+)/',t))
for m in re.finditer(r'decam (\w) (\d+) .*?observed (\d{4}-\d\d-\d\d)',t,re.S):
    if m[1] in 'gr': O.append((m[3],m[1],m[2],C[m[2]]))
O=sorted(set(O)); f,a=plt.subplots(3,6,figsize=(24,12)); [x.axis('off') for x in a.flat]
for (d,b,e,c),ax in zip(O,a.flat):
    time.sleep(.5); x=get(f'https://a.legacysurvey.org/viewer/exposure_panels/ls-dr10/{e}/{c}/',{'ra':54.4435,'dec':-44.4182,'size':100,'kind':'image'},f'raw/second/panel_{e}_{c}.img','Legacy viewer, DECam single exposure','picture',tries=2,timeout=60)
    if not x: print(d,b,'no answer'); continue
    im=np.asarray(Image.open(io.BytesIO(x)).convert('L')).astype(float); s=im.shape[0]; ax.axis('on'); ax.imshow(im,cmap='gray'); ax.set_title(f'DECam {b} {d} exposure {e}'); ax.set_xlabel('pixel (0.26 arcsec), on the camera'); m=np.median(im); cy=cx=s//2; k=s//12; P=(im[cy-k:cy+k+1,cx-k:cx+k+1]-m).sum(); print(d,b,e,'size',im.shape,'sky',m,'highest at the point',im[cy-k:cy+k+1,cx-k:cx+k+1].max(),'sum over sky %.0f'%P)
plt.tight_layout(); plt.savefig('b2b_panels.png',dpi=45)
