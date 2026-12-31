# m_match.py : my 9 blobs and the glow against the eRASS1 main catalogue (HEASARC)
import csv,pathlib,numpy as np,warnings; warnings.filterwarnings('ignore')
from astropy.table import Table
H=pathlib.Path(__file__).parent; t=Table.read(H/'raw/erass1main.vot',format='votable'); ra,de=np.array(t['ra']),np.array(t['dec'])
sep=lambda a,d:np.hypot((ra-a)*np.cos(np.radians(d)),de-d)*3600
for i,o in enumerate(csv.DictReader(open(H/'blobs.csv'))):
    s=sep(float(o['ra']),float(o['dec'])); j=s.argmin(); print(i+1,o['ra'],o['dec'],'nearest',t['name'][j],round(s[j],1),'arcsec, likelihood',t['b0_detect_likelihood'][j],'ext',t['extent_likelihood'][j])
s=sep(131.2662,-70.4793)
print('inside the glow'); [print(t['name'][j],round(s[j]),'arcsec from the middle; det.likelihood',round(float(t['b0_detect_likelihood'][j]),1),'ext',t['extent_likelihood'][j],'cluster id',t['cluster_id'][j],'counts',round(float(t['b1_counts'][j]),1),'+-',round(float(t['b1_counts_error'][j]),1),'exposure s',round(float(t['b1_exposure'][j]))) for j in np.argsort(s) if s[j]<220]
