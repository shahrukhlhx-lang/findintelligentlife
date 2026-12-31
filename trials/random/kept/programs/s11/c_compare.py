# c_compare.py : shot 11 numbers of the plan. Writes stars.csv (what was compared), picked.csv (what will be looked at), compare.png
import sys; sys.path.insert(0,str(__import__('pathlib').Path(__file__).parent.parent))
from c import load; import numpy as np,csv,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from scipy.spatial import cKDTree
R,D=296.4154,35.3897; g=load('gaia.csv'); p=load('ps1.csv'); cd=np.cos(np.radians(D))
P=lambda r,d:np.c_[(r-R)*cd,d-D]*3600
A=P(g['ra'],g['dec']); nn=cKDTree(A).query(A,k=2)[0][:,1]; G=g['phot_g_mean_mag']; ok=(g['ruwe']<=1.4)&(nn>.5)
# Pan-STARRS epoch about 2012, Gaia DR4 2017.5: small motions ignored, limit 1 arcsec
q,j=cKDTree(P(p['RAJ2000'],p['DEJ2000'])).query(A); r,i=p['rmag'][j],p['imag'][j]; gm=p['gmag'][j]
print('gaia',len(G),'after rule 1',ok.sum(),'ps1',len(p['rmag']))
u=ok&(G>14)&(G<19)&(q<1)&(p['Nr'][j]>=3)&(p['Ni'][j]>=3)&np.isfinite(r-i)&(p['imag'][j]>14.5)&(p['rmag'][j]>14.5)
print('G14-19',(ok&(G>14)&(G<19)).sum(),'compared with PS1',u.sum())
def line(x,y,w,s):
    b=np.round(x/s); o=np.full(len(x),np.nan); sd=o.copy()
    for k in np.unique(b[w]): 
        m=w&(b==k)
        if m.sum()>=8: md=np.median(y[m]); o[b==k]=md; sd[b==k]=1.4826*np.median(abs(y[m]-md))
    return o,sd
m,s=line(r-i,G-r,u,.1); dm=G-r-m; z=dm/np.maximum(s,.01)
v=np.log10(g['phot_g_flux_mad']/g['phot_g_flux_median']); w=ok&(G<19)&np.isfinite(v)
b=np.round(G/.5); o=np.full(len(G),np.nan)
for k in np.unique(b[w]): o[b==k]=np.median(v[w&(b==k)])
f=10**(v-o); print('scatter ratio measured',w.sum(),'above 5:',(w&(f>5)).sum(),'above 3:',(w&(f>3)).sum())
big=u&(abs(dm)>.3)&(abs(z)>5); print('brightness contradiction over limits',big.sum(),'robust spread',np.nanmedian(s[u]))
I1=np.flatnonzero(u&np.isfinite(z)); I1=I1[np.argsort(-abs(dm[I1]))][:20]; I2=np.flatnonzero(w&(G>13)); I2=I2[np.argsort(-f[I2])][:20]; I3=np.random.default_rng(11).choice(np.flatnonzero(u),30,replace=False)
F=open('picked.csv','w'); c=csv.writer(F); c.writerow('why,source_id,ra,dec,G,bp_rp,dG_ps1,z,scatter_ratio,abbe,n_g,flag,cls,nn,sep_ps1,ps1_g,ps1_r,ps1_i,plx,eplx'.split(','))
for n,I in (('brightness',I1),('scatter',I2),('chance',I3)):
    for a in I: c.writerow([n,g['source_id'][a],'%.6f'%g['ra'][a],'%.6f'%g['dec'][a],*['%.3f'%t for t in (G[a],g['bp_rp'][a],dm[a],z[a],f[a],g['phot_g_abbe_value'][a],g['phot_g_n_obs'][a])],g['phot_variable_flag'][a],g['phot_variable_best_class'][a],'%.2f'%nn[a],'%.2f'%q[a],*['%.2f'%t for t in(gm[a],r[a],i[a],g['parallax'][a],g['parallax_error'][a])]])
F.close(); print(open('picked.csv').read())
fig,a=plt.subplots(1,2,figsize=(16,7)); a[0].plot(G[u],dm[u],'k.',ms=2); a[0].plot(G[I1],dm[I1],'ro',mfc='none'); a[0].set(xlabel='Gaia DR4 G (mag)',ylabel='G minus value expected from Pan-STARRS r,i (mag)',title='Shot 11: Gaia against Pan-STARRS brightness'); a[1].semilogy(G[w],f[w],'k.',ms=2); a[1].plot(G[I2],f[I2],'ro',mfc='none'); a[1].set(xlabel='Gaia DR4 G (mag)',ylabel='scatter in G / normal scatter',title='Shot 11: light change in Gaia DR4'); plt.tight_layout(); plt.savefig('compare.png',dpi=70)
