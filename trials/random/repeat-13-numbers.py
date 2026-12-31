# repeat-13-numbers.py : repeat test of look 13. Numbers that stand in shot-13.md but that no kept program prints. Run in the folder with the recalculated s13 files.
import csv,io,numpy as np
P=list(csv.DictReader(open('picked.csv'))); f=float; h=np.hypot
M=[r for r in P if r['why']=='motion']; S={r['source_id'] for r in P if r['why']=='speed'}
print('in motion and speed',sum(r['source_id'] in S for r in M),'different stars',len({r['source_id'] for r in P}))
for k,r in enumerate(M,1): print('motion',k,r['source_id'][-7:],'G',r['G'],'colour',r['bp_rp'],'z',r['z'],'parallax %.3f+-%.3f'%(f(r['plx']),f(r['eplx'])),'parsec %.0f'%(1000/f(r['plx'])),'km/s',r['speed_kms'])
q=[r for r in P if r['why']=='pair']; c=np.cos(np.radians(f(q[0]['dec'])))
print('pair arcsec %.2f'%h((f(q[0]['ra'])-f(q[1]['ra']))*c*3600,(f(q[0]['dec'])-f(q[1]['dec']))*3600),'parallax',[(r['plx'],r['eplx']) for r in q],'motion',[(r['pmra'],r['pmdec']) for r in q])
O={1:(271.281939,-7.990088,-3.059,-13.290),2:(271.249451,-7.685530,-3.973,-10.645),3:(271.145349,-7.914985,7.715,-60.924)}
for k,(r,d,a,b) in O.items():
    x=next(csv.DictReader(open(f'2mass_{k}.csv'))); y=(f(x['jdate'])-2451545)/365.25+2000-2017.5
    print(k,'2MASS away %.3f expected %.3f'%(h((f(x['ra'])-r)*np.cos(np.radians(d)),f(x['dec'])-d)*3600,h(a,b)*abs(y)/1000))
for x in csv.DictReader(open('dr3_1.csv')):
    if x['source_id']=='4170921390587193984': print('DR3 star 1 km/s %.0f'%(4.74*h(f(x['pmra']),f(x['pmdec']))/f(x['parallax'])))
r,d=O[3][:2]
for x in csv.DictReader(open('dr3_3.csv')): print('DR3 near star 3: G %.2f, %.2f arcsec, ruwe %s'%(f(x['phot_g_mean_mag']),h((f(x['ra'])-r)*np.cos(np.radians(d)),f(x['dec'])-d)*3600,x['ruwe']))
z=np.load('lc.npz')
for r in P:
    w=(z['sid']==int(r['source_id']))&(z['f']>0)&(z['e']<.02*z['f']); t=z['t'][w]; m=25.6874-2.5*np.log10(z['f'][w]); u=np.median
    if len(m)>9: print(r['why'],r['source_id'][-7:],'n',len(m),'last year minus first year %+.4f'%(u(m[t>t.max()-400])-u(m[t<t.min()+400])),'5-95%% %.3f'%np.ptp(np.percentile(m,[5,95])),'typical error %.4f'%u(1.0857*z['e'][w]/z['f'][w]))
