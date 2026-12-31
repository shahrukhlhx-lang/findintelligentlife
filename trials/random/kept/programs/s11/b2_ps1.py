# b2_ps1.py <shot> <ra> <dec> <imax> : Pan-STARRS mean catalogue. TAPVizieR did not answer (one try timed out, the second was stopped by hand), so the older VizieR address, then MAST
import sys,csv,io; from lib import *
n,R,D,im=sys.argv[1:5]; C='RAJ2000,DEJ2000,objID,Qual,gmag,rmag,imag,zmag,ymag,e_rmag,e_imag,Nd,Ng,Nr,Ni'.split(',')
f=get(n,'https://vizier.cds.unistra.fr/viz-bin/asu-tsv','ps1_raw.tsv',{'-source':'II/349/ps1','-c':f'{R} {D}','-c.rd':'0.205','-out.max':'200000','-out':','.join(C),'imag':'<'+im},release='Pan-STARRS DR1 (VizieR II/349)',timeout=100,tries=2)
if f:
    L=[l.split('\t') for l in f.read_text().splitlines() if l and l[0]!='#']; h=L[0]; rows=[[x.strip() for x in l] for l in L[3:]]
else:
    f=get(n,'https://catalogs.mast.stsci.edu/api/v0.1/panstarrs/dr1/mean.csv','ps1_mast.csv',dict(ra=R,dec=D,radius='0.205',pagesize='200000',columns='[raMean,decMean,objID,qualityFlag,gMeanPSFMag,rMeanPSFMag,iMeanPSFMag,zMeanPSFMag,yMeanPSFMag,rMeanPSFMagErr,iMeanPSFMagErr,nDetections,ng,nr,ni]',**{'nDetections.gte':'6','iMeanPSFMag.lt':im}),release='Pan-STARRS DR1 mean (MAST)',timeout=280)
    h=C; rows=[[('' if x.startswith('-999') else x) for x in r] for r in list(csv.reader(io.StringIO(f.read_text())))[1:]]
csv.writer(open(W/f's{n}/ps1.csv','w')).writerows([h]+rows); print(len(rows),rows[0])
