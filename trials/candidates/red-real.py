# test 1 of the plan: too much green light E = measured green - green of a normal red star with the same i and z (line from bright red stars of the field), per exposure, for the three stars and the comparison stars.
# Error of an opening = c x noise of a pixel x root of the area, c from the exposures with at least 300 empty openings, checked with the others.
import csv,pathlib,numpy as np,runpy
D=pathlib.Path(__file__).resolve().parent; X=runpy.run_path(str(D/'red-net.py')); ROOT=X['ROOT']; P=X['P']; P['R4']=(296.63567,-56.41587)
T=list(csv.DictReader(open(ROOT/'data/random/s10/tr.csv'))); f=lambda k:np.array([float(x[k] or 'nan') for x in T]); ra,de,g,r,i,z=map(f,('ra','dec','mag_g','mag_r','mag_i','mag_z')); psf=np.array([x['type']=='PSF' and x['maskbits']=='0' for x in T])
b=psf&(z<19.5)&(r-z>1)&np.isfinite(g+i+r)&(i-z>.2)&(i-z<1.1); q=i-z
def line(x,y):
    k=b&(abs(y-np.nanmedian(y[b]))<1.5)
    for _ in range(5): c=np.polyfit(x[k],y[k],2); d=y-np.polyval(c,x); s=1.4826*np.nanmedian(abs(d[k])); k=b&(abs(d)<3*s)
    return c,s
cg,sg=line(q,g-i); cr,sr=line(q,r-i); print('line g-i of i-z',cg.round(3),'scatter %.3f'%sg,'| r-i',cr.round(3),'scatter %.3f'%sr,'stars',b.sum())
SG={338300:.0122,338301:.0123,338302:.0123,754808:.0049,755442:.0085,907744:.0181,908106:.0110,944306:.0096,338303:.0131,338304:.0131,338305:.0131,754809:.0090,757162:.0075,757163:.0080,758547:.0090,758549:.0087}
M=list(csv.DictReader(open(D/'red-single.csv'))); F=lambda m,k:float(m[k])
fl=lambda m:10**(.4*(22.5-m))
def idx(m): return np.hypot((ra-F(m,'ra'))*.555,de-F(m,'dec')).argmin()
# shift per exposure against DR10, stars brighter than 1 nMgy (0.3 when fewer than 4)
sh={}
for b_,e in sorted({(m['band'],int(m['exposure'])) for m in M}):
    for lim in (2,.7):
        v=[F(m,'light_nmgy')/F(m,'dr10_nmgy') for m in M if m['band']==b_ and int(m['exposure'])==e and F(m,'dr10_nmgy')>lim and m['bad_pixels']=='0' and m['star'][:2]+m['star'][2:3]!='R3 ']
        if len(v)>=4: break
    sh[(b_,e)]=(np.median(v),len(v)) if len(v)>=3 else (1,len(v))
print('shift per exposure',{f'{k[0]}{k[1]}':f'{v[0]:.3f} ({v[1]})' for k,v in sh.items() if k[0] in 'gr'})
area=lambda m:np.sqrt(np.pi)*F(m,'fwhm_arcsec')/.263
c={}
for w,k in (('light','err_nmgy'),('fit','fit_err_nmgy')):
    v={int(m['exposure']):F(m,k)/SG[int(m['exposure'])]/area(m) for m in M if m['band']=='g' and np.isfinite(F(m,k)) and int(m['exposure']) in(754808,338300,755442)}; print(w,'c per exposure',{a:round(x,2) for a,x in v.items()}); c[w]=np.median(list(v.values()))
def star(name,band,way='light'):
    L=[m for m in M if m['star']==name and m['band']==band and int(m['bad_pixels'])==0 and int(m['exposure']) in SG]
    if not L: return None
    j=idx(L[0]); base=fl(i[j]+np.polyval(cg if band=='g' else cr,q[j])); si=(sg if band=='g' else sr)*.92*base
    v=[(int(m['exposure']),F(m,way+'_nmgy')/sh[(band,int(m['exposure']))][0],np.hypot(c[way]*SG[int(m['exposure'])]*area(m),.02*F(m,'dr10_nmgy'))) for m in L]
    return j,base,si,v
def comb(name,band,way,drop=False):
    s=star(name,band,way)
    if s is None: return None
    j,base,si,v=s; E=np.array([x[1]-base for x in v]); e=np.array([x[2] for x in v]); w=1/e**2
    if drop:
        if len(E)<2: return None
        k=np.arange(len(E))!=(E/e).argmax(); E,e,w=E[k],e[k],w[k]
    m=(E*w).sum()/w.sum(); return dict(E=m,s=np.hypot(w.sum()**-.5,si),n=len(E),chi=((E-m)**2*w).sum(),base=base,j=j,v=v)
