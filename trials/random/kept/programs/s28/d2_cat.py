# d2_cat.py : same as d_cat.py (which failed: this service does not know POINT) with a box; the circle is cut later
from net import get
c=['obj_id','ra','dec','epochmean','posstdev']+[f'{a}_{b}' for a in('mean_mag','mean','err','stdev','nmag_ok','fracflux_avg','rchi2_avg','dqflags_any') for b in'grizy']
q=f"SELECT {','.join(c)} FROM decaps_dr2.object WHERE ra BETWEEN 264.936 AND 265.5355 AND dec BETWEEN -48.3063 AND -47.9063 AND mean_mag_r BETWEEN 14 AND 20"
b=get('https://datalab.noirlab.edu/tap/sync','decaps_box.csv',release='DECaPS DR2, Astro Data Lab',params=dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',MAXREC=200000,QUERY=q),bad=lambda b:b[:5]!=b'obj_i',timeout=300,maxmb=60)
if b: print(len(b),len(b.splitlines())-1); print(b[:1400].decode())
