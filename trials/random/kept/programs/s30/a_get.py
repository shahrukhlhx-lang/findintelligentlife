# a_get.py : Pan-STARRS DR2 mean catalogue in the circle (MAST) and list of picture files
from net import get
c=['objID','raMean','decMean','nDetections','qualityFlag']+[b+k for k in('MeanPSFMag','MeanPSFMagErr','MeanPSFMagStd','MeanPSFMagNpt','MeanKronMag') for b in'grizy']
b=get('https://catalogs.mast.stsci.edu/api/v0.1/panstarrs/dr2/mean.csv','ps1_mean.csv',release='Pan-STARRS DR2 mean',params={'ra':91.7855,'dec':-15.1970,'radius':.2,'nDetections.gte':8,'rMeanPSFMag.gte':14,'rMeanPSFMag.lte':20.5,'pagesize':50000,'columns':'['+','.join(c)+']'},timeout=300,maxmb=30)
print(len(b),len(b.splitlines())-1); print(b[:700].decode())
b=get('https://ps1images.stsci.edu/cgi-bin/ps1filenames.py','ps1_files.txt',release='Pan-STARRS DR2 stack pictures',params=dict(ra=91.7855,dec=-15.1970,filters='grizy',type='stack')); print(b.decode())
