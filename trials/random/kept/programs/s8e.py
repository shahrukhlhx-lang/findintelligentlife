import glob,io,numpy as np,warnings; warnings.filterwarnings('ignore'); from astropy.io import fits; from astropy.wcs import WCS; from scipy import ndimage as nd; import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
def op(f): h=fits.open(io.BytesIO(open(f,'rb').read()+b'\0'*400000),ignore_missing_end=True); return h[1].data.astype(float),h[1].header,h[2].data,h[2].header
h=op(sorted(glob.glob('s8/c/D1*'))[0])[3]; print([(c[0],c[1],c[2][:60]) for c in h.cards if c[0].startswith('MP_') or 'FLAG' in str(c[2]).upper()][:25])
P=[]
for b in 'D1','D6':
  for f in sorted(glob.glob(f's8/c/{b}*')):
    im,hd,fl,_=op(f); bad=(fl&~(1<<21)&~(1<<4))!=0; bad|=~np.isfinite(im); lab,n=nd.label(bad); 
    if not n: continue
    a=nd.sum(bad,lab,range(1,n+1)); 
    for k in np.argsort(-a)[:1]:
        if 14<a[k]<400: y,x=nd.center_of_mass(lab==k+1); r,d=WCS(hd).all_pix2world(x,y,0); v=fl[lab==k+1]; print(f[7:],'size %d'%a[k],'sky %.4f %.4f'%(r,d),'detector %.0f %.0f'%(x-hd['CRPIX1A']+1,y-hd['CRPIX2A']+1),'bits',[q for q in range(32) if (v>>q&1).mean()>.3],'peak %.1f'%np.nanmax(im[lab==k+1])); P.append((f,x,y,im))
f=[f for f in glob.glob('s8/c/D2_60933*')]; print(f); im,hd,fl,_=op(f[0]); print('D2 glow rows median',np.round(np.nanmedian(im,1)[::10],2),'det y0 %.0f'%(-hd['CRPIX2A']+1), hd.get('DATE-AVG'))
z=np.load('s8/cube.npz'); i=[k for k in range(len(z['T'])) if z['B'][k]==2 and abs(z['T'][k]-60933.58)<.02]
for k in i: l=z['L'][k].ravel(); o=z['O'][k].ravel(); [print('T%.3f'%z['T'][k],'lam %.3f'%c,'median %.3f'%np.nanmedian(o[abs(l-c)<.004])) for c in np.arange(l.min(),l.max(),.008) if np.isfinite(o[abs(l-c)<.004]).any()]
for k in np.flatnonzero(z['B']==2): print('%.3f'%z['T'][k],'min lam %.3f max %.3f'%(z['L'][k].min(),z['L'][k].max()),'p5-95 rowspread %.2f'%np.subtract(*np.nanpercentile(np.nanmedian(z['O'][k],1),[95,5])))
