# b1_check.py : RACS component lists and a wider circle (0.22 deg) around the odd things; spectral slopes; limits
from net import *; import csv,io,numpy as np
U='https://casda.csiro.au/casda_vo_tools/tap/sync'
def ask(t,r,d,s,n,cols='*'):
    b=get(U,dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',QUERY=f"SELECT {cols} FROM {t} WHERE 1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',{r},{d},{s/3600}))"),f'raw/check/{n}.csv',t,'check',timeout=100); return list(csv.DictReader(io.StringIO((b or b'').decode())))
T=dict(low1='AS110.racs_dr1_sources_galacticcut_v2021_08_v02',low1g='AS110.racs_dr1_gaussians_galacticcut_v2021_08_v02',low2='AS110.racs_low2_v02',mid='AS110.racs_mid_sources_v01',midc='AS110.racs_mid_components_v01',mid25='AS110.racs_mid_25arcsec_sources_v01',high='AS110.racs_high_sources_v01',highc='AS110.racs_high_components_v01')
for n,r,d,s in (('bright',253.55531,-31.78034,20),('odd2',253.18726,-31.67684,40),('odd1',253.20442,-31.66705,25)):
    print('==',n)
    for k,t in T.items():
        q=ask(t,r,d,s,f'{n}_{k}'); print('  ',k,len(q),[(round(float(x['ra']),5),round(float(x['dec']),5),x['peak_flux'][:6],'noise '+x['noise'][:5],x.get('scan_start_mjd') or x.get('obs_start_time') or x.get('field_id')) for x in q])
f=np.array([.89,.94,1.66]); p=np.array([2.29,2.50,1.18]); a=np.polyfit(np.log(f),np.log(p),1); print('odd2 slope of peaks low1, low2, high: %.2f, expected at 1.37 GHz %.2f mJy'%(a[0],np.exp(np.polyval(a,np.log(1.37)))), ', expected at 3 GHz %.2f'%np.exp(np.polyval(a,np.log(3))))
v=np.average([1.05,1.20,1.20,1.39],weights=[1/.12**2,1/.15**2,1/.13**2,1/.14**2]); ch=sum(((x-v)/np.hypot(e,.1*x))**2 for x,e in((1.05,.12),(1.20,.15),(1.20,.13),(1.39,.14))); print('odd1 mean at 3 GHz %.2f mJy, chi2 for constant (noise + 10%%) %.1f for 3'%(v,ch))
for l,g,n in(('low1',.89,.27),('low2',.94,.177),('mid',1.37,.172),('high',1.66,.195)): print('odd1 5-noise limit',l,'%.2f mJy, slope above %+.2f'%(5*n,np.log(v/(5*n))/np.log(3/g)))
