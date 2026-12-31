# a_avail.py : does ZTF / Legacy DR10 / DECaPS DR2 reach the place; which tables does the Data Lab have
from net import get
RA,DE=265.2357,-48.1063
b=get('https://irsa.ipac.caltech.edu/cgi-bin/ZTF/nph_light_curves','ztf.csv',release='ZTF newest at IRSA',params=dict(POS=f'CIRCLE {RA} {DE} 0.01',FORMAT='CSV')); print('ZTF rows',len(b.decode().splitlines())-1 if b is not None else 'NOT CHECKED')
for l in('ls-dr10','decaps2'):
    b=get('https://www.legacysurvey.org/viewer/cutout.jpg',f'try_{l}.jpg',release=l+' at legacysurvey.org',params=dict(ra=RA,dec=DE,layer=l,pixscale=1,size=256)); 
    if b:
        import io,numpy as np; from PIL import Image; a=np.asarray(Image.open(io.BytesIO(b)).convert('RGB')).astype(float); print(l,len(b),'mean',a.mean((0,1)),'scatter',a.std())
q="SELECT table_name FROM tap_schema.tables WHERE table_name LIKE '%decaps%' OR table_name LIKE 'nsc_dr2%' OR table_name LIKE 'skymapper%' OR table_name LIKE 'ls_dr10%' OR table_name LIKE 'delve%' OR table_name LIKE 'vphas%'"
b=get('https://datalab.noirlab.edu/tap/sync','tables.csv',release='Astro Data Lab',params=dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',QUERY=q)); print(b.decode()[:3000] if b else None)
