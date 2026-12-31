# f_blobs.py : finds blobs of photons, measures them, draws all pictures. Output blobs.csv, pic_*.png
import numpy as np,csv,pathlib
from scipy.ndimage import gaussian_filter,convolve,maximum_filter
from scipy.stats import poisson
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
H=pathlib.Path(__file__).parent; e=np.load(H/'field.npz'); R,D=131.0582,-70.4024; rng=np.random.default_rng(21)
x=(e['RA']-R)*np.cos(np.radians(D))*3600; y=(e['DEC']-D)*3600; E=e['PI']/1000; T=e['TIME']; ok=(E>=.2)&(E<=5); x,y,E,T=x[ok],y[ok],E[ok],T[ok]
P=4; b=np.arange(-828,829,P); c=(b[1:]+b[:-1])/2; I=np.histogram2d(y,x,[b,b])[0]
g=np.arange(-32,33)*P; X,Y=np.meshgrid(g,g); r=np.hypot(X,Y); A=(r<=30)*1.; B=((r>60)&(r<=120))*1.; f=A.sum()/B.sum()
n=convolve(I,A,mode='constant'); m=convolve(I,B,mode='constant'); one=convolve(np.ones_like(I),B,mode='constant')
m=m*B.sum()/np.maximum(one,1)*f; p=poisson.sf(n-1,np.maximum(m,.1)); L=-np.log10(np.maximum(p,1e-300)); S=L+n*1e-6
CX,CY=np.meshgrid(c,c); pk=(S==maximum_filter(S,size=17))&(p<1e-5)&(np.hypot(CX,CY)<720)
out=[]
def shape(dx,dy): # moments inside 60", minus flat background is not subtracted; same for the comparison
    q=np.cov(np.vstack([dx,dy])); w=np.sqrt(np.linalg.eigvalsh(q)); return w[1],w[0]
s=np.unique(np.round((np.sort(T)-T.min())/14400).astype(int)); print('photons',len(x),'of', 'scans (4 h) with photons',len(s),'days',(T.max()-T.min())/86400)
sc=np.round((T-T.min())/14400).astype(int)
for i,j in zip(*np.where(pk)):
    x0,y0=c[j],c[i]
    for _ in range(3):
        k=np.hypot(x-x0,y-y0)<30; x0,y0=x[k].mean(),y[k].mean()
    k=np.hypot(x-x0,y-y0)<60; dx,dy=x[k]-x0,y[k]-y0; a,bb=shape(dx,dy); bs=[shape(dx[z],dy[z]) for z in (rng.integers(0,k.sum(),k.sum()) for _ in range(1000))]
    bg=m[i,j]; k3=np.hypot(x-x0,y-y0)<30; N=k3.sum(); med=np.median(np.hypot(x[k3]-x0,y[k3]-y0)); cs=np.bincount(sc[k3],minlength=1)
    out.append(dict(ra=round(R+x0/3600/np.cos(np.radians(D)),5),dec=round(D+y0/3600,5),x=round(x0,1),y=round(y0,1),n30=int(N),bg30=round(bg,2),logp=round(L[i,j],1),poserr=round(np.hypot(dx,dy)[:].std()/np.sqrt(max(N-bg,1)),1),major=round(a,1),e_major=round(np.std([q[0] for q in bs]),1),minor=round(bb,1),e_minor=round(np.std([q[1] for q in bs]),1),ratio=round(a/bb,2),e_ratio=round(np.std([q[0]/q[1] for q in bs]),2),half=round(med,1),hard=round(float((E[k3]>2.3).mean()),2),soft=round(float((E[k3]<.6).mean()),2),scans=int((cs>0).sum()),maxscan=int(cs.max())))
out.sort(key=lambda o:-o['logp'])
with open(H/'blobs.csv','w',newline='') as fo: w=csv.DictWriter(fo,out[0].keys()); w.writeheader(); w.writerows(out)
print(open(H/'blobs.csv').read())
bands=[(.2,5),(.2,.6),(.6,1),(1,2.3),(2.3,5)]; fig,ax=plt.subplots(2,3,figsize=(18,12)); ax=ax.ravel()
for a,(l,h) in zip(ax,bands):
    q=(E>=l)&(E<h); J=gaussian_filter(np.histogram2d(y[q],x[q],[b,b])[0],3); a.imshow(J,origin='lower',extent=[-828,828,-828,828],cmap='inferno',vmax=np.percentile(J,99.7)); a.set_title(f'shot 21, eROSITA eRASS1, {l}-{h} keV, {q.sum()} photons'); a.set_xlabel('offset RA*cos(dec), arcsec (east to the right)'); a.set_ylabel('offset dec, arcsec'); a.add_patch(plt.Circle((0,0),720,fill=False,color='c'))
for z,o in enumerate(out): ax[0].text(o['x'],o['y'],str(z+1),color='lime',fontsize=9)
ax[5].plot((T-T.min())/86400,y,'k,'); ax[5].set_xlabel('days since first photon'); ax[5].set_ylabel('offset dec, arcsec'); ax[5].set_title('place against time, all photons')
plt.tight_layout(); plt.savefig(H/'pic_field.png',dpi=70); plt.close()
cut=[(str(i+1),o['x'],o['y']) for i,o in enumerate(out)]
if len(cut)>30: cut=[cut[i] for i in sorted(rng.choice(len(cut),30,replace=False))]
while len(cut)<30:
    a,d=np.sqrt(rng.random())*720,rng.random()*2*np.pi; cut.append(('empty',a*np.cos(d),a*np.sin(d)))
fig,ax=plt.subplots(5,6,figsize=(21,18))
for a,(t,x0,y0) in zip(ax.ravel(),cut):
    k=(abs(x-x0)<120)&(abs(y-y0)<120); J=gaussian_filter(np.histogram2d(y[k]-y0,x[k]-x0,[np.arange(-120,121,4)]*2)[0],2.5); a.imshow(J,origin='lower',extent=[-120,120,-120,120],cmap='gray_r'); a.scatter(x[k]-x0,y[k]-y0,s=7,c=E[k],cmap='jet',vmin=.2,vmax=2.5); a.set_title(f'{t} at {x0:.0f},{y0:.0f} arcsec: {k.sum()} photons'); a.set_xlabel('arcsec'); a.set_ylabel('arcsec')
plt.tight_layout(); plt.savefig(H/'pic_cuts.png',dpi=60); plt.close()
with open(H/'cuts.csv','w') as fo: fo.write('name,x_arcsec,y_arcsec\n'+''.join(f'{t},{a:.1f},{d:.1f}\n' for t,a,d in cut))
