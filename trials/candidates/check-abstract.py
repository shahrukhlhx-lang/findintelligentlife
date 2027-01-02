# The brightness numbers in the abstract of version 2, from two small files in this folder. Needs Python 3 and numpy.   Run:  python3 check-abstract.py
# check-data-ztf.csv: public ZTF light curves without flags, this star only outside its eclipses. check-data-atlas-catalina.csv: our measurements, one value per night and telescope, after the calibration (made by pair-catch-measure.py and pair-catch-test.py).
import csv,collections,pathlib,numpy as np
H=pathlib.Path(__file__).resolve().parent
season=lambda t:np.floor((np.asarray(t)-58331)/365.25).astype(int)+2018          # named by its first year, from August
def fit(x,y):                                                                     # straight line: slope, error = larger of the usual one and leaving out one season
    x,y=np.array(x,float),np.array(y); n=len(x); c=np.polyfit(x,y,1); r=y-np.polyval(c,x); e=np.sqrt((r@r)/(n-2)/((x-x.mean())**2).sum())
    j=np.array([np.polyfit(np.delete(x,i),np.delete(y,i),1)[0] for i in range(n)]); return c[0],max(e,np.sqrt((n-1)/n*((j-j.mean())**2).sum()))
def report(text,ours,others,years,length,tested=None):                          # each comparison star is held against all the others, never against itself; tested: the same stars on the nights of this star
    M=np.array([[o[y] for y in years] for o in others]); M=M-M.mean(1)[:,None]; mid=np.median(M,0); s,e=fit(years,np.array([ours[y] for y in years])-mid)
    T=np.array([[o[y] for y in years] for o in (tested or others)]); k=np.array([fit(years,T[i]-np.median(np.delete(M,i,0),0))[0] for i in range(len(T))])*length
    print(f'{text}: {s*length:.3f} +- {e*length:.3f} mag; {(abs(k)>=abs(s*length)).sum()} of {len(k)} comparison stars changed as much, largest {abs(k).max():.3f}')
Z=collections.defaultdict(list)
for r in csv.DictReader(open(H/'check-data-ztf.csv')): Z[r['band'],r['star']].append((float(r['mjd']),float(r['mag'])))
def medians(v): v=np.array(v); s=season(v[:,0]); return {int(u):float(np.median(v[s==u,1])) for u in np.unique(s) if (s==u).sum()>=5}
for first in(2018,2017):
    for b in 'rg':
        me=medians(Z[b,'this star']); years=[y for y in range(first,2025)]; oth=[m for (c,s),v in Z.items() if c==b and s!='this star' and all(y in (m:=medians(v)) for y in years)]
        report(f'ZTF {b}, seasons {first} to 2024',me,oth,years,2024-first)
v=np.array(Z['r','this star']); nights=np.floor(v[:,0]); N=np.array([(v[nights==n,0].mean(),np.median(v[nights==n,1])) for n in np.unique(nights)]); s=season(N[:,0]) # each night counted once
years=list(range(2017,2025)); oth=[m for (c,k),q in Z.items() if c=='r' and k!='this star' and all(y in (m:=medians(q)) for y in years)]; report('ZTF r, seasons 2017 to 2024, each night of this star counted once',{y:float(np.median(N[s==y,1])) for y in years},oth,years,7)
A=collections.defaultdict(list)
for r in csv.DictReader(open(H/'check-data-atlas-catalina.csv')): A[r['survey'],r['star']].append((float(r['mjd']),r['telescope'],float(r['change']),r['in_eclipse_of_this_star']=='1'))
def seasons(v,lo,hi,cut=False):
    v=[a for a in v if not(cut and a[3])]                                                             # one value per season, with a constant step for each telescope, outliers weighed down
    s=season([a[0] for a in v]); k=np.array([a[1] for a in v]); y=np.array([a[2] for a in v]); o=(s>=lo)&(s<=hi); s,k,y=s[o],k[o],y[o]
    c=collections.Counter(zip(k,s)); o=np.array([c[a]>=3 for a in zip(k,s)]); s,k,y=s[o],k[o],y[o]; c=collections.Counter(s); o=np.array([c[a]>=8 for a in s]); s,k,y=s[o],k[o],y[o]
    U,K=np.unique(s),np.unique(k); B=np.c_[(s[:,None]==U)*1.,(k[:,None]==K[1:])*1.]; w=np.ones(len(y))
    for _ in range(12): b=np.linalg.lstsq(B*w[:,None],y*w,rcond=None)[0]; r=y-B@b; e=1.4826*np.median(abs(r))+1e-6; w=np.sqrt(np.minimum(1,1.5/np.maximum(abs(r)/e,1e-9)))
    return {int(u):float(a) for u,a in zip(U,b)}
for n,lo,years in(('ATLAS',2017,range(2018,2025)),('CATALINA',2019,range(2019,2025))):
    C=[v for (a,s),v in A.items() if a==n and s!='this star']; report(f'{n}, seasons {years[0]} to 2024, per six years',seasons(A[n,'this star'],lo,2025,True),[seasons(v,lo,2025) for v in C],list(years),6,[seasons(v,lo,2025,True) for v in C])
