# ADDED 31 December 2026, 23:49, asked by a reader: our pair in ZTF's i band and in the second ZTF field (1356, another chip). Uncorrected season middles outside the eclipses.
import runpy,pathlib,io,contextlib,numpy as np
D=pathlib.Path(__file__).parent
with contextlib.redirect_stdout(io.StringIO()): Q=runpy.run_path(str(D/'pair-trend.py'),run_name='x')
X,ME,phase,ecl,season=[Q[k] for k in('X','ME','phase','ecl','season')]
print({k:len(v) for k,v in X.items() if k in ME.values()})
for b in('g','r','i','r2'):
    v=X[ME[b]]; w=v[~ecl(phase(v[:,0]))]; s=np.array(season(w[:,1])); print(b,len(v),'outside',len(w),[(int(y),int((s==y).sum()),len(np.unique(np.floor(w[s==y,1]))),round(float(np.median(w[s==y,2])),3)) for y in np.unique(s)])
