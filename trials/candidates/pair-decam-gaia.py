# ADDED before our star's DECam numbers were looked at: the old Gaia list ends 0.12 degrees east of our star, so chips were half empty. Gaia DR3 around the star, from a VizieR copy.
import urllib.request,urllib.parse,pathlib,csv,hashlib
D=pathlib.Path(__file__).parent; O=D.parents[1]/'data/candidates/pair/decam'; O.mkdir(parents=True,exist_ok=True)
u='https://vizier.idia.ac.za/viz-bin/asu-tsv?'+urllib.parse.urlencode({'-source':'I/355/gaiadr3','-c':'139.95098-15.71917','-c.rd':'0.36','-out':'Source,RA_ICRS,DE_ICRS,Gmag,BP-RP,pmRA,pmDE','-out.max':'60000'})
b=urllib.request.urlopen(u,timeout=200).read(); (O/'gaia.tsv').write_bytes(b); print(len(b),hashlib.sha256(b).hexdigest())
L=[l.split('\t') for l in b.decode().splitlines() if l and l[0]!='#']; R=[[x.strip() for x in l] for l in L if len(l)==7 and l[0].strip().isdigit()]
w=csv.writer(open(O/'gaia.csv','w')); w.writerow(['source_id','ra','dec','phot_g_mean_mag','bp_rp','pmra','pmdec']); w.writerows(R); print('stars',len(R),'ours in it',any(r[0]=='5683319842414951936' for r in R))