if __name__=='__main__':
    names=sorted({m['star'] for m in M})
    for way in ('light','fit'):
        print('\n== way:',way)
        for band in 'gr':
            A={n:comb(n,band,way) for n in names}; A={n:a for n,a in A.items() if a}; S={n:a['E']/a['s'] for n,a in A.items()}
            cmp_=np.array([S[n] for n in S if n not in P and n[:3]!='R3c' and np.isfinite(S[n])]); mid=np.median(cmp_); k=1.4826*np.median(abs(cmp_-np.median(cmp_))); k=max(k,1); print(band,'comparison',len(cmp_),'middle %.2f, scatter %.2f, highest'%(np.median(cmp_),k),np.sort(cmp_)[-4:].round(1),'lowest',np.sort(cmp_)[:3].round(1))
            for n in P:
                if n not in A: print('  ',n,band,'no exposure'); continue
                a=A[n]; d=comb(n,band,way,True); print('  ',n,band,'normal %.3f'%a['base'],'exposures',[(x[0],round(float(x[1]),3),round(float(x[2]),3)) for x in a['v']],'E %.3f +- %.3f = %.1f errors, stretched %.1f; chi2 %.1f for %d;'%(a['E'],a['s'],S[n],S[n]/k,a['chi'],a['n']-1),'strongest left out: %.1f'%(d['E']/d['s']/k) if d else '','| comparison stars as strange:',int((cmp_>=S[n]).sum()),'| in light %.2f of normal'%(1+a['E']/a['base']))
    # the whole field in the DR10 table, all 501 faint red point sources and 2,864 stars: signed excess in light
    G=np.array([float(x['snr_g'] or 'nan') for x in T]); fg=np.where(np.isfinite(g),fl(g),np.nan); eg=fg/G; base=fl(i+np.polyval(cg,q)); s=np.hypot(eg,sg*.92*base); Z=(fg-base)/s; k=psf&(r-z>2)&(r-z<2.9)&np.isfinite(Z)
    for lo,hi in ((15,20),(20,20.75),(20.75,21.5)):
        u=k&(z>=lo)&(z<hi); v=Z[u]; print('DR10 red point sources z %.2f-%.2f: %d, middle %.2f, scatter %.2f, above +3: %d, below -3: %d, above +4: %d, below -4: %d'%(lo,hi,u.sum(),np.median(v),1.4826*np.median(abs(v-np.median(v))),(v>3).sum(),(v<-3).sum(),(v>4).sum(),(v<-4).sum()))
    o=np.flatnonzero(k&(z>19)); o=o[np.argsort(-Z[o])][:12]; [print('   %.5f %.5f g %.2f r %.2f i %.2f z %.2f E %.3f = %.1f errors'%(ra[x],de[x],g[x],r[x],i[x],z[x],fg[x]-base[x],Z[x])) for x in o]
    for n in P: j=np.hypot((ra-P[n][0])*.555,de-P[n][1]).argmin(); print(n,'DR10: normal g light %.3f, measured %.3f +- %.3f, E %.1f errors'%(base[j],fg[j],eg[j],Z[j]))
    # added: only the deepest green exposure (754808), error taken from the comparison stars themselves; and the centre of the green light
    Y=[]; 
    for m in M:
        if m['exposure']=='754808' and m['bad_pixels']=='0':
            j=idx(m); y=q[j]; 
            if .2<y<1.1: Y.append((m['star'],F(m,'fit_nmgy')-fl(i[j]+np.polyval(cg,y)),F(m,'fit_nmgy'),F(m,'dx_arcsec'),F(m,'dy_arcsec'),z[j]))
    k=np.array([y[0] not in P and y[5]>20 for y in Y]); e=np.array([y[1] for y in Y]); s=1.4826*np.median(abs(e[k]-np.median(e[k]))); print('\nexposure 754808 alone, star-shape fit: %d comparison stars fainter than z 20, middle %.3f, scatter %.3f nMgy, highest'%(k.sum(),np.median(e[k]),s),np.sort(e[k])[-4:].round(3),'lowest',np.sort(e[k])[:4].round(3))
    for y in Y:
        if y[0] in P: print('  ',y[0],'E %.3f = %.1f scatters; as strange: %d; centre in green %.2f %.2f arcsec'%(y[1],(y[1]-np.median(e[k]))/s,(e[k]>=y[1]).sum(),y[3],y[4]))
    u=np.array([(y[3],y[4]) for y in Y if y[0] not in P and .15<y[2]<.4]); print('   centres of %d comparison stars with green light 0.15 to 0.4: scatter %.2f %.2f arcsec'%(len(u),*(1.4826*np.median(abs(u-np.median(u,0)),0))))
