# Extra check, no rule changes (pair-catch-plan.md): the made-up fading of 0.09 goes into the raw brightness of one comparison star, BEFORE every correction. Does it come out at the same size? Our star is not opened.
import importlib.util,sys,pathlib,collections,numpy as np
sys.argv=['x']; s=importlib.util.spec_from_file_location('t',pathlib.Path(__file__).parent/'pair-catch-test.py'); t=importlib.util.module_from_spec(s); s.loader.exec_module(t)
for name,a in t.TESTS.items():
    z0=t.T(*a); by=collections.defaultdict(list); G=[]
    for r in t.RAW:
        if r['source'] in a[0] and r['filter']==a[1]: by[r['star']].append(r)
    for j in z0.cmp:
        d0=z0.D(z0.Y[:,j],j); R=by[t.ID[j]]; old=[r['m15'] for r in R]
        for r in R:
            if r['m15']!='': r['m15']=str(float(r['m15'])+.09*(float(r['mjd'])-59500)/365.25/6)
        z=t.T(*a); d1=z.D(z.Y[:,j],j)
        for r,o in zip(R,old): r['m15']=o
        if d0 and d1: G.append(d1[0]-d0[0])
    G=np.array(G); print(f'{name}: put in 0.090 before the correction, {len(G)} comparison stars: came out middle {np.median(G):.4f}, smallest {G.min():.4f}, largest {G.max():.4f}',flush=True)
