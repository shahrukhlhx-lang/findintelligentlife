# f_scosmos.py : shot 14: SuperCOSMOS (Edinburgh, another scanning machine): UK Schmidt red and infrared, and the ESO red plate, 1.5 arcmin around each odd place; then JPL again with a small box
import sys,re,io; sys.path.insert(0,'../s11'); from lib import *; from astropy.io import fits; import numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; import gzip
O=[('bar','08 49 48.57 -63 58 14.5'),('disc','08 50 28.76 -64 01 26.3'),('arc','08 49 33.45 -64 13 42.3')]
fig,ax=plt.subplots(3,4,figsize=(17,12.5))
for i,(n,c) in enumerate(O):
    for j,b in enumerate('JRIE'):
        a=ax[i,j]; f=get(14,'http://www-wfau.roe.ac.uk/sss/cgi-bin/pixel.cgi',f'sss_{n}_{b}.html',dict(coords=c,equinox='2',size='2',waveband=b,gif='0'),post=True,release='SuperCOSMOS',timeout=100,tries=2)
        if not f: continue
        t=f.read_text(errors='replace'); u=re.findall(r'(?:href|src)="?([^" >]+fits[^" >]*)',t,re.I)
        if not u: print(n,b,'no file:',re.sub('<[^>]*>',' ',t)[:200].replace('\n',' ')); continue
        u=u[0] if u[0].startswith('http') else 'http://www-wfau.roe.ac.uk'+u[0]; g=get(14,u,f'sss_{n}_{b}.fits',release='SuperCOSMOS',timeout=100,tries=2)
        if not g: continue
        d=g.read_bytes(); d=gzip.decompress(d) if d[:2]==b'\x1f\x8b' else d; h=fits.open(io.BytesIO(d))[0]; x=h.data.astype(float); s=2*60/x.shape[0]; e=x.shape[0]*s/2; a.imshow(x,origin='lower',cmap='gray_r',vmin=np.percentile(x,1),vmax=np.percentile(x,99.7),extent=(e,-e,-e,e)); a.set_xlim(30,-30); a.set_ylim(-30,30); H=h.header; a.set_title(f"{n} {b} {H.get('PLATENUM','')} {H.get('DATE-OBS',H.get('EPOCH',''))}",fontsize=8); print(n,b,x.shape,[(k,H.get(k)) for k in('SURVCODE','PLATENUM','DATE-OBS','EPOCH','EMULSION','FILTER','TELESCOP')])
plt.suptitle('Shot 14: SuperCOSMOS scans (negative, arcsec); J, R, I UK Schmidt, E ESO Schmidt'); plt.tight_layout(); plt.savefig('sss.png',dpi=55)
f=get(14,'https://ssd-api.jpl.nasa.gov/sb_ident.api','jpl2.json',{'mpc-code':'413','obs-time':'1991-01-20_15:10:00','fov-ra-center':'08-49-48.6','fov-dec-center':'M63-58-14','fov-ra-hwidth':'0.1','fov-dec-hwidth':'0.05','vmag-lim':'21','two-pass':'true','suppress-first-pass':'true'},release='JPL sb_ident, live',timeout=170,tries=2); print(f and f.read_text()[:1200])
