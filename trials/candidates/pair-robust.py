# ADDED: main test without the short first season (2017), and nights per season
import runpy,pathlib,json,numpy as np
D=pathlib.Path(__file__).resolve().parent; T=runpy.run_path(str(D/'pair-trend.py'),run_name='x'); o=json.load(open(T['H']/'trend.json'))
for b in 'gr':
    d=dict(zip(o[b]['Y'],o[b]['d'])); d.pop(2017); s=T['line'](d); v=T['X'][T['ME'][b]]; v=v[~T['ecl'](T['phase'](v[:,0]))]; y=T['season'](v[:,1]); print(b,'without 2017: %.1f+-%.1f mmag/yr, %.1f times'%(s[0]*1000,s[1]*1000,s[0]/s[1]),'nights',{int(u):len(set(v[y==u,1].astype(int))) for u in np.unique(y)})
