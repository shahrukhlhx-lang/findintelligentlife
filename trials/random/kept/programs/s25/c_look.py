# c_look.py : points of light in the Legacy Survey field picture against Gaia DR3. Output table.csv, pick.csv, random30.csv, pic_overview.png, pic_field.png
import csv,pathlib,numpy as np; from scipy.spatial import cKDTree; from scipy.ndimage import gaussian_filter,maximum_filter,median_filter
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from PIL import Image
H=pathlib.Path(__file__).resolve().parent; R,D=161.0882,-30.9389; rng=np.random.default_rng(25); f=np.cos(np.radians(D))*3600; fl=lambda x:float(x) if x not in('','null') else np.nan
A=list(csv.DictReader(open(H/'raw/gaia3.csv'))); a=lambda k:np.array([fl(r[k]) for r in A]); X=(a('ra')-R)*f; Y=(a('dec')-D)*3600; G,C,ru=a('phot_g_mean_mag'),a('bp_rp'),a('ruwe'); T=cKDTree(np.c_[X,Y]); nna=T.query(np.c_[X,Y],k=2)[0][:,1]
# correct for the curved grid (tangent plane): x scales with cos(dec) of the star
X=X*np.cos(np.radians(a('dec')))/np.cos(np.radians(D)); P=np.asarray(Image.open(H/'raw/field.jpg')).astype(float)[::-1]; n=P.shape[0]; h=(n-1)/2; I=P.mean(2); bg=median_filter(I[::2,::2],31).repeat(2,0).repeat(2,1); I0=I-bg; S=gaussian_filter(I0,1.0); sd=1.4826*np.median(abs(S-np.median(S)))
pk=(S==maximum_filter(S,5))&(S>8*sd); v,u=np.where(pk); g=np.arange(-6,7); gx,gy=np.meshgrid(g,g); ok=(u>7)&(u<n-8)&(v>7)&(v<n-8); u,v=u[ok],v[ok]
def meas(u,v):
    s=I0[v-6:v+7,u-6:u+7]; q=np.hypot(gx,gy); w=np.exp(-q**2/4)*np.clip(s,0,None); t=w.sum(); x,y=(w*gx).sum()/t,(w*gy).sum()/t; return h-(u+x),(v+y)-h,s[q<=3].sum(),s[q<=5].sum()/max(s[q<=2].sum(),1),(P[v-1:v+2,u-1:u+2].min(2)>250).sum()
Q=np.array([meas(*p) for p in zip(u,v)]); tq=cKDTree(Q[:,:2])
for _ in range(3): d,j=tq.query(np.c_[X,Y]); k=(d<1.5)&(G<19); X=X+np.median(Q[j[k],0]-X[k]); Y=Y+np.median(Q[j[k],1]-Y[k])
print('points of light in the picture',len(Q),'; noise',round(sd,2)); T=cKDTree(np.c_[X,Y]); d,j=tq.query(np.c_[X,Y]); e2,g2=T.query(Q[:,:2]); inA=np.hypot(X,Y)<720; inQ=np.hypot(Q[:,0],Q[:,1])<720; use=inA&(ru<=1.4)&(nna>.5)
print('Gaia in circle',inA.sum(),'thrown out: RUWE or none',(inA&~(ru<=1.4)).sum(),'neighbour',(inA&(ru<=1.4)&(nna<=.5)).sum(),'used',use.sum(),'; points of light in circle',inQ.sum(),'; median distance of matches',round(np.median(d[use&(d<2)]),2))
F=Q[j,2]; W=Q[j,3]; full=Q[j,4]>0; m=use&(d<1.5)&~full&(F>0); nq=tq.query(Q[:,:2],k=2)[0][:,1][j]; lf=np.log10(np.where(F>0,F,np.nan)); cc=np.where(np.isfinite(C),C,np.nanmedian(C))
def fit(y,k,deg=4):
    k=k.copy(); A_=np.c_[[lf**q for q in range(deg+1)]+[cc,cc**2,cc*lf]].T
    for _ in range(8): p=np.linalg.lstsq(A_[k],y[k],rcond=None)[0]; r=y-A_@p; s=1.4826*np.nanmedian(abs(r[k])); k&=abs(r)<4*s
    b=np.full(len(y),np.nan); 
    for i in np.flatnonzero(m): z=m&(abs(lf-lf[i])<.12); b[i]=1.4826*np.nanmedian(abs(r[z])) if z.sum()>=15 else np.nan
    return r,np.fmax(b,s*.7)
