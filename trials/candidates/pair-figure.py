import runpy,pathlib,json,pickle,csv,numpy as np; import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
D=pathlib.Path(__file__).parent; Q=runpy.run_path(str(D/'pair-depth.py'),run_name='x'); B,slow,phase,ecl,season=[Q[k] for k in('B','slow','phase','ecl','season')]; H=Q['t_']['H']
f,a=plt.subplots(2,3,figsize=(17,9))
for i,b in enumerate('gr'):
    v=B[b]; o=~ecl(phase(v[:,0])); a[i,0].errorbar(v[o,1],v[o,2],v[o,3],fmt='.',c='g' if b=='g' else 'r',ms=3,lw=.5); a[i,0].set_title(f'ZTF {b}, outside eclipses, magnitudes'); q=v[:,2]-slow(b,v[:,1])[0]; ph=phase(v[:,0]); a[i,1].plot(ph,q,'k.',ms=3); a[i,1].set_title('all points minus straight line, against phase'); s=season(v[:,1])
    for u,c in((2020,'.7'),(2023,'b'),(2024,'m')): k=(s==u); a[i,2].plot(ph[k],q[k],'.',c=c,label=f'season {u}')
    a[i,2].legend(); a[i,2].set_ylim(-.1,.15)
    for x in a[i]: x.invert_yaxis()
plt.tight_layout(); plt.savefig(H/'ztf.png',dpi=60)
