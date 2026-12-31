# R3 in SkyMapper DR4 (another telescope, other dates): green light against the red stars of the field, same way. Added after seeing that SkyMapper has it.
# And: how many of the bright red stars of the field have as much too much green light as R3 (DR10)?
import runpy,pathlib,numpy as np,io,contextlib; D=pathlib.Path(__file__).resolve().parent; X=runpy.run_path(str(D/'red-net.py')); viz=X['viz']
with contextlib.redirect_stdout(io.StringIO()): Q=runpy.run_path(str(D/'red-real.py'),run_name='x')
g,r,i,z,q,psf,cg,ra,de=[Q[k] for k in('g','r','i','z','q','psf','cg','ra','de')]; k=psf&(z<20)&(r-z>1)&np.isfinite(g+r+i+z)&(q>.2)&(q<1.1); d=np.polyval(cg,q)-(g-i); print('red point sources z<20:',k.sum(),'| 0.3 mag too green:',(k&(d>.3)).sum(),'| 0.5:',(k&(d>.5)).sum(),'| 0.3 mag too red:',(k&(d<-.3)).sum()); [print('   %.5f %.5f g %.2f r %.2f i %.2f z %.2f, %.2f mag too green'%(ra[j],de[j],g[j],r[j],i[j],z[j],d[j])) for j in np.flatnonzero(k&(d>.3))]
a=X['tap']('https://api.skymapper.nci.org.au/public/tap/sync','smss_tap.csv',"SELECT raj2000,dej2000,g_psf,e_g_psf,r_psf,e_r_psf,i_psf,e_i_psf,z_psf,e_z_psf,g_ngood FROM dr4.master WHERE 1=CONTAINS(POINT('ICRS',raj2000,dej2000),CIRCLE('ICRS',296.85,-56.36,0.23)) AND i_psf<18.9",timeout=110); a=None if a is None else [(0,{k:v for k,v in m.items()}) for m in a] # VizieR's copy gave empty answers for wide circles, five tries
print('SkyMapper',None if a is None else len(a))
if a:
    f=lambda c:np.array([float(m.get(c) or 'nan') for _,m in a]); A,B,sg,eg,si,sz,sr=map(f,('raj2000','dej2000','g_psf','e_g_psf','i_psf','z_psf','r_psf')); M=[]
    for x in range(len(a)):
        h=np.hypot((ra-A[x])*.555,de-B[x])*3600; j=h.argmin()
        if h[j]<1 and psf[j] and np.isfinite(sg[x]+q[j]) and r[j]-z[j]>1: M.append((sg[x]-i[j],q[j],eg[x],g[j]-i[j],i[j],h[j],np.hypot((A[x]-296.84994)*.555,B[x]+56.43883)*3600<1.5))
    M=np.array(M); us=M[:,6]==1; c=np.polyfit(M[~us,1],M[~us,0],1); 
    for _ in range(4): e=M[:,0]-np.polyval(c,M[:,1]); s=1.4826*np.median(abs(e[~us])); w=~us&(abs(e)<3*s); c=np.polyfit(M[w,1],M[w,0],1)
    e=M[:,0]-np.polyval(c,M[:,1]); s=1.4826*np.median(abs(e[~us])); f_=M[~us]; print('red stars with SkyMapper g: %d, scatter %.2f; fainter than i 17.8: %d, their scatter %.2f, bluest %s'%((~us).sum(),s,(f_[:,4]>17.8).sum(),1.4826*np.median(abs(e[~us][f_[:,4]>17.8])),np.sort(e[~us])[:3].round(2))); print('R3:',M[us].round(2),'%.2f mag too green'%-e[us][0] if us.any() else '')
