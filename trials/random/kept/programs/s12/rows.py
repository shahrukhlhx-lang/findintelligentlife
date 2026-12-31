# rows.py : finds rows of stars with equal steps; the same search in shaken fields tells what chance gives. Used by shots 12 and 14
import numpy as np; from scipy.spatial import cKDTree
def rows(xy,mag=None,L=5,tol=1.0,lo=5,hi=60,dm=None):
    T=cKDTree(xy); p=T.query_pairs(hi,output_type='ndarray'); d=np.hypot(*(xy[p[:,0]]-xy[p[:,1]]).T); p=p[d>=lo]; C=np.r_[p,p[:,::-1]]
    if dm is not None: C=C[abs(mag[C[:,0]]-mag[C[:,1]])<=dm]
    for k in range(2,L):
        t=np.arange(k)-(k-1)/2; X=xy[C]; m=X.mean(1); v=(t[None,:,None]*X).sum(1)/(t**2).sum(); q,j=T.query(m+v*(k-(k-1)/2),distance_upper_bound=2*tol); g=np.isfinite(q); C=np.c_[C[g],j[g]]
        if dm is not None and len(C): C=C[np.ptp(mag[C],axis=1)<=dm]
        if not len(C): return C,np.zeros(0)
    t=np.arange(L)-(L-1)/2; X=xy[C]; m=X.mean(1); v=(t[None,:,None]*X).sum(1)/(t**2).sum(); r=np.hypot(*np.moveaxis(X-m[:,None]-t[None,:,None]*v[:,None],2,0)).max(1); g=(r<=tol)&(C[:,0]<C[:,-1]); return C[g],r[g]
def shake(xy,rng,s=20): a=rng.uniform(0,2*np.pi,len(xy)); r=s*np.sqrt(rng.uniform(0,1,len(xy))); return xy+np.c_[r*np.cos(a),r*np.sin(a)]
