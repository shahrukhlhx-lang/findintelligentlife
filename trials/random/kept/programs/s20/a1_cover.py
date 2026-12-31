# a1_cover.py : does the Legacy Survey (DR10) have a picture here? asks a small picture at the middle and 4 places 0.12 deg away; also DECaPS2 for later
from net import *; import io,numpy as np; from PIL import Image
RA,DE=133.2220,-55.1530
for l in('ls-dr10','ls-dr9'):
    for a,b in((0,0),(.12,0),(-.12,0),(0,.12),(0,-.12)):
        x=get('https://www.legacysurvey.org/viewer/cutout.jpg',dict(ra=RA+a/np.cos(np.radians(DE)),dec=DE+b,layer=l,pixscale=1,size=120),f'raw/cover_{l}_{a}_{b}.jpg',l,'is there a picture',tries=2,timeout=60); im=np.asarray(Image.open(io.BytesIO(x)).convert('L')) if x else np.zeros((2,2)); print(l,a,b,'spread of grey %.1f'%im.std(),'mean %.1f'%im.mean())
