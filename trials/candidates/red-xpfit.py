# (a) small BP spectra: single red dwarfs (two templates, bluer and redder half of the field) + hot white dwarf (mean of known ones). Turned into light by GaiaXPy 3.0.0 (own environment outside the project; correlations not loaded). Range 400 to 640 nm, scale by the light at 660 to 900 nm.
# hot share w = light of the hot template at 400-500 nm over all light there. Its error: scatter of w among field dwarfs of like brightness.
import pickle,pathlib,csv,numpy as np,pandas as pd,sys,warnings; warnings.simplefilter('ignore')
from gaiaxpy import calibrate
D=pathlib.Path(__file__).resolve().parent; H=D.parents[1]/'data/candidates/red'; F2=D.parents[1]/'data/random/follow-up2'
A=pickle.load(open(H/'xp_pages.pkl','rb')); FD={x[0]:x for x in pickle.load(open(H/'field_dwarfs.pkl','rb'))}; W=pickle.load(open(H/'west_in_pages.pkl','rb')); WX=pickle.load(open(F2/'white_xp.pkl','rb')); al={}; [al.update(v[1]) for v in A.values()]
own=[A[k][0] for k in('R3','R4')]; pairs=[A[k][0] for k in A if k[0]=='P']; G={x:FD[x][3] for x in FD}
fld=[i for i in FD if i in al and 17<FD[i][3]<20.4 and i not in own]; wst=[int(m['source_id']) for m in W if float(m['bp_rp'])>2.0]
cl={r['name']:r for r in csv.DictReader(open(D.parent/'random/follow-up2-white-chosen.csv'))}; print('white dwarf file has',list(WX)[:14])
rows=[]; tag=[]
def add(i,t,c):
    r={'source_id':i,'solution_id':4545785689505005577}
    for b,k in(('bp',0),('rp',1)):
        n=len(c[b+'_coefficients']); r|={f'{b}_basis_function_id':k,f'{b}_n_parameters':n,f'{b}_coefficients':np.array(c[b+'_coefficients'],float),f'{b}_coefficient_errors':np.array(c[b+'_coefficient_errors'],float),f'{b}_coefficient_correlations':np.zeros(n*(n-1)//2),f'{b}_n_relevant_bases':n,f'{b}_standard_deviation':1.0,f'{b}_relative_shrinking':0.}
    rows.append(r); tag.append(t)
for i in fld: add(i,'field',al[i])
for i in wst: add(i,'west',al[i])
for k in A: add(A[k][0],k,al[A[k][0]])
seen=set()
for k,v in WX.items():
    if k in('blue0','blue1','blue2'): continue
    x=next((c for n,c in cl.items() if str(k) in(n,n[:len(str(k))]) or n.startswith(str(k))),None)
    add(int(v['id']),('hotW' if (x and x['group']=='white dwarf') or 'white' in str(k).lower() or str(k).startswith('w') else 'hotO')+':'+str(k),{a.split('.')[0]:b for a,b in v.items() if 'coef' in a})
U=pd.DataFrame(rows); s=np.arange(400,902,4.); u=~U.source_id.duplicated(); T=np.array(tag)[u.values]; c,sam=calibrate(U[u].reset_index(drop=True),sampling=s,save_file=False,release='dr4'); o={i:k for k,i in enumerate(c.source_id)}; ids=U[u].source_id.values; ix=[o[i] for i in ids]
f=np.stack([np.array(c.flux[k]) for k in ix]); e=np.stack([np.array(c.flux_error[k]) for k in ix]); R=(s>660)&(s<900); B=s<640; N=f[:,R].mean(1); f=f/N[:,None]; e=e/N[:,None]
hot=np.array([t.startswith('hotW') for t in T]); print('white dwarf templates',hot.sum(),[t for t in T if t.startswith('hot')]); h=f[hot if hot.any() else np.array([t.startswith('hot') for t in T])]; Hh=(h/h[:,B].mean(1)[:,None]).mean(0)
q=np.array([FD[i][1] if i in FD else np.nan for i in ids]); br=np.array([G.get(i,99) for i in ids]); fd=T=='field'; tr=fd&(br<18.8); m=np.median(q[tr]); T1,T2=np.median(f[tr&(q<m)],0),np.median(f[tr&(q>=m)],0); print('template dwarfs',tr.sum(),'middle i-z %.2f'%m)
K=np.c_[T1,T2,Hh][B]; nb=s[B]<500; w=[]
for k in range(len(f)):
    z=np.hypot(e[k,B],.03*np.median(f[k,B])); p=np.linalg.lstsq(K/z[:,None],f[k,B]/z,rcond=None)[0]; w.append(p[2]*Hh[B][nb].sum()/max((K@p)[nb].sum(),1e-9))
w=np.array(w); fa=fd&(br>18.8)&(br<20.3); S=lambda v:1.4826*np.median(abs(v-np.median(v)))
for lo,hi in((17,18.8),(18.8,19.6),(19.6,20.3)): v=w[fd&(br>=lo)&(br<hi)]; print('field dwarfs G %.1f-%.1f: %d, share middle %.2f scatter %.2f, 95%% below %.2f'%(lo,hi,len(v),np.median(v),S(v),np.quantile(v,.95)))
gm={int(m_['source_id']):float(m_['phot_g_mean_mag']) for m_ in W}; PG=dict(P1=19.08,P2=18.66,P3=18.61,P4=18.55,P5=18.93,R3=19.33,R4=20.05)
def sig(x,g): v=w[fd&(abs(br-g)<.4)]; return (x-np.median(v))/S(v),(v>=x).sum(),len(v)
for i,t,x in zip(ids,T,w):
    if t in PG or t=='west': g=PG.get(t) or gm[i]; print(t,i if t=='west' else '','G %.2f hot share %.2f = %.1f scatters; field dwarfs of like brightness as high: %d of %d'%(g,x,*sig(x,g)))
np.savetxt(D/'red-xp-spectra.csv',np.c_[s,f[[list(T).index(t) for t in PG]].T,T1,T2],delimiter=',',header='nm,'+','.join(PG)+',dwarfs_bluer,dwarfs_redder',comments='',fmt='%.4g')
