# Comparison stars for ASAS-SN, from Gaia only, before any brightness of the ASAS-SN file was read. Like ours in brightness and colour, alone within 32 arcsec, and with 0.5 to 1.6 times the neighbour light of ours within 75 arcsec (changed after a check, 31 December 2026).
import csv,math,pathlib
D=pathlib.Path(__file__).parent; G=[]
for r in csv.DictReader(open(D.parents[1]/'data/candidates/pair/decam/gaia.csv')):
    try: G.append((float(r['ra']),float(r['dec']),float(r['phot_g_mean_mag']),float(r['bp_rp']),r['source_id'],r['pmra'],r['pmdec']))
    except ValueError: pass
def dirt(s,rad): return sum(10**(-.4*(g[2]-s[2])) for g in G if .8<math.hypot((g[0]-s[0])*.9626,g[1]-s[1])*3600<rad)
C=[]
for s in G:
    d=math.hypot((s[0]-139.95098)*.9626,s[1]+15.71917)*60
    if 1<d<26 and abs(s[2]-16.77)<.3 and abs(s[3]-1.06)<.3 and math.hypot(float(s[5] or 0),float(s[6] or 0))<25 and dirt(s,32)<.12 and .5*9.46<dirt(s,75)<1.6*9.46: C.append((d,s,dirt(s,32),dirt(s,75)))
C.sort(key=lambda c:c[0]); print(len(C)); w=csv.writer(open(D/'pair-asassn-stars.csv','w')); w.writerow(['nr','source_id','ra','dec','G','bp_rp','arcmin_away','light_32arcsec','light_75arcsec'])
for n,(d,s,a,b) in enumerate(C[:18],1): w.writerow([n,s[4],round(s[0],5),round(s[1],5),s[2],round(s[3],2),round(d,1),round(a,3),round(b,2)]); print(n,round(s[0],5),round(s[1],5),s[2],round(b,1))
