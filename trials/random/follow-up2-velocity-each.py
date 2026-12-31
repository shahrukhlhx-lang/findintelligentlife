# A2: every column of the 29 passes; wild against calm; direction of pass. ADDED LATER: does a second star half an arcsecond away explain it? (in a spectrograph without slit a neighbour's lines are shifted along the direction of pass: 1 pixel = 0.0589 arcsec = 0.0245 nm = 8.6 km/s, so 146 km/s per arcsecond)
import runpy,pathlib,numpy as np,csv; from scipy.stats import mannwhitneyu; N=runpy.run_path(str(pathlib.Path(__file__).with_name('follow-up2-net.py'))); H=N['H']; S=140728898420995584; z=np.load(H/'velocity_block.npz'); k=z['source_id']==S; d={c:z[c][k] for c in z.files if c!='source_id'}
o=np.argsort(d['obs_time_rv']); d={c:v[o] for c,v in d.items()}; t,v,e=d['obs_time_rv'],d['radial_velocity'].astype(float),np.hypot(d['radial_velocity_error'].astype(float),2); n=len(t); tid=d['transit_id']; fov=(tid>>15)&3; row=(tid>>12)&7; ac=tid&0xfff
A=list(csv.reader(open(N['OLD']/'scan_all.csv'))); L=[]
for r in A[1:]:
    for q in(0,1):
        ra,de=float(r[2+3*q]),float(r[3+3*q]); dd=np.hypot((ra-43.6029)*np.cos(np.radians(36.8483)),de-36.8483)
        if dd<.7: L.append((float(r[q]),q+1,float(r[4+3*q]),dd))
L=np.array(L); psi=[]; dt=[]
for x in t: j=np.argmin(abs(L[:,0]-x)+0*L[:,3]); psi.append(L[j,2]); dt.append((L[j,0]-x)*1440)
psi=np.array(psi); print('time to nearest listed pass, minutes, largest',np.abs(dt).max().round(2)); med=np.median(v); w=abs(v-med)>30; print('middle',med,'wild',w.sum())
for i in range(n): print('%.3f v %6.1f +- %4.1f %s fov %d row %d ac %4d dir %6.1f mag %.2f+-%.2f S/N %.1f mc %.1f out %.2f/%d/%.2f vb %.0f sb2 %d em %d status %x reason %d/%d/%d'%(t[i],v[i],d['radial_velocity_error'][i],'WILD' if w[i] else 'calm',fov[i],row[i],ac[i],psi[i],d['grvs_mag'][i],d['grvs_mag_error'][i],d['expected_sig_to_noise'][i],d['radial_velocity_mc_error'][i],d['rv_outlier_probability'][i],d['outlier_status'][i],d['rv_outlier_condition'][i],d['vbroad'][i],d['rv_assumed_sb2'][i],d['emission_lines'][i],d['radial_velocity_status'][i],d['rv_invalid_reason'][i],d['vbroad_invalid_reason'][i],d['grvs_invalid_reason'][i]))
C={'fov':fov,'row':row,'ac':ac,'direction':psi,**{c:x.astype(float) for c,x in d.items() if c not in('transit_id','radial_velocity')}}; P=[]
for c,x in C.items():
    g=np.isfinite(x); 
    if g.sum()<10 or np.ptp(x[g])==0: continue
    P.append((mannwhitneyu(x[g&w],x[g&~w]).pvalue,c,np.median(x[g&w]),np.median(x[g&~w])))
print('columns compared',len(P),'limit',.01/len(P)); [print('  %.4f %s wild %.4g calm %.4g'%p) for p in sorted(P)[:6]]
rng=np.random.default_rng(1); a=np.radians(psi); W=e**-2
def lin(X,v,e): A_=X/e[:,None]; c,*_=np.linalg.lstsq(A_,v/e,rcond=None); return (((v-X@c)/e)**2).sum(),c
X=np.c_[np.ones(n),np.sin(a),np.cos(a),np.sin(2*a),np.cos(2*a)]; b,c=lin(X,v,e); b0,_=lin(X[:,:1],v,e); sh=[]
for _ in range(1000): i=rng.permutation(n); sh.append(lin(X,v[i],e[i])[0])
print('direction, one star: chi2',round(b0,1),'->',round(b,1),'shuffles as good',sum(np.array(sh)<=b),'of 1000; coefficients',c.round(1))
b1,c1=lin(X[:,:3],v,e); sh=[]
for _ in range(1000): i=rng.permutation(n); sh.append(lin(X[:,:3],v[i],e[i])[0])
print('  only sine and cosine of the angle:',round(b1,1),'shuffles as good',sum(np.array(sh)<=b1),'half swing',np.hypot(*c1[1:]).round(1),'angle',np.degrees(np.arctan2(c1[1],c1[2])).round(1))
# ADDED LATER: two stars, each pass shows one of them: v = c + a1*cos(dir-th) or c - a2*cos(dir-th)
cg=np.arange(-60,25,4.); th=np.radians(np.arange(0,360,8)); ag=np.arange(0,125,5.)
co=np.cos(a[None,:]-th[:,None]) # th,n
def two(v,e,full=False):
    r=(v[None,:]-cg[:,None])[None,None]; m=ag[None,:,None,None]*co[:,None,None,:]; q=((r-m)/e)**2 # th,a1,c,n   ; second star = same with th+180
    H_=len(th); best=(np.inf,)
    for i in range(H_//2+1):
        j=np.argmin(abs(np.angle(np.exp(1j*(th-th[i]-np.pi))))); s=np.minimum(q[i][:,None],q[j][None,:]).sum(-1); m_=s.min()
        if m_<best[0]: u=np.unravel_index(s.argmin(),s.shape); best=(m_,np.degrees(th[i]),ag[u[0]],ag[u[1]],cg[u[2]],i,j)
    return best
B=two(v,e); sh=[]
for _ in range(1000): i=rng.permutation(n); sh.append(two(v[i],e[i])[0])
sh=np.array(sh); print('two stars side by side: chi2',round(B[0],1),'for',n-4,'angle, half swings, middle',B[1:5],'shuffles as good',(sh<=B[0]).sum(),'of 1000; best',sh.min().round(1),'middle',np.median(sh).round(1)); print('  separation in arcsec',(B[2]+B[3])/146)
ci=np.cos(a-np.radians(B[1])); p1=B[4]+B[2]*ci; p2=B[4]-B[3]*ci; print('  pass: seen, star 1, star 2'); print([(round(x),round(y),round(q)) for x,y,q in zip(v,p1,p2)])
np.savez(H/'look2_each.npz',t=t,v=v,e=e,psi=psi,fov=fov,row=row)
