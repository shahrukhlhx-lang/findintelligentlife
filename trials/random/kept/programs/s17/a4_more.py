# a4_more.py : (1) ZTF minus Gaia motion after taking away the common offset, in units of the error; (2) every point seen only once or twice, with distance to the next bright star (Gaia G<12); light-curve list for a5
import csv,json,numpy as np
R=[r for r in csv.DictReader(open('stars.csv')) if r['bad']=='False' and r['gpmra'] not in('','nan')]; f=lambda k:np.array([float(r[k]) for r in R]); a,b=f('pmra')-f('gpmra'),f('pmdec')-f('gpmdec'); m=f('r')<17.5
print('stars',len(R),'common offset %.2f %.2f mas/yr'%(np.median(a),np.median(b))); a-=np.median(a); b-=np.median(b); s=np.hypot(a/f('epm'),b/f('epm')); print('scatter r<17.5: %.2f %.2f'%(1.4826*np.median(abs(a[m])),1.4826*np.median(abs(b[m]))),'above 4 errors:',(s>4).sum())
o=np.argsort(-s)[:10]; [print(R[i]['i'],R[i]['ra'][:9],R[i]['dec'][:8],'r',R[i]['r'][:5],'difference %.1f %.1f +- %.1f, %.1f errors'%(a[i],b[i],float(R[i]['epm']),s[i])) for i in o]
g=[(float(q['ra']),float(q['dec']),float(q['phot_g_mean_mag'])) for q in csv.DictReader(open('raw/gaia_dr3.csv')) if q['phot_g_mean_mag'] and float(q['phot_g_mean_mag'])<12]; print('bright stars',g)
z=np.load('curves.npz'); G=z['G']; P=np.nanmedian(z['P'],axis=1); c=np.isfinite(G).sum(1); mg=np.nanmedian(G,axis=1); K=[i for i in np.flatnonzero((c<=2)&(np.hypot(*P.T)<720)&(mg<19.5))]
al=[(float(q['ra']),float(q['dec']),q['phot_g_mean_mag']) for q in csv.DictReader(open('raw/gaia_dr3.csv'))]; out=[]
for i in K:
    r,d=129.5285+P[i,0]/3600/np.cos(np.radians(34.7125+P[i,1]/3600)),34.7125+P[i,1]/3600; D=lambda t:np.hypot((t[0]-r)*np.cos(np.radians(d)),t[1]-d)*3600; q=min(g,key=D); u=min(al,key=D); out.append((D(q),r,d,mg[i],np.flatnonzero(np.isfinite(G[i])).tolist(),D(u),u[2]))
for x in sorted(out,key=lambda x:-x[0]): print('%.5f %.5f r %.2f exposures %s; bright star %.0f arcsec; next Gaia star %.1f arcsec G %s'%(x[1],x[2],x[3],x[4],x[0],x[5],x[6][:5]))
json.dump([x for x in sorted(out,key=lambda x:-x[0])],open('passing.json','w'),default=float)
