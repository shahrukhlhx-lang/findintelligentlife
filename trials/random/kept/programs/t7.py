import pyarrow.csv as pc,numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
t=pc.read_csv('s7/obj.csv'); N=[c for c in t.column_names if c!='filtercode']; D={c:np.array(t[c].to_pylist(),float) for c in N}; b=np.array(t['filtercode'].to_pylist())
q=D['percentiles_95']-D['percentiles_05']; q=abs(q); fig,a=plt.subplots(1,3,figsize=(20,6))
for c in 'gr':
    k=np.flatnonzero((b=='z'+c)&(D['field']==798)&(D['ngoodobs']>200)&(D['medianmag']<20)); m=D['medianmag'][k]
    a['gr'.index(c)].semilogy(m,q[k],'.',ms=3); a[2].plot(m,D['lineartrend'][k]*3000,'.',ms=3)
    exp=np.array([np.median(q[k][abs(m-x)<.4]) for x in m]); r=q[k]/exp
    print(c,'top amplitude'); 
    for j in np.argsort(-r)[:15]: i=k[j]; print('%.5f %.5f'%(D['ra'][i],D['dec'][i]),'m %.2f q %.3f x%.1f trend/3000d %.3f n %d min %.2f max %.2f'%(m[j],q[i],r[j],D['lineartrend'][i]*3000,D['ngoodobs'][i],D['minmag'][i],D['maxmag'][i]))
    print(c,'top trend'); L=abs(D['lineartrend'][k])*3000/(exp/3.3)
    for j in np.argsort(-L)[:10]: i=k[j]; print('%.5f %.5f'%(D['ra'][i],D['dec'][i]),'m %.2f q %.3f trend/3000d %.3f n %d'%(m[j],q[i],D['lineartrend'][i]*3000,D['ngoodobs'][i]))
a[2].set_ylim(-.6,.6); plt.savefig('s7/t.png',dpi=55)
