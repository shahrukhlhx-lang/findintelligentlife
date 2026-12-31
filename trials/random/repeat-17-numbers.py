# repeat-17-numbers.py : run inside the new folder of repeat-17.sh; numbers of shot 17 that no kept program prints, and the testing agent's own two stars
import csv,json,glob,re,numpy as np; from astropy.io import fits; from astropy.wcs import WCS
R=list(csv.DictReader(open('stars.csv'))); ok=[r for r in R if r['bad']=='False']; f=lambda L,k:np.array([float(r[k] or 'nan') for r in L]); P=json.load(open('pick.json'))
n=[len(glob.glob(f'raw/{k}/*')) for k in('cat','pic','lc','band')]; print('files: star lists %d, cut-outs %d, light curves %d, band %d'%tuple(n)); L=len({q['i'] for w in('motion','diff','bright','random') for q in P[w]}); print('different stars asked for light curves',L)
print('panels: passing 19, motion %d, random %d, band 12: %d'%(len(P['motion'])+3+4,len(P['random']),19*2+(len(P['motion'])+7)*2+len(P['random'])*2+12))
print('ten fastest: difference to Gaia in errors, largest %.2f'%max(q['diff'] for q in P['motion'])); print('brightness score, five largest',np.sort(f(ok,'dmscore'))[::-1][:5].round(2),'limit 5')
o=json.load(open('passing.json')); print('passing points',len(o),'within 35 arcsec of a bright star (unrounded)',sum(x[0]<=35 for x in o),'within 35.5',sum(x[0]<35.5 for x in o),'farther than 100',sum(x[0]>100 for x in o))
E=json.load(open('epochs.json')); print('points away from bright stars: place, exposure, share of light (7x7) in the brightest pixel, pixels above 5 noise in 15x15, next Gaia star')
for x in o[:14]:
    k=x[4][0]; h=fits.open(f'raw/pic/{x[1]:.5f}_{x[2]:.5f}_{k}.fits')[0]; im=h.data.astype(float); a,b=[int(round(float(v))) for v in WCS(h.header).all_world2pix(x[1],x[2],0)]; m=np.median(im); q=1.4826*np.median(abs(im-m)); c=im[b-3:b+4,a-3:a+4]-m; print('  %.5f %.5f exp %d share %.2f pixels %d Gaia %.1f'%(x[1],x[2],k,c.max()/c.sum(),(im[b-7:b+8,a-7:a+8]-m>5*q).sum(),x[5]))
g={r['source_id']:r for r in csv.DictReader(open('raw/gaia_dr3.csv'))}; s=g['711458588099597824']; print('star 2, Gaia: ruwe',s['ruwe'],'pm',s['pmra'],s['pmra_error'],s['pmdec'],s['pmdec_error']); q=[r for r in R if r['gaia']==s['source_id']][0]
print('star 2, ZTF minus Gaia as in the plan (neighbours taken away on both sides): diff',q['diff'],'epm',q['epm'],'n',q['n']); c=next(csv.DictReader(open('raw/second/star2_catwise.csv'))); print('star 2, CatWISE',[1000*float(c[k]) for k in('pmra','sigpmra','pmdec','sigpmdec')])
u={re.search(r'\d{14}',e['url'].split('/')[-1])[0] for e in E}; v={re.search(r'\d{14}',p.split('/')[-1])[0]:p for p in glob.glob('raw/band/*')}; print('band test: exposures already in the first look:',sorted(u&set(v)))
F=[l[:16] for l in open('b1.txt') if 'field 664' in l]; print('band test, field 664: first',F[0],'last before 2019-05-01',[t for t in F if t<'2019-05-01'][-1]); w=[l for l in open('b1.txt') if 'BAND' in l]; print('with band: first',w[0][:16],'last',w[-1][:16])
print('NED at the band (40 arcsec):',[r['prefname'] for r in csv.DictReader(open('raw/list/band_ned.csv'))],'at star 2 (5 arcsec):',[r['prefname'] for r in csv.DictReader(open('raw/list/star2_ned.csv'))])
# the testing agent's stars: ready light curves, yearly medians minus the median of the 29 random stars, each series by itself
def yr(i,only=None):
    X=[x for x in csv.DictReader(open(f'raw/lc/{i}.csv')) if x['catflags']=='0']; d={}
    for x in X: d.setdefault(x['oid'],[]).append((float(x['mjd']),float(x['mag'])))
    d=max(d.values(),key=len); d=np.array(d); y=np.floor((d[:,0]-58200)/365.25); return {int(k):(np.median(d[y==k,1]),1.25*1.4826*np.median(abs(d[y==k,1]-np.median(d[y==k,1])))/np.sqrt((y==k).sum()),int((y==k).sum())) for k in np.unique(y)}
C=[yr(q['i']) for q in P['random'] if q['i']!=7615 and q['r']<18.5]
for i in(1757,1108):
    a=yr(i); z={k:a[k][0]-np.median([c[k][0]-np.median([v[0] for v in c.values()]) for c in C if k in c]) for k in a}; m=np.median(list(z.values())); print('star',i,'longest series, year: change against',len(C),'random stars (error, points)',' '.join('%d: %+.3f (%.3f, %d)'%(k,z[k]-m,a[k][1],a[k][2]) for k in z)); S=np.array([[c[k][0] for k in sorted(c)] for c in C if len(c)==len(a)]); print('   largest minus smallest year: this star %.3f; random stars'%np.ptp(list(z.values())),np.sort(np.ptp(S,axis=1)).round(3))
for i in(1757,1108): r=[r for r in R if r['i']==str(i)][0]; print('star',i,r['ra'][:9],r['dec'][:8],'r',r['r'][:5],'change in the exposures',r['dm'][:7],'score',r['dmscore'][:4],'motion',r['pmra'][:6],r['pmdec'][:6],'Gaia',r['gpmra'],r['gpmdec'])
# how sharp are the points that have no star near them? "sharp" and "chi" from ZTF's own star list, against steady stars of like brightness in the same exposure
print('points: ZTF sharp and chi; steady stars within 0.5 mag in that exposure: middle, and lowest/highest 5% of sharp')
ra=f(R,'ra'); de=f(R,'dec'); mg=f(R,'r')
for x in o[4:14]:
    d=fits.open(E[x[4][0]]['file'])[1].data; s=lambda a,b:int(np.argmin(np.hypot((d['ra']-a)*np.cos(np.radians(b)),d['dec']-b))); j=s(x[1],x[2]); J=[s(a,b) for a,b,m in zip(ra,de,mg) if abs(m-x[3])<.5]; v=d['sharp'][J]
    print('  %.5f %.5f exp %d sharp %.2f chi %.2f flags %d; stars %.2f (%.2f to %.2f), chi %.2f'%(x[1],x[2],x[4][0],d['sharp'][j],d['chi'][j],d['flags'][j],np.median(v),*np.percentile(v,[5,95]),np.median(d['chi'][J])))
for a,b,k in((129.66273,34.66742,3),(129.61837,34.74626,4)):
    h=fits.open(f'raw/pic/{a:.5f}_{b:.5f}_{k}.fits')[0]; p,q=[int(round(float(v))) for v in WCS(h.header).all_world2pix(a,b,0)]; print(a,b,'counts over the sky, 7x7 pixels'); print((h.data[q-3:q+4,p-3:p+4]-np.median(h.data)).round(0).astype(int))
