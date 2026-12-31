# DECam: which exposures are out of eclipse, public, and what would the ZTF fading predict? No DECam brightness is read. Input: list of files from the NOIRLab archive (dates only).
import json,sys,runpy,pathlib,csv,datetime,math,numpy as np
D=pathlib.Path(__file__).parent; T_=runpy.run_path(str(D/'pair-trend.py'),run_name='x'); X,ME,P,T0,PH1,PH2,line,mids=[T_[k] for k in('X','ME','P','T0','PH1','PH2','line','mids')]
Z={}
for b in 'gr':
    v=X[ME[b]]; o=~T_['ecl'](T_['phase'](v[:,0])); m=mids(v[o,1],v[o,2]); Y=np.array(sorted(m)); Z[b]=(58331+(Y-2018+.5)*365.25,np.array([m[y] for y in Y]))
seen={}
for r in json.load(open(sys.argv[1])):
    t=datetime.datetime.fromisoformat(r['dateobs_center'][:19]); mjd=(t-datetime.datetime(1858,11,17)).total_seconds()/86400; k=(r['ifilter'][:2].strip(),r['dateobs_center'][:16])
    if r['release_date'][:10]>'2026-12-31': continue
    if k in seen and '_v1' in seen[k][-1]: continue
    seen[k]=(mjd,round(float(r['exposure'])),round((r['ra_center']-139.95098)*.963,2),round(r['dec_center']+15.71917,2),r['md5sum'],r['archive_filename'].split('/')[-1])
rt=(139.95098,-15.71917); w=csv.writer(open(D/'pair-decam-pictures.csv','w')); w.writerow(['filter','date','mjd','exposure','dra','ddec','orbit','eclipse','md5','file'])
for (f,d),v in sorted(seen.items()):
    ph=((v[0]-T0)/P)%1; dd=lambda c:abs((ph-c+.5)%1-.5); e=bool(dd(PH1-.016)<.03 or dd(PH2+.0045)<.03); w.writerow([f,d,round(v[0],4),*v[1:4],round(ph,3),e,*v[4:]])
    g='g' if f=='g' else 'r'; pr=np.interp(v[0],*Z[g])-Z[g][1][0]; print(f'{f:3}{d} {v[1]:4}s off {v[2]:5} {v[3]:5} orbit {ph:.3f}','ECLIPSE' if e else '       ',f'ZTF {g} predicts {pr:+.3f}',v[-1][-10:])
