# e_pics.py : pictures: XMM field, zoom on the part inside the circle, colour of the zoom, each source, 30 random places (seed 27), Chandra
import csv,numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from scipy.ndimage import gaussian_filter
from d_detect import xmm,chandra,back,RA,DE,R,cd
S=[r for r in csv.DictReader(open('xsrc.csv'))]; I=[r for r in S if r['in_circle']=='True']
C,E,w,px,pt=xmm(); B=back(C,E,px); cov=E>.02*E.max(); G=np.where(cov,gaussian_filter(C-B,1.5)/np.sqrt(gaussian_filter(B,3)+.02),np.nan)
t=np.linspace(0,2*np.pi,300); cx,cy=w.all_world2pix(RA+R*np.cos(t)/cd,DE+R*np.sin(t),0)
def pos(r): return w.all_world2pix(float(r['ra']),float(r['dec']),0)
fig,ax=plt.subplots(figsize=(14,14)); ax.imshow(G,origin='lower',cmap='gray_r',vmin=-.5,vmax=3); ax.plot(cx,cy,'r'); ax.set_title('Shot 27: XMM-Newton 0.5-4.5 keV, all cameras, (counts-background)/noise, smoothed 6 arcsec; red: circle 0.2 deg'); ax.set_xlabel('pixel (4 arcsec), east left'); ax.set_ylabel('pixel, north up'); fig.tight_layout(); fig.savefig('xmm_field.png',dpi=75); plt.close()
x0,x1,y0,y1=int(cx.min()),int(cx.max()),int(cy.min()),int(cy.max()); 
fig,ax=plt.subplots(figsize=(15,11)); ax.imshow(G,origin='lower',cmap='gray_r',vmin=-.4,vmax=2,interpolation='nearest'); ax.plot(cx,cy,'r')
for r in I:
    if r['obs']=='XMM': x,y=pos(r); ax.add_patch(plt.Circle((x,y),7,fill=False,color='b',lw=.6)); ax.text(x+7,y+5,r['id'],color='b')
ax.set_xlim(180,470); ax.set_ylim(330,560); ax.set_title('Shot 27: XMM, part inside the circle; blue: own sources (numbers of xsrc.csv)'); ax.set_xlabel('pixel (4 arcsec), east left'); ax.set_ylabel('pixel, north up'); fig.tight_layout(); fig.savefig('xmm_zoom.png',dpi=75); plt.close()
ch=[]
for b in((1,2),(3,),(4,5)): c,e,*_=xmm(b); ch.append(np.clip(np.where(cov,gaussian_filter(c-back(c,e,px),1.7)/np.sqrt(gaussian_filter(back(c,e,px),4)+.02),0)/2.2+.1,0,1))
fig,ax=plt.subplots(figsize=(15,11)); ax.imshow(np.dstack(ch),origin='lower'); ax.plot(cx,cy,'w',lw=.5); ax.set_xlim(180,470); ax.set_ylim(330,560); ax.set_title('Shot 27: X-ray colours, red 0.2-1, green 1-2, blue 2-12 keV'); ax.set_xlabel('pixel (4 arcsec), east left'); ax.set_ylabel('pixel, north up'); fig.tight_layout(); fig.savefig('xmm_colour.png',dpi=75); plt.close()
def grid(P,title,out,lab):
    n=len(P); fig,A=plt.subplots(-(-n//6),6,figsize=(15,2.7*-(-n//6)),squeeze=False)
    for a in A.ravel(): a.axis('off')
    for a,(x,y),l in zip(A.ravel(),P,lab):
        a.axis('on'); h=15; i,j=int(round(float(x))),int(round(float(y))); a.imshow(gaussian_filter(C,.8)[max(0,j-h):j+h+1,max(0,i-h):i+h+1],origin='lower',cmap='gray_r',extent=[60,-60,-60,60],vmin=0); a.set_title(l,fontsize=7); a.tick_params(labelsize=6)
    fig.suptitle(title); fig.tight_layout(rect=(0,0,1,.96)); fig.savefig(out,dpi=70); plt.close()
X=[r for r in I if r['obs']=='XMM']; grid([pos(r) for r in X],'Shot 27: XMM sources in the circle, counts 0.5-4.5 keV, smoothed 3 arcsec, offsets in arcsec (east left)','xmm_src.png',[f"{r['id']}: {r['sigma']} s, el {r['elong']}+-{r['e_elong']}" for r in X])
g=np.random.default_rng(27); L=[]
while len(L)<30:
    u,v=g.uniform(-R,R,2); x,y=w.all_world2pix(RA+u/cd,DE+v,0)
    if np.hypot(u,v)<R and 0<=x<C.shape[1] and 0<=y<C.shape[0] and cov[int(y),int(x)]: L.append((x,y,RA+u/cd,DE+v))
W=csv.writer(open('random_places.csv','w')); W.writerow(['n','ra','dec']); [W.writerow([i,round(l[2],5),round(l[3],5)]) for i,l in enumerate(L,1)]
grid([l[:2] for l in L],'Shot 27: 30 random places (seed 27) in the XMM part of the circle, offsets in arcsec','xmm_rnd.png',[f'rnd {i}' for i in range(1,31)])
fig,ax=plt.subplots(figsize=(13,13)); c,e,wc,p,_=chandra(10383); ax.imshow(gaussian_filter(c,2),origin='lower',cmap='gray_r',vmin=0,vmax=.25); a,b=wc.all_world2pix(RA+R*np.cos(t)/cd,DE+R*np.sin(t),0); ax.plot(a,b,'r'); ax.set_xlim(0,c.shape[1]); ax.set_ylim(0,c.shape[0]); ax.set_title('Shot 27: Chandra 10383 (2008), 0.5-7 keV, smoothed 4 arcsec; red: circle'); ax.set_xlabel('pixel (2 arcsec)'); ax.set_ylabel('pixel'); fig.tight_layout(); fig.savefig('chandra.png',dpi=70)
