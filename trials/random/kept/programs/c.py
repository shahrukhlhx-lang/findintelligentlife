import numpy as np, csv
def load(p):
    r=list(csv.DictReader(open(p))); d={}
    for k in r[0]:
        v=[x[k] for x in r]
        if k in('source_id','phot_variable_flag','phot_variable_best_class'): d[k]=np.array(v)
        else: d[k]=np.array([float(x) if x not in('','null','NaN') else np.nan for x in v])
    return d
