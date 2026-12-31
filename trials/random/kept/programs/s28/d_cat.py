# d_cat.py : DECaPS DR2 catalogue in the circle, r 14-20 (Astro Data Lab)
from net import get
c=['obj_id','ra','dec','epochmean','posstdev']+[f'{a}_{b}' for a in('mean_mag','mean','err','stdev','nmag_ok','fracflux_avg','rchi2_avg','dqflags_any') for b in'grizy']
q=f"SELECT {','.join(c)} FROM decaps_dr2.object WHERE CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',265.2357,-48.1063,0.2))=1 AND mean_mag_r BETWEEN 14 AND 20"
b=get('https://datalab.noirlab.edu/tap/sync','decaps.csv',release='DECaPS DR2, Astro Data Lab',params=dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',MAXREC=200000,QUERY=q),bad=lambda b:b[:5]!=b'obj_i',timeout=300,maxmb=60)
print(len(b),len(b.splitlines())-1); print(b[:900].decode())
