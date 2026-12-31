import numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
z=np.load('s8/cube.npz'); O,F,L,T,B=[z[k] for k in 'OFLTB']; r=np.random.default_rng().choice(len(T),30,replace=False); r=r[np.lexsort((T[r],B[r]))]
fig,a=plt.subplots(5,6,figsize=(24,20.5))
for i,ax in zip(r,a.flat): ax.imshow(np.where(F[i]>.9,np.nan,O[i]),origin='lower',cmap='gray',vmin=np.nanpercentile(O[i],3),vmax=np.nanpercentile(O[i],98.5)); ax.set_title('D%d %.3f'%(B[i],T[i]),fontsize=9); ax.axis('off')
plt.tight_layout(pad=.3); plt.savefig('s8/rand.png',dpi=48)
C=np.load('s8/cand.npy'); C=C[np.argsort(-C[:,4])][:18]; fig,a=plt.subplots(3,6,figsize=(18,9.5))
for c,ax in zip(C,a.flat):
    i=np.flatnonzero((T==c[0])&(B==c[1]))[0]; x,y=int(c[2]),int(c[3]); ax.imshow(O[i],origin='lower',cmap='gray',vmin=np.nanpercentile(O[i],3),vmax=np.nanpercentile(O[i],99.5)); ax.set_xlim(x-14,x+14); ax.set_ylim(y-14,y+14); ax.set_title('D%d %.3f'%(c[1],c[0]))
plt.tight_layout(); plt.savefig('s8/ev.png',dpi=48)
