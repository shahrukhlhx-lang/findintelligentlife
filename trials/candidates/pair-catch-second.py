# Secondary looks of pair-catch-plan.md, no verdict: run after pair-catch-test.py --ours.
import importlib.util,sys,pathlib,numpy as np
sys.argv=['x','--ours']; s=importlib.util.spec_from_file_location('t',pathlib.Path(__file__).parent/'pair-catch-test.py'); t=importlib.util.module_from_spec(s); s.loader.exec_module(t); H=t.A4[:2]
Z=lambda x:t.line(np.array(x,float),np.array([t.ZR[u] for u in x]))
for x in (range(2018,2025),range(2019,2025)): print('ZTF red, same seasons',x[0],x[-1],'D = %+.3f +- %.3f'%Z(list(x)))
L={'ATLAS c, four telescopes':(t.A4,'c',2015,2026,2018,2024,(),4),'ATLAS o, Hawaii two, 2016-2025':(H,'o',2015,2026,2016,2025,(),5),'ATLAS o, before 2018 and 2025 too':(t.A4,'o',2015,2026,2016,2025,(),6),'Mt. Lemmon':(['catalina_lemmon'],'',2015,2026,2016,2026,(),3)}
for a in t.A4: L[a+' o alone']=([a],'o',2015,2026,2016,2025,(),3); L[a+' c alone']=([a],'c',2015,2026,2016,2025,(),3)
for n,a in L.items():
    try:
        z=t.T(*a); r=z.study(z.Y[:,0],None,200)
        if r: t.show(n,z,r)
        else: print('  ',n+': not enough nights or seasons; nights per season of our star',{int(u):int((t.season(z.t[np.isfinite(z.Y[:,0])])==u).sum()) for u in np.unique(t.season(z.t))})
    except Exception as e: print('  ',n+': no answer,',type(e).__name__,e)
