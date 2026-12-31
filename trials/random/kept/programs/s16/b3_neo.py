# b3_neo.py name : NEOWISE single exposures averaged per half-year visit (quality cuts: cc_flags 0000, qi_fact>0, saa_sep>0)
import csv,sys,numpy as np
R=[r for r in csv.DictReader(open(f'raw/second/{sys.argv[1]}_neo.csv')) if r['cc_flags']=='0000' and float(r['qi_fact'])>0 and float(r['saa_sep'])>0 and r['w1sigmpro']]
t=np.array([float(r['mjd']) for r in R]); w=np.array([float(r['w1mpro']) for r in R]); e=np.array([float(r['w1sigmpro']) for r in R]); v=np.round((t-t.min())/182.6); print('exposures',len(t))
for q in np.unique(v): k=v==q; print('MJD %.0f n %d W1 %.3f +- %.3f'%(t[k].mean(),k.sum(),np.average(w[k],weights=e[k]**-2),np.sqrt(1/np.sum(e[k]**-2))))
