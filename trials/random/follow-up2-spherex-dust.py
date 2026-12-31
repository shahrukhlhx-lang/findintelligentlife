# ADDED LATER, B: starlight alone? how much of the light must be a rising part?
import runpy,pathlib,numpy as np; F=runpy.run_path(str(pathlib.Path(__file__).with_name('follow-up2-spherex-fit.py')),run_name='x'); l,f,e=F['data']('ours'); best=F['pl'](l,f,e)[0]
s=lambda z:np.interp(l/(1+z),F['tl'],F['tf']); r=[]
for z in np.arange(.3,4.01,.1): p=s(z); k=(f*p/e**2).sum()/(p*p/e**2).sum(); r.append((round(z,1),round((((f-k*p)/e)**2).sum()-best,1)))
print('starlight alone, chi2 above the power law, by redshift',[(float(a),float(b)) for a,b in r])
for z in(.8,1.06,1.4,2.):
    o=[]
    for x in(1,1.8,3,4.5): c=F['lsq'](np.c_[s(z),(l/3.4)**x],f,e); d=c[1][1]*(4.6/3.4)**x; st=c[1][0]*np.interp(4.6/(1+z),F['tl'],F['tf']); st34=c[1][0]*np.interp(3.4/(1+z),F['tl'],F['tf']); o.append((x,round(c[0]-best,1),'rising share at 4.6: %.2f, at 3.4: %.2f'%(d/(d+st),c[1][1]/(c[1][1]+st34))))
    print('redshift',z,o)
