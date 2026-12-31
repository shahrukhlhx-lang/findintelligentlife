# f_first.py : numbers of the first look: long shapes against other sources at the same distance from the centre; colours; the bright band
import csv,numpy as np
from d_detect import xmm,back,disk,RA,DE,R,cd
S=[r for r in csv.DictReader(open('xsrc.csv')) if r['obs']=='XMM']
g=[r for r in S if float(r['sigma'])>10 and float(r['offaxis_arcmin'])>10]; e=np.array([float(r['elong']) for r in g]); p=np.array([float(r['pa_minus_radial']) for r in g])
print('comparison: XMM sources above 10 sigma and more than 10 arcmin from the centre:',len(g),'elongation median %.2f, middle 68%% %.2f to %.2f'%(np.median(e),*np.percentile(e,[16,84])),'across the radius (60-120 deg):',int(((p>60)&(p<120)).sum()))
print(sorted((round(float(r['elong']),2),r['id'],r['e_elong'],r['pa_minus_radial'],r['in_circle']) for r in g))
bands={b:xmm((b,))for b in(1,2,3,4,5)}; w=bands[1][2]; px=4.
col=[]
for r in S:
    x,y=w.all_world2pix(float(r['ra']),float(r['dec']),0); x,y=float(x),float(y); yy,xx=np.mgrid[0:648,0:648]; d=np.hypot(xx-x,yy-y)*px; a=d<15; n=(d>28)&(d<60)
    v=[]
    for b,(C,E,*_) in bands.items():
        ok=n&(E>.02*E.max()); bg=C[ok].sum()/E[ok].sum()*E[a].sum(); v+= [C[a].sum()-bg,np.sqrt(C[a].sum()+bg*a.sum()/ok.sum())]
    s=v[0]+v[2]; h=v[4]+v[6]; es,eh=np.hypot(v[1],v[3]),np.hypot(v[5],v[7]); hr=(h-s)/(h+s) if h+s>0 else np.nan; er=2*np.hypot(h*es,s*eh)/(h+s)**2 if h+s>0 else np.nan
    col.append((r,v,hr,er))
hr=np.array([c[2] for c in col if float(c[0]['sigma'])>7]); print('hardness (1-4.5 minus 0.2-1)/(sum), all XMM sources above 7 sigma: n',len(hr),'median %.2f, 5%%-95%% %.2f..%.2f'%(np.nanmedian(hr),*np.nanpercentile(hr,[5,95])))
W=csv.writer(open('colours.csv','w')); W.writerow('id ra dec n1 e1 n2 e2 n3 e3 n4 e4 n5 e5 hardness e_hardness'.split())
for r,v,h,e_ in col:
    W.writerow([r['id'],r['ra'],r['dec']]+[round(float(q),1) for q in v]+[round(float(h),3),round(float(e_),3)])
    if r['in_circle']=='True' and float(r['sigma'])>6.5: print(r['id'],'net counts 5 bands',np.round(v[::2]).astype(int),'hardness %.2f +- %.2f'%(h,e_))
print('softer than each of 12 and 14 (above 7 sigma):',[sum(q<c[2] for q in hr) for c in col if c[0]['id'] in('12','14')])
C,E,w,px,pt=xmm(); B=back(C,E,px)
a,b=np.array([190,452]),np.array([350,503]); u=(b-a)/np.hypot(*(b-a)); nn=np.array([-u[1],u[0]]); L=int(np.hypot(*(b-a)))
for k in range(-24,25,4):
    q=np.array([a+u*i+nn*(k+j) for i in range(L) for j in range(4)]).round().astype(int); print('strip %+3d..%+3d px across the band: counts per pixel %.3f +- %.3f, exposure (arb.) %.0f'%(k,k+3,C[q[:,1],q[:,0]].mean(),np.sqrt(C[q[:,1],q[:,0]].sum())/len(q),E[q[:,1],q[:,0]].mean()))
print('band ends RA Dec',[tuple(np.round(w.all_pix2world(*p,0),4)) for p in(a,b)],'length %.1f arcmin'%(L*4/60))
