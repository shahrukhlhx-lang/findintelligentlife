# A and B against single stars: how old would one star be that is so bright for its colour? models BHAC15 (Gaia bands); slope with metals from near stars, if Gaia answers
import runpy,pathlib,re,csv,io,numpy as np
D=pathlib.Path(__file__).resolve().parent; N=runpy.run_path(str(D/'slow-net.py')); get,tap,ESA=N['get'],N['tap'],N['ESA']
b=get('http://perso.ens-lyon.fr/isabelle.baraffe/BHAC15dir/BHAC15_iso.GAIA','bhac15.txt',timeout=40,maxmb=1.2)
if b:
    age=None; T={}; h=None
    for l in b.decode('latin1').splitlines():
        m=re.search(r't \(Gyr\)\s*=\s*([\d.]+)',l)
        if m: age=float(m[1]); T[age]=[]; continue
        if 'M/Ms' in l: h=l.replace('!',' ').split()
        w=l.split()
        if age and w and re.match(r'^[\d.]+$',w[0]) and len(w)>8: T[age].append([float(x) for x in w])
    print(h); g,bp,rp=[next(i for i,x in enumerate(h) if x==k) for k in('G','G_BP','G_RP')]
    for nm,c0,M,E in(('A',1.4326,12.924+5*np.log10(3.7200/100),(0,.083)),('B',None,None,(0,.03))):
        if c0 is None: continue
        for e in E:
            print(nm,'dust',e,'colour',round(c0-1.34*e,3),'M_G',round(M-2.6*e,2),'single star of that colour, M_G by age (Myr):',{round(a*1000,1):round(float(np.interp(c0-1.34*e,(r:=np.array(v)[np.array(v)[:,0]>.3])[:,bp][::-1]-r[:,rp][::-1],r[:,g][::-1])),2) for a,v in T.items() if a>.004})
a=tap(ESA,'dr3_metal.csv',"SELECT g.parallax,g.phot_g_mean_mag,g.bp_rp,a.mh_gspspec FROM gaiadr3.gaia_source AS g JOIN gaiadr3.astrophysical_parameters AS a USING(source_id) WHERE g.parallax>14 AND g.bp_rp BETWEEN 1.25 AND 1.5 AND g.phot_g_mean_mag<11 AND a.mh_gspspec IS NOT NULL AND a.flags_gspspec LIKE '000000%'",timeout=60)
if a:
    L=list(csv.DictReader(io.StringIO(a))); x=np.array([[float(r[k]) for k in r] for r in L]); M=x[:,1]+5*np.log10(x[:,0]/100); k=(M>5)&(M<8.5); A=np.c_[np.ones(k.sum()),x[k,2]-1.4,x[k,3]]; 
    for _ in range(5): c,*_=np.linalg.lstsq(A,M[k],rcond=None); r=M[k]-A@c; q=np.flatnonzero(k); k[q[abs(r)>.35]]=False; A=np.c_[np.ones(k.sum()),x[k,2]-1.4,x[k,3]]
    print('near stars with metals',len(L),'used',k.sum(),'M_G at 1.4, slope colour, slope per dex',c.round(3),'scatter',np.std(r).round(3))