iso=m&(nq>4); rG,sG=fit(G,iso); rW,sW=fit(W,iso); pm=np.sqrt((a('pmra')/a('pmra_error'))**2+(a('pmdec')/a('pmdec_error'))**2); px=a('parallax')/a('parallax_error')
Ka=use&(G<20.5)&(d>1.5)&(np.abs(X)<720); Kc=m&(rW>6*sW)&((pm>6)|(px>6)); Kd=iso&(abs(rG)>.4)&(abs(rG)>6*sG)
lo,hi=[np.nanmedian(F[iso&(abs(G-q)<.15)]) for q in (19.5,16.3)]; wid=np.nanmedian(W[iso]); Kb=inQ&(e2>2)&(Q[:,2]>lo)&(Q[:,4]==0)&(Q[:,3]<wid+.35)
print(f'a {Ka.sum()} of {(use&(G<20.5)).sum()}; b {Kb.sum()} of {(inQ&(Q[:,2]>lo)).sum()}; c {Kc.sum()} of {(m&((pm>6)|(px>6))).sum()}; d {Kd.sum()} of {iso.sum()}; usual scatter in G {np.nanmedian(sG[iso]):.3f} mag; stars left out because full {(use&full).sum()}')
rows=[]
def pos(x,y): de=D+y/3600; return round(R+x/3600/np.cos(np.radians(de)),5),round(de,5)
for t,K,key in (('a',Ka,G),('c',Kc,-rW/sW),('d',Kd,-abs(rG))):
    q=np.flatnonzero(K); [rows.append((t,round(a('ra')[i],5),round(a('dec')[i],5),round(G[i],2),round(C[i],2),round(pm[i],1),round(px[i],1),round(d[i],1),round(rG[i],2),round(sG[i],3),round(rW[i],3),round(sW[i],3),round(nq[i],1))) for i in q[np.argsort(key[q])]]
q=np.flatnonzero(Kb); [rows.append(('b',*pos(*Q[i,:2]),'','','','',round(e2[i],1),'','',round(Q[i,3]-wid,3),'',round(Q[i,2]))) for i in q[np.argsort(-Q[q,2])]]
hd='kind,ra,dec,G,bp_rp,motion_sigma,parallax_sigma,match_arcsec,G_off,usual,width_off,width_usual,next_or_light'.split(',')
pick=[x for t in 'abcd' for x in [y for y in rows if y[0]==t][:6]]
for nme,q in (('table.csv',rows),('pick.csv',pick)):
    with open(H/nme,'w',newline='') as o: w=csv.writer(o); w.writerow(hd); w.writerows(q)
print(*hd); [print(*x) for x in pick]
rd=rng.choice(np.flatnonzero(inQ),30,replace=False)
with open(H/'random30.csv','w',newline='') as o: w=csv.writer(o); w.writerow(('ra','dec')); w.writerows([pos(*Q[i,:2]) for i in rd])
fig,ax=plt.subplots(1,3,figsize=(24,7)); ax[0].plot(lf[iso],G[iso],'k.',ms=3); ax[0].set_xlabel('log light in the picture'); ax[0].set_ylabel('Gaia G'); ax[1].plot(G[iso],rG[iso],'k.',ms=3); ax[1].plot(G[Kd],rG[Kd],'ro',mfc='none'); ax[1].set_xlabel('Gaia G'); ax[1].set_ylabel('G minus G worked out from the picture'); ax[1].set_ylim(-2,2); ax[2].plot(G[m],W[m],'k.',ms=3); ax[2].plot(G[Kc],W[Kc],'ro',mfc='none'); ax[2].set_xlabel('Gaia G'); ax[2].set_ylabel('width (light in 5" / 2")'); ax[2].set_ylim(1,6); [q.set_title('shot 25') for q in ax]; plt.savefig(H/'pic_overview.png',dpi=50); plt.close()
fig,ax=plt.subplots(figsize=(20,20)); ax.imshow(P.astype('uint8'),origin='lower',extent=[h,-h,-h,h]); ax.add_patch(plt.Circle((0,0),720,fill=False,color='w',lw=.6)); [ax.plot((x[1]-R)*f,(x[2]-D)*3600,'o',mfc='none',mec=dict(a='r',b='c',c='y',d='m')[x[0]],ms=10) for x in rows]; ax.set_title('shot 25 Legacy Survey DR10; red a, cyan b, yellow c, magenta d'); ax.set_xlabel('arcsec, east left'); ax.set_ylabel('arcsec north'); plt.tight_layout(); plt.savefig(H/'pic_field.png',dpi=72)
