# ADDED after TESS: eclipse width (0.0148) and middles are taken from TESS, period 6.9300 fitted there; then only the depth is free in ZTF, in two halves
import runpy,pathlib,numpy as np
D=pathlib.Path(__file__).parent; Q=runpy.run_path(str(D/'pair-depth.py'),run_name='x'); B,slow,T0,PH1,PH2=[Q[k] for k in('B','slow','T0','PH1','PH2')]; from scipy.optimize import least_squares
# TESS moments of the four sectors: shift in days against the Gaia clock (from pair-tess.py)
P=Q['P']; t=np.array([58529,59267,60000,60731.]); s1=np.array([-.008,.007,.016,.027]); e1=np.array([.007,.009,.013,.014]); s2=np.array([-.024,.005,.004,.023]); e2=np.array([.007,.006,.006,.012]); 
A=np.r_[np.c_[np.ones(4),np.zeros(4),(t-59500)/P],np.c_[np.zeros(4),np.ones(4),(t-59500)/P]]; w=1/np.r_[e1,e2]; y=np.r_[s1,s2]; c=np.linalg.lstsq(A*w[:,None],y*w,rcond=None)[0]; C=np.linalg.inv((A*w[:,None]).T@(A*w[:,None])); r=(y-A@c)*w; print('TESS clock: period',P+c[2],'+-',C[2,2]**.5*max(1,((r@r)/5)**.5),'chi2',r@r,'of 5; middle 1, 2 at 59500: phases',PH1-.016+c[0]/P,PH2+.0045+c[1]/P,'distance',PH2+.0045-PH1+.016+(c[1]-c[0])/P)
P2=P+c[2]; m1=PH1-.016+c[0]/P; m2=PH2+.0045+c[1]/P; n0=(59500-T0)/P
def ph(mjd,m): n=(mjd-59500)/P2-(m-n0%1); return (n+.5)%1-.5
for b in 'gr':
    v=B[b]; x=v[:,0]-2400000.5; q=v[:,2]-slow(b,v[:,1])[0]
    for n,m in (('1 (shallow)',m1),('2 (deep)',m2)):
        o=[]
        for h in (v[:,1]<59792,v[:,1]>=59792):
            d=ph(x,m); k=h&(abs(d)<.035); g=np.exp(-.5*(d[k]/.0148)**2); e=np.hypot(v[k,3],.02); f=lambda p:(q[k]-(-2.5*np.log10(1-p[0]*g)))/e
            R=least_squares(f,[.25],loss='soft_l1'); D_=-2.5*np.log10(1-R.x[0]); s=1/np.sqrt((R.jac**2).sum())*max(1,np.sqrt((f(R.x)**2).sum()/(k.sum()-1)))*1.0857/(1-R.x[0]); o.append((D_,s,int(k.sum()),int((g>.5).sum()),float(np.median(v[k,1]))))
        print(b,n,'depth 2018-2021 %.3f+-%.3f (%d points, %d deep), 2022-2025 %.3f+-%.3f (%d, %d); change %.3f+-%.3f'%(*o[0][:4],*o[1][:4],o[1][0]-o[0][0],np.hypot(o[0][1],o[1][1])))
