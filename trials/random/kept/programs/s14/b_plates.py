# b_plates.py : shot 14: three plates on one grid (1 arcsec, north up), sources, rows against 200 shaken fields (seed 14), things on one plate only, Fourier pictures, 30 by chance
import sys,csv,warnings; warnings.filterwarnings('ignore'); sys.path[:0]=['../s11','../s12']; from rows import *; import numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from scipy import ndimage as nd; from astropy.io import fits; from astropy.wcs import WCS
R,D=132.5070,-64.0686; N=1420; tw=WCS(naxis=2); tw.wcs.ctype=['RA---TAN','DEC--TAN']; tw.wcs.crval=[R,D]; tw.wcs.crpix=[N/2+.5]*2; tw.wcs.cdelt=[-1/3600,1/3600]
V=['blue 1976','red 1991','infrared 1986']; A=[]; yy,xx=np.indices((N,N)); ra,de=tw.wcs_pix2world(xx.ravel(),yy.ravel(),0)
for v in ('blue','red','ir'):
    h=fits.open(f'poss2ukstu_{v}.fits')[0]; H=fits.Header({k:h.header[k] for k in('CTYPE1','CTYPE2','CRPIX1','CRPIX2','CRVAL1','CRVAL2','CD1_1','CD1_2','CD2_1','CD2_2')}); x,y=WCS(H).wcs_world2pix(ra,de,0); a=nd.map_coordinates(h.data.astype(float),[y,x],order=1,cval=np.nan).reshape(N,N); A.append(a)
def det(a):
    m=np.nanmedian(a); b=np.nan_to_num(a,nan=m); bg=nd.zoom(nd.median_filter(b[::16,::16],9),N/len(b[::16,::16]),order=1)[:N,:N]; d=b-bg; g=nd.gaussian_filter(d,1.2); s=1.4826*np.median(abs(g-np.median(g))); l,n=nd.label(g>5*s); i=np.arange(1,n+1); ar=nd.sum(l>0,l,i); c=np.array(nd.center_of_mass(np.clip(d,0,None),l,i)); mx=nd.maximum(g,l,i)/s; t=ar>=5; return c[t][:,::-1],mx[t],ar[t],d/s
S=[det(a) for a in A]; 
# plates against each other: middle shift
for k in (0,2):
    q,j=cKDTree(S[1][0]).query(S[k][0]); g=q<4; o=np.median((S[k][0]-S[1][0][j])[g],0); print(V[k],'against red: shift x,y arcsec',o.round(2),'matched',g.sum()); S[k]=(S[k][0]-o,*S[k][1:3],S[k][3],o)
S[1]=(*S[1],np.zeros(2)); [print(v,'sources',len(s[0])) for v,s in zip(V,S)]
X=S[1][0]; m=-2.5*np.log10(S[1][1]); r0=np.hypot(*(X-N/2+.5).T)<720; X,m=X[r0],m[r0]; rng=np.random.default_rng(14); f5,f6=[],[]; r5=rows(X,L=5,tol=1.5,lo=8); r6=rows(X,L=6,tol=1.5,lo=8)
for t in range(200): s=shake(X,rng); f5.append(len(rows(s,L=5,tol=1.5,lo=8)[0])); f6.append(len(rows(s,L=6,tol=1.5,lo=8)[0]))
for n,r,f in ((5,r5,f5),(6,r6,f6)): f=np.array(f); print(f'rows of {n} on the red plate:',len(r[0]),'shaken: middle',np.median(f),'range',f.min(),f.max(),'share with as many or more %.3f'%(f>=len(r[0])).mean())
out=csv.writer(open('only.csv','w')); out.writerow('plate,ra,dec,east,north,strength_sigma,area,on_edge'.split(',')); U={}
for k in range(3):
    P=S[k][0]; far=np.ones(len(P),bool)
    for j in range(3):
        if j!=k: far&=cKDTree(S[j][0]).query(P)[0]>4
    # nothing on the other plates in the picture itself: below 3 sigma at the place
    g=[max(nd.gaussian_filter(S[j][3],1.2)[int(np.clip(y+S[j][4][1],2,N-3))-2:int(np.clip(y+S[j][4][1],2,N-3))+3,int(np.clip(x+S[j][4][0],2,N-3))-2:int(np.clip(x+S[j][4][0],2,N-3))+3].max() for j in range(3) if j!=k) if f else 99 for (x,y),f in zip(P,far)]; g=np.array(g); w=np.flatnonzero(far&(g<4)&(P.min(1)>8)&(P.max(1)<N-8)); w=w[np.argsort(-S[k][1][w])]; U[k]=w; print(V[k],'only here:',far.sum(),'and nothing below on the others:',len(w))
    for i in w: r,d=tw.wcs_pix2world(*P[i],0); out.writerow([V[k],'%.5f'%r,'%.5f'%d,'%.0f'%(N/2-P[i][0]),'%.0f'%(P[i][1]-N/2),'%.1f'%S[k][1][i],int(S[k][2][i]),''])
