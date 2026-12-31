# a_avail.py : is the place covered? Small Legacy Survey picture, and does the catalogue answer (NOIRLab, small question)?
from fetch import get; import io,numpy as np; from PIL import Image
R,D=161.0882,-30.9389
b=get('https://www.legacysurvey.org/viewer/jpeg-cutout','raw/avail_ls.jpg','Legacy Survey DR10',dict(ra=R,dec=D,layer='ls-dr10',pixscale=8,size=180))
if b: a=np.array(Image.open(io.BytesIO(b))); print('Legacy',a.shape,a.mean(),a.std(),'empty share',round(float((a.std(2)==0).mean()),2))
b=get('https://www.legacysurvey.org/viewer/exposures/','raw/avail_exp.html','Legacy Survey DR10',dict(ra=R,dec=D,layer='ls-dr10')); print(len(b or b''))
b=get('https://datalab.noirlab.edu/tap/sync','raw/avail_tractor.csv','LS DR10 at NOIRLab',dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',QUERY=f"SELECT TOP 3 ra,dec,type,flux_r FROM ls_dr10.tractor WHERE q3c_radial_query(ra,dec,{R},{D},0.01)"),timeout=90); print((b or b'')[:300])
