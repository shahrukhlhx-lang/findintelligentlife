# ADDED 31 December 2026, 23:47, asked by a reader: the fading with each night counted once.
# Corrected 1 January 2027: the first version took the comparison stars off twice (0.090, 0.134, 0.086, 0.117). pair-depth.py does it already. Found by an AI agent that had only the public folder.
import runpy,io,contextlib,numpy as np
import pathlib; D=str(pathlib.Path(__file__).parent)+"/"
with contextlib.redirect_stdout(io.StringIO()): Q=runpy.run_path(D+'pair-depth.py',run_name='x')
B,phase,ecl,season=[Q[k] for k in('B','phase','ecl','season')]
import json; J=json.load(open(D+'../../data/candidates/pair/trend.json'))
def line(Y,d):
    Y=np.array(Y,float);d=np.array(d);p=np.polyfit(Y,d,1);r=d-np.polyval(p,Y);S=((Y-Y.mean())**2).sum();s=np.sqrt((r**2).sum()/(len(Y)-2)/S);n=len(Y);jk=np.array([np.polyfit(np.delete(Y,i),np.delete(d,i),1)[0] for i in range(n)]);j=np.sqrt((n-1)/n*((jk-jk.mean())**2).sum());return p[0]*7,max(s,j)*7
for b in 'rg':
    v=B[b];o=~ecl(phase(v[:,0]));v=v[o];s=np.array([season(x) for x in v[:,1]]) if np.ndim(season(v[:,1]))==0 else season(v[:,1]);ni=np.floor(v[:,1]);out=[]
    for y in np.unique(s):
        k=s==y;N=np.unique(ni[k]);m=[np.median(v[k&(ni==n),2]) for n in N];off=0;med=np.median(v[k,2]);out.append((int(y),int(k.sum()),len(N),float(np.median(m))-off,med-off))
    print(b,[(a,n,q,round(x,3),round(z,3)) for a,n,q,x,z in out]); print(' by nights',np.round(line([a[0] for a in out],[a[3] for a in out]),4),' by points',np.round(line([a[0] for a in out],[a[4] for a in out]),4),' nights, without 2017',np.round(np.array(line([a[0] for a in out[1:]],[a[3] for a in out[1:]]))*6/7,4)); print(' total nights',len(np.unique(ni)))
print('keys',list(B))
P=1/0.1443035744878767; T0=2455197.5+2718.5792866244074
n=np.floor((59500+2400000.5-T0)/P); print('P',P,'deep mid BJD',T0+(n+.6270570632392761)*P,'shallow',T0+(n+.1265947177140742)*P)
for b in B:
    if b in 'rg' : continue
    v=B[b];e=ecl(phase(v[:,0]));w=v[~e];s=season(w[:,1]); print(b,len(v),len(w),[(int(y),int((s==y).sum()),len(np.unique(np.floor(w[s==y,1]))),round(float(np.median(w[s==y,2])),3)) for y in np.unique(s)])
for b in 'rg':
    j=J[b]; print(b,'2018-2024',np.round(np.array(line(j['Y'][1:],j['d'][1:]))*6/7,4))
