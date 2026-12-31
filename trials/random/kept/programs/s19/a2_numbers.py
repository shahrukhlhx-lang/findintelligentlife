# a2_numbers.py : numbers of the odd shapes; all neighbours within 6 arcsec; rhythm list 44-49 days; writes list_odd.csv for pics2.py
import csv,numpy as np; from astropy.time import Time
R={r['source_id']:r for r in csv.DictReader(open('raw/gaia_dr4.csv'))}; D=list(csv.DictReader(open('raw/gaia_dr3.csv'))); z=np.load('raw/lc.npz')
def c(s): k=z['sid']==int(s); t,f,e=z['t'][k],z['f'][k],z['e'][k]; g=np.isfinite(t*f*e); o=np.argsort(t[g]); return t[g][o],f[g][o],e[g][o]
def date(t): return Time(2455197.5+t,format='jd').iso[:10]
def near(s):
    r=R[s]; a,d=float(r['ra']),float(r['dec'])
    for q in D:
        x=np.hypot((float(q['ra'])-a)*np.cos(np.radians(d)),float(q['dec'])-d)*3600
        if .02<x<6: print('     neighbour DR3',q['source_id'],'%.2f arcsec G %s'%(x,q['phot_g_mean_mag'][:5]))
s='4836153481901891072'; t,f,e=c(s); m=np.median(f); print(s,'n',len(t),date(t[0]),date(t[-1]),'middle error %.3f'%np.median(e/m)); near(s)
for a in range(1700,3700,100):
    k=(t>=a)&(t<a+100)
    if k.sum(): print('   days %d-%d (%s) n %d mean %.3f +- %.3f'%(a,a+100,date(a),k.sum(),np.average(f[k]/m,weights=e[k]**-2.),m**-1*np.sqrt(1/np.sum(e[k]**-2.))))
s='4836134794500044544'; t,f,e=c(s); m=np.median(f); print(s,'n',len(t),'middle error %.3f'%np.median(e/m)); near(s)
for i in np.flatnonzero(abs(f/m-1)>.15): print('   day %.3f (%s) flux %.3f +- %.3f'%(t[i],date(t[i]),f[i]/m,e[i]/m))
i=[j for j in np.flatnonzero(f/m>1.3)]; [print('   other measurements within 1 day of day %.2f:'%t[j],[(round(float(t[k]-t[j]),3),round(float(f[k]/m),3)) for k in np.flatnonzero(abs(t-t[j])<1) if k!=j]) for j in i]
for s in('4836140670013997824','4836140670015677056'): print(s); near(s)
A=list(csv.DictReader(open('shapes.csv'))); keys=list(R); al=[a for a in A if 44<float(a['period'])<49]; print('stars with best rhythm 44-49 days:',len(al),'of',len(A),'judged; power above 0.5:',sum(float(a['power'])>.5 and int(a['n'])>60 for a in al)); 
for a in sorted(al,key=lambda a:-float(a['power'])): r=R[keys[int(a['i'])]]; print('  ',r['source_id'],r['ra'][:9],r['dec'][:9],'G',a['G'][:5],'n',a['n'],'P',a['period'][:7],'power',a['power'][:5])
print('two Gaia clocks: 1/(1/62.97+2/365.25) = %.2f days, 1/(1/62.97-2/365.25) = %.2f days'%(1/(1/62.97+2/365.25),1/(1/62.97-2/365.25)))
csv.writer(open('list_odd.csv','w')).writerows([[s]+[R[s][k] for k in('ra','dec','pmra','pmdec')] for s in('4836153481901891072','4836134794500044544','4836134721484411008','4836148194796721536','4836135000658477184','4836152313670481280','4836156917875728256','4836140670013997824')])
