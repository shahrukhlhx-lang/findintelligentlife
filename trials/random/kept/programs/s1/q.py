import sys; sys.path.insert(0,'./data/random')
from lcs import *
d=load('random/s1/g.csv'); L=lcs(1); ix={s:i for i,s in enumerate(d['source_id'])}; print(len(L))
S={s:stat(*v) for s,v in L.items() if len(v[0])>20}; k=np.array(list(S)); I=np.array([ix[s] for s in k]); g=d['phot_g_mean_mag'][I]
P={c:np.array([S[s][c] for s in k]) for c in('n','mad','err','slope','lo','hi','step','vn')}
def bg(y):
    o=np.argsort(g); r=np.empty(len(g)); 
    for j,q in enumerate(o): w=o[max(0,j-30):j+31]; r[q]=np.median(y[w])
    return r
rm=P['mad']/bg(P['mad']); b=bg(P['mad'])
f,a=plt.subplots(1,3,figsize=(18,6)); a[0].semilogy(g,P['mad'],'.',ms=3);a[0].semilogy(g,b,'k.',ms=1);a[1].semilogy(g,np.abs(P['step'])/b,'.',ms=3);a[1].set_title('|last-first quarter|/scatter');a[2].plot(P['lo']/b,P['hi']/b,'.',ms=3);a[2].set_xscale('symlog');a[2].set_yscale('symlog');a[2].set_title('lowest, highest point / scatter');plt.tight_layout();plt.savefig('random/s1/st.png',dpi=55)
pm=np.hypot(d['pmra'],d['pmdec'])[I]; sg=np.hypot(d['pmra']/d['pmra_error'],d['pmdec']/d['pmdec_error'])[I]
def pr(j):
    i=I[j];return f"{k[j]} {d['ra'][i]:.5f} {d['dec'][i]:+.5f} G{g[j]:.1f} c{d['bp_rp'][i]:.1f} pm{pm[j]:.0f} plx{d['parallax'][i]:.1f} n{P['n'][j]} mad{P['mad'][j]:.4f} x{rm[j]:.1f} step{P['step'][j]:+.3f} lo{P['lo'][j]:+.2f} hi{P['hi'][j]:+.2f} vn{P['vn'][j]:.2f} ruwe{d['ruwe'][i]:.1f} mp{d['ipd_frac_multi_peak'][i]:.0f} {d['phot_variable_best_class'][i]}"
sets={}
for nm,y in(('scatter',rm),('step',np.abs(P['step'])/b),('rise',P['hi']/b),('dip',-P['lo']/b),('fast',np.where(sg>8,pm,0))):
    o=np.argsort(-np.nan_to_num(y))[:16]; print('==',nm); [print(pr(j)) for j in o]; sets[nm]=o
for nm,o in sets.items():
    f,a=plt.subplots(4,4,figsize=(20,13)); 
    for x,j in zip(a.ravel(),o):
        t,fl,e=L[k[j]]; m=np.median(fl); x.errorbar(t,fl/m,e/m,fmt='.',ms=4,lw=.6); x.set_title(f"{k[j][-7:]} G{g[j]:.1f} pm{pm[j]:.0f}",fontsize=9)
    plt.tight_layout(); plt.savefig(f'random/s1/lc_{nm}.png',dpi=55); plt.close()
