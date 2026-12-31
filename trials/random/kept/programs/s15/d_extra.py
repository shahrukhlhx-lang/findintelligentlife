# d_extra.py : shot 15, added after seeing that the reddest objects are all at the limit of the telescope: the 10 objects that differ most from others of the same brightness. Replaces picked.csv for one run of c_sheet.py (old list kept as picked_plan.csv)
import csv,shutil,os,numpy as np
if not os.path.exists('picked_plan.csv'): shutil.copy('picked.csv','picked_plan.csv')
O=[r for r in csv.DictReader(open('objects.csv'))]; H=list(O[0]); G=[r for r in O if r['z']!='nan' and float(r['n_used'])>=40]; G.sort(key=lambda r:-abs(float(r['z'])))
w=csv.writer(open('picked.csv','w')); w.writerow(['why']+H)
for r in G[:10]: w.writerow(['unlike']+[str(int(float(r['id']))),r['ra'],r['dec']]+['%.3f'%float(r[k]) for k in H[3:]]); print({k:round(float(r[k]),3) for k in H})
print('objects with 40+ measurements',len(G),'|z|>4:',sum(abs(float(r['z']))>4 for r in G))
