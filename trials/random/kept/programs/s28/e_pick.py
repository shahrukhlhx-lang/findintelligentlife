# e_pick.py : colour distances by the plan; writes picks.csv (30 extremes, 30 random with seed 28) and colours.png
import csv,numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
RA,DE=265.2357,-48.1063; cd=np.cos(np.radians(DE)); R=list(csv.DictReader(open('raw/decaps_box.csv'))); f=lambda k:np.array([float(r[k] or 'nan') for r in R])
ra,de=f('ra'),f('dec'); ins=np.hypot((ra-RA)*cd,de-DE)<.2; M={};E={}
for b in'grizy':
    m,x,e=f('mean_mag_'+b),f('mean_'+b),f('err_'+b); s=1.0857*np.sqrt((e/x)**2+.01**2); ok=(x>0)&(m>5)&(m<30)&(s<.05)&(f('nmag_ok_'+b)>0); M[b]=np.where(ok,m,np.nan); E[b]=np.where(ok,s,np.nan)
n=sum(np.isfinite(M[b]).astype(int) for b in'grizy'); print('rows in box',len(R),'in circle',ins.sum(),'with >=4 good colours',(ins&(n>=4)).sum())
gi=M['g']-M['i']; base=ins&(n>=4)&np.isfinite(gi)&(M['r']>=14)&(M['r']<=20); print('of these with g and i',base.sum(),'missing g or i (not rated)',(ins&(n>=4)&~np.isfinite(gi)).sum())
C={'g-r':('g','r'),'r-i':('r','i'),'i-z':('i','z'),'z-Y':('z','y')}; D={}; med={}; sg={}
o=np.where(base)[0]; o=o[np.argsort(gi[o])]
for k,(a,b) in C.items():
    c=M[a]-M[b]; d=np.full(len(R),np.nan); mm=np.full(len(R),np.nan); ss=np.full(len(R),np.nan); v=c[o]
    for j,i in enumerate(o):
        w=v[max(0,j-150):j+151]; w=w[np.isfinite(w)]; mm[i]=np.median(w); ss[i]=1.4826*np.median(abs(w-mm[i])); er=np.hypot(E[a][i],E[b][i]); d[i]=(c[i]-mm[i])/max(er,ss[i],1e-3)
    D[k]=d; med[k]=mm; sg[k]=ss; print(k,'usual scatter (median) %.3f'%np.nanmedian(ss),'beyond 5:',(abs(d)>5).sum(),'beyond 10:',(abs(d)>10).sum())
A=np.abs(np.array([D[k] for k in C])); off=(A>4).sum(0); q=base&((off>=2)|(np.nanmax(np.where(np.isfinite(A),A,0),0)>10)); S=np.where(q,np.nansum(A,0),0)
top=[int(i) for i in np.argsort(-S)[:20]]; blue=[int(i) for i in o if int(i) not in top][:5]; red=[int(i) for i in o[::-1] if int(i) not in top][:5]; g=np.random.default_rng(28); rest=[int(i) for i in o if int(i) not in top+blue+red]; rnd=[int(i) for i in g.choice(rest,30,replace=False)]
print('objects that pass the limit',q.sum())
W=csv.writer(open('picks.csv','w')); W.writerow('n kind obj_id ra dec g r i z Y g-i d_g-r d_r-i d_i-z d_z-Y sum fracflux_r nmag_g nmag_r nmag_i nmag_z nmag_y'.split())
for n_,(k,i) in enumerate([('distance',i) for i in top]+[('bluest',i) for i in blue]+[('reddest',i) for i in red]+[('random',i) for i in rnd],1):
    row=[n_,k,R[i]['obj_id'],round(ra[i],5),round(de[i],5)]+[round(M[b][i],2) for b in'grizy']+[round(gi[i],2)]+[round(D[c][i],1) for c in C]+[round(S[i],0),round(f('fracflux_avg_r')[i],2)]+[R[i]['nmag_ok_'+b] for b in'grizy']; W.writerow(row)
    if n_<=30: print(*row[:2],*row[3:])
np.savez('rated.npz',idx=o,D=np.array([D[k] for k in C]),S=S)
fig,ax=plt.subplots(1,3,figsize=(18,6))
for a,(x,y) in zip(ax,(('g-r','r-i'),('r-i','i-z'),('i-z','z-Y'))):
    c=lambda k:M[C[k][0]]-M[C[k][1]]; a.plot(c(x)[o],c(y)[o],'k.',ms=1); a.plot(c(x)[top],c(y)[top],'ro',mfc='none'); a.plot(c(x)[blue+red],c(y)[blue+red],'bs',mfc='none'); a.set_xlabel(x+' (mag)'); a.set_ylabel(y+' (mag)'); a.set_title('Shot 28 DECaPS DR2 stars in circle; red: 20 farthest, blue: bluest/reddest')
    for j,i in enumerate(top+blue+red,1): a.annotate(str(j),(c(x)[i],c(y)[i]),fontsize=7,color='m') if np.isfinite(c(x)[i]+c(y)[i]) else 0
fig.tight_layout(); fig.savefig('colours.png',dpi=65)
