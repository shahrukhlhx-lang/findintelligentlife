import glob,io,numpy as np,warnings; warnings.filterwarnings('ignore'); from astropy.io import fits; from astropy.wcs import WCS
def op(f): h=fits.open(io.BytesIO(open(f,'rb').read()+b'\0'*400000),ignore_missing_end=True); return h[1].data.astype(float),h[1].header,h[2].data,h[2].header
im,hd,fl,fh=op(sorted(glob.glob('s8/c/D1*'))[0]); print([(c[0],str(c[1])[:70],c[2][:40]) for c in fh.cards if c[0] in('COMMENT','HISTORY') or 'BIT' in c[0] or 'MP' in c[0]][:40])
for f in sorted(glob.glob('s8/c/*')):
    im,hd,fl,_=op(f); b=(fl>>20)&1; x,y=WCS(hd).all_world2pix(289.0613,-44.8195,0); x,y=int(round(float(x))),int(round(float(y))); c=b[max(0,y-4):y+5,max(0,x-4):x+5]
    if b.sum(): yy,xx=np.nonzero(b); r,d=WCS(hd).all_pix2world(xx.mean(),yy.mean(),0); print(f[5:-5],'bit20 total',b.sum(),'near place',c.sum(),'mean pos %.4f %.4f'%(r,d),'im %.3f'%np.nanmedian(im[b>0]))
