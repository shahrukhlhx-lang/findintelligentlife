# comparison stars by the rule of the plan, saved as a list first, then their ZTF curves (20 object numbers per question)
import runpy,pathlib,csv,io,pickle,numpy as np
N=runpy.run_path(str(pathlib.Path(__file__).with_name('pair-net.py'))); get,H,RA,DE=[N[k] for k in('get','H','RA','DE')]
A=pickle.load(open(H/'objects.pkl','rb')); G,R=A['314112200003297'],A['314212200006514']
def col(L,k): return np.array([r[k] for r in L])
def sep(a,d,L): return np.hypot((col(L,'ra')-a)*np.cos(np.radians(DE)),col(L,'dec')-d)*3600
mg,mr=17.38295,16.74219; out=[]
for g in G:
    if abs(g['medianmag']-mg)>.7 or g['ngoodobsrel']<140 or g['oid']=='314112200003297': continue
    s=sep(g['ra'],g['dec'],R); i=s.argmin(); r=R[i]
    if s[i]>1.0 or r['ngoodobsrel']<.7*222 or abs(r['medianmag']-mr)>.4 or abs(g['medianmag']-r['medianmag']-(mg-mr))>.25: continue
    if (s<5).sum()>1 or (sep(g['ra'],g['dec'],G)<5).sum()>1: continue
    out.append((float(np.hypot((g['ra']-RA)*np.cos(np.radians(DE)),g['dec']-DE)),g['oid'],r['oid'],g['ra'],g['dec'],g['medianmag'],r['medianmag']))
out.sort(); print(len(out),'fit the rule'); out=out[:100]; print('furthest',out[-1][0],'deg')
with open(pathlib.Path(__file__).with_name('pair-comparison.csv'),'w') as f: w=csv.writer(f); w.writerow('deg_away,oid_g,oid_r,ra,dec,g,r'.split(',')); w.writerows([(round(o[0],4),*o[1:]) for o in out])
ids=['314112200003297','314212200006514','314312200006160','1356201100003570']+[o[j] for o in out for j in(1,2)]
for k in range(0,len(ids),20):
    b=get('https://irsa.ipac.caltech.edu/cgi-bin/ZTF/nph_light_curves',f'zc/{k:03d}.csv',[('ID',i) for i in ids[k:k+20]]+[('FORMAT','CSV'),('BAD_CATFLAGS_MASK','32768')],timeout=300)
    print(k,len(b) if b else None,len({r['oid'] for r in csv.DictReader(io.StringIO(b.decode()))}) if b else '',flush=True)
