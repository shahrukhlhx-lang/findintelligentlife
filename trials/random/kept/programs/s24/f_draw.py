# f_draw.py : one full cut-out of each detector, 30 random stars and the 7 stars of kind a: SPHEREx light against the light expected from 2MASS and WISE; close-ups; the extra point
import csv,io,pathlib,numpy as np,random,warnings; warnings.filterwarnings('ignore')
from astropy.io import fits; from astropy.wcs import WCS
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
H=pathlib.Path(__file__).resolve().parent; M=list(csv.DictReader(open(H/'meas.csv'))); S={r['star']:r for r in csv.DictReader(open(H/'stars.csv'))}; C=list(csv.DictReader(open(H/'cuts.csv'))); rng=random.Random(24)
def im(f): h=fits.open(io.BytesIO((H/f).read_bytes()+b'\0'*4000000),ignore_missing_end=True); return h[1].data.astype(float),WCS(h[1].header),h[2].data
fig,ax=plt.subplots(1,4,figsize=(28,7.5))
for a,d in zip(ax,('D2','D3','D4','D6')):
    c=[x for x in C if x['det']==d][5]; I,w,_=im(c['file']); m=np.nanmedian(I); a.imshow(I,origin='lower',cmap='gray',vmin=m-.05,vmax=m+np.nanpercentile(I-m,98.5)); a.set_title(f"shot 24 SPHEREx {d} {c['obs_id']}, MJD {c['mjd'][:9]}"); a.set_xlabel('pixel (6.15 arcsec)')
    for k in {r[1] for r in [(x['kind'],x['star']) for x in csv.DictReader(open(H/'stars.csv'))] if 'a' in r[0]}: x,y=w.all_world2pix(float(S[k]['ra']),float(S[k]['dec']),0); a.plot(x,y,'o',mfc='none',mec='r',ms=12)
plt.tight_layout(); plt.savefig(H/'pic_fields.png',dpi=45); plt.close()
kinda=[]; [kinda.append(r['star']) for r in csv.DictReader(open(H/'stars.csv')) if 'a' in r['kind'] and r['star'] not in kinda]
al=sorted({m['star'] for m in M},key=int); rd=sorted(rng.sample(al,30),key=int)
def sed(L,name,ttl):
    r=-(-len(L)//6); fig,ax=plt.subplots(r,6,figsize=(30,4*r),squeeze=False)
    for a,k in zip(ax.ravel(),L):
        q=[m for m in M if m['star']==k]; f=lambda c:np.array([float(m[c]) for m in q]); e=np.where(np.array(f('mjd'))>60900,'r','b'); a.errorbar(f('um'),f('microJy')/1e3,f('err')/1e3,fmt='none',ecolor='.6'); a.scatter(f('um'),f('microJy')/1e3,c=e,s=14); a.plot(f('um'),f('expected')/1e3,'k_',ms=9); a.set_title(f"{S[k]['ra']} {S[k]['dec']} W1 {S[k]['W1']}"); a.set_xlabel('micrometre'); a.set_ylabel('milliJansky'); a.set_ylim(0,1.3*np.nanpercentile(np.r_[f('microJy'),f('expected')],97)/1e3)
    fig.suptitle(ttl); plt.tight_layout(); plt.savefig(H/name,dpi=45); plt.close()
sed(rd,'pic_random30.png','shot 24, 30 random stars: points SPHEREx (blue spring 2025, red later), dashes expected from 2MASS and WISE'); sed(kinda,'pic_kind_a.png','shot 24, stars that differ from 2MASS and WISE')
fig,ax=plt.subplots(len(kinda)+1,4,figsize=(16,4*len(kinda)+4)); P=[(float(S[k]['ra']),float(S[k]['dec'])) for k in kinda]+[(141.8311,-27.9569)]
for a,(r,d) in zip(ax,P):
    for b,D in zip(a,('D2','D3','D4','D6')):
        Q=[]; 
        for c in [x for x in C if x['det']==D]:
            I,w,F=im(c['file']); x,y=[int(round(float(v))) for v in w.all_world2pix(r,d,0)]
            if 10<=x<I.shape[1]-10 and 10<=y<I.shape[0]-10: Q.append(I[y-10:y+11,x-10:x+11]-np.nanmedian(I[y-10:y+11,x-10:x+11]))
        b.imshow(np.nanmedian(Q,0),origin='lower',extent=[-64.6,64.6]*2,cmap='gray'); b.plot(0,0,'r+'); b.set_title(f'{r} {d} {D}, middle of {len(Q)}',fontsize=9); b.set_xlabel('arcsec along the detector')
plt.tight_layout(); plt.savefig(H/'pic_close.png',dpi=40); print(kinda,len(al))
