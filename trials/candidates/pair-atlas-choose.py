# Chooses the ATLAS comparison stars by the rule of pair-atlas-plan.md, from Gaia only. No ATLAS number is touched.
import csv,math,pathlib
D=pathlib.Path(__file__).parent; R=D.parents[1]
G=[]
for r in csv.DictReader(open(R/'data/random/s4/g.csv')):
    try: G.append((float(r['ra']),float(r['dec']),float(r['phot_g_mean_mag']),r))
    except ValueError: pass
print('Gaia stars',len(G),'faintest',max(g[2] for g in G),'ra',min(g[0] for g in G),max(g[0] for g in G),'dec',min(g[1] for g in G),max(g[1] for g in G)); print(list(G[0][3]))
def sep(a,b,c,d): return math.hypot((a-c)*math.cos(math.radians(b)),b-d)*3600
def look(ra,de):
    n=sorted((sep(g[0],g[1],ra,de),g[2],g[3]) for g in G if abs(g[1]-de)<.02 and abs(g[0]-ra)<.02) if False else sorted([(sep(g[0],g[1],ra,de),g[2],g[3]) for g in G if abs(g[1]-de)<.02 and abs(g[0]-ra)<.021],key=lambda x:x[0])
    return n
def test(n): m=n[0]; return [(round(s,1),round(g-m[1],2)) for s,g,_ in n[1:] if s<8 and g-m[1]<3]
me=look(139.95098,-15.71917); print('ours',me[0][0],me[0][1],'within 8 arcsec',[(round(s,1),round(g,2)) for s,g,_ in me[1:] if s<8],'fails',test(me)); print('brighter within 60',[(round(s,1),round(g,2)) for s,g,_ in me[1:] if s<60 and g<me[0][1]-1])
out=[('ours',me[0][2],'')]; bad=0
for c in csv.DictReader(open(D/'pair-comparison.csv')):
    n=look(float(c['ra']),float(c['dec']))
    if not n or n[0][0]>1.5: bad+=1; print('no Gaia match',c['oid_r']); continue
    if test(n): bad+=1; continue
    if len(out)<=40: out.append(('comparison',n[0][2],c['oid_r']))
k=list(G[0][3]); sid='source_id'
with open(D/'pair-atlas-stars.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['kind','source_id','ra','dec','pmra','pmdec','g','ztf_red'])
    for a,r,o in out: w.writerow([a,r[sid],r['ra'],r['dec'],r.get('pmra',''),r.get('pmdec',''),r['phot_g_mean_mag'],o])
print('chosen',len(out)-1,'left out of 100',bad)
