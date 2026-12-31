# turning spotted stars (ASAS-SN variables II/366, class ROT) near A and B: like brightness, colour, period under 10 d; saved before their curves are asked
import runpy,pathlib,csv,numpy as np
D=pathlib.Path(__file__).resolve().parent; N=runpy.run_path(str(D/'slow-net.py')); get,S=N['get'],N['S']; out=[]
for s,v in S.items():
    b=get('https://vizier.idia.ac.za/viz-bin/asu-tsv',f'usual_{s}.tsv',{'-source':'II/366/catv2021','-c':f"{v['ra']}{v['de']:+}",'-c.rd':'25','-out.max':'9999','-out.add':'_r','-out.all':'1','Type':'ROT*'},timeout=200)
    if b is None: continue
    L=[x.split('\t') for x in b.decode('utf8','replace').split('\n') if x and x[0]!='#']; h=[c.strip() for c in L[0]]; R=[dict(zip(h,[z.strip() for z in r])) for r in L[3:] if len(r)==len(h)]; print(s,len(R),h); print(R[0] if R else '')
    out.append((s,R))
import pickle; pickle.dump(out,open(N['H']/'usual.pkl','wb'))