def st(a): lo,hi=np.nanpercentile(a,(3,99.3)); return np.clip((a-lo)/(hi-lo),0,1)**.6
rgb=np.dstack([st(nd.shift(np.nan_to_num(A[k],nan=np.nanmedian(A[k])),(-S[k][4][1],-S[k][4][0]),order=1)) for k in(2,1,0)]); np.save('rgb.npy',(rgb*255).astype(np.uint8)); E=(N/2,-N/2,-N/2,N/2)
for k in range(3): plt.figure(figsize=(14,14)); plt.imshow(1-st(A[k]),origin='lower',cmap='gray',extent=E); plt.title(f'Shot 14: UK Schmidt plate, {V[k]} (negative), centre 132.5070 -64.0686'); plt.xlabel('arcsec east'); plt.ylabel('arcsec north'); plt.tight_layout(); plt.savefig(f'plate_{k}.png',dpi=80); plt.close()
for q in range(4):
    fig,ax=plt.subplots(2,2,figsize=(16,16))
    for i in range(2):
        for j in range(2): u,v=q//2*2+i,q%2*2+j; y1=N-355*u; x1=355*v; a=ax[i,j]; a.imshow(rgb[y1-355:y1,x1:x1+355],origin='lower',extent=(N/2-x1,N/2-x1-355,y1-355-N/2,y1-N/2)); a.set_title(f'piece {u*4+v+1}'); a.set(xlabel='arcsec east',ylabel='arcsec north')
    fig.suptitle('Shot 14: infrared 1986 red, red 1991 green, blue 1976 blue'); plt.tight_layout(); plt.savefig(f'pieces_{q+1}.png',dpi=80); plt.close()
fig,ax=plt.subplots(1,3,figsize=(21,7.3))
for k,a in enumerate(ax): g=S[k][3]; g=np.clip(g,-5,8); w=np.hanning(N); F=np.log(abs(np.fft.fftshift(np.fft.fft2(g*w[:,None]*w[None])))**2+1); a.imshow(F,cmap='gray',vmin=np.percentile(F,2),vmax=np.percentile(F,99.95),extent=(-.5,.5,-.5,.5),origin='lower'); a.set(title=f'Shot 14: Fourier picture, {V[k]}',xlabel='waves per arcsec, x',ylabel='waves per arcsec, y')
plt.tight_layout(); plt.savefig('fourier.png',dpi=60); plt.close()
def sheet(L,name,title,h=20):
    fig,ax=plt.subplots(-(-len(L)//6),18,figsize=(27,1.75*-(-len(L)//6)),squeeze=False); [a.axis('off') for a in ax.flat]
    for n,(x,y,t) in enumerate(L):
        for k in range(3): a=ax[n//6,n%6*3+k]; x0,y0=int(np.clip(round(x+S[k][4][0]),h,N-h-1)),int(np.clip(round(y+S[k][4][1]),h,N-h-1)); a.imshow(np.nan_to_num(S[k][3][y0-h:y0+h+1,x0-h:x0+h+1]),origin='lower',cmap='gray_r',vmin=-3,vmax=25); a.set_title(('B ' if k==0 else 'R ' if k==1 else 'I ')+(t if k==1 else ''),fontsize=6)
    fig.suptitle(title,fontsize=10); plt.tight_layout(); plt.savefig(name,dpi=62); plt.close()
c=np.random.default_rng(14).choice(len(X),30,replace=False); sheet([(X[i][0],X[i][1],'%.0f %.0f'%(N/2-X[i][0],X[i][1]-N/2)) for i in c],'chance.png','Shot 14: 30 sources by chance (seed 14), blue / red / infrared, 41 x 41 arcsec, negative; numbers: arcsec east, north')
sheet([(*S[k][0][i],'BRI'[k]+' %.0f %.0f'%(N/2-S[k][0][i][0],S[k][0][i][1]-N/2)) for k in range(3) for i in U[k][:20]],'only.png','Shot 14: strongest sources on one plate only (letter), blue / red / infrared, 41 x 41 arcsec, negative')
sheet([(*X[j].mean(0),'%.0f %.0f'%(N/2-X[j].mean(0)[0],X[j].mean(0)[1]-N/2)) for j in list(r5[0][np.argsort(r5[1])[:18]])],'rows.png','Shot 14: the most regular rows of five on the red plate, 201 x 201 arcsec',100) if len(r5[0]) else None
for j,q in sorted(zip(r5[0].tolist(),r5[1]),key=lambda t:t[1])[:12]: print('row of 5, miss %.2f, step %.1f, middle E %.0f N %.0f'%(q,np.hypot(*(X[j[-1]]-X[j[0]]))/4,N/2-X[j].mean(0)[0],X[j].mean(0)[1]-N/2),'strength',(10**(-.4*m[j])).round(0))
