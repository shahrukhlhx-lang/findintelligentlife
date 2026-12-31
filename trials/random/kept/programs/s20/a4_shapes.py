# a4_shapes.py : every RACS source in the circle from four lists, joined into places (12 arcsec); width (total/peak), length ratio, lines; map
import csv,numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
RA,DE=133.2220,-55.1530; cd=np.cos(np.radians(DE)); G=[]; F={}
for lab,f in(('low1 0.89','racs_dr1_sources_galacticcut_v2021_08_v02'),('low2 0.94','racs_low2_v02'),('mid 1.37','racs_mid_sources_v01'),('mid25 1.37','racs_mid_25arcsec_sources_v01'),('high 1.66','racs_high_sources_v01')):
    for q in csv.DictReader(open(f'raw/{f}.csv')):
        n=float(q['noise']); pk=float(q['peak_flux']); tt=float(q.get('total_flux') or q.get('total_flux_source')); et=float(q.get('e_total_flux') or q.get('e_total_flux_source')); dm=float(q.get('dc_maj_axis') or q.get('dc_maj')); dn=float(q.get('dc_min_axis') or q.get('dc_min')); s=dict(lab=lab,ra=float(q['ra']),dec=float(q['dec']),peak=pk,tot=tt,et=et,noise=n,maj=float(q['maj_axis']),min=float(q['min_axis']),dm=dm,dn=dn,pa=float(q['pa']),code=q['s_code']); F.setdefault(lab,[]).append(s)
        for g in G:
            if np.hypot((s['ra']-g[0]['ra'])*cd,s['dec']-g[0]['dec'])*3600<12: g.append(s); break
        else: G.append([s])
print({k:len(v) for k,v in F.items()},'places',len(G)); G.sort(key=lambda g:-max(s['peak'] for s in g))
for i,g in enumerate(G):
    print('PLACE %d %.5f %.5f'%(i,g[0]['ra'],g[0]['dec']),'from centre %.0f arcsec'%(np.hypot((g[0]['ra']-RA)*cd,g[0]['dec']-DE)*3600))
    for s in g:
        r=s['tot']/s['peak']; er=r*np.hypot(s['et']/s['tot'],s['noise']/s['peak']); print('   %-10s peak %.2f total %.2f +- %.2f noise %.2f, total/peak %.2f +- %.2f%s, size %.0f x %.0f, without beam %.0f x %.0f, angle %.0f, %s%s'%(s['lab'],s['peak'],s['tot'],s['et'],s['noise'],r,er,' WIDE' if r>1.5 and (r-1)/er>3 else '',s['maj'],s['min'],s['dm'],s['dn'],s['pa'],s['code'],' LONG' if s['dm']>1.6*max(s['dn'],1) and s['dm']>10 else ''))
print('places with others within 2 arcmin:'); 
for i,g in enumerate(G):
    k=[j for j,h in enumerate(G) if j!=i and np.hypot((h[0]['ra']-g[0]['ra'])*cd,h[0]['dec']-g[0]['dec'])*3600<120]; 
    if k: print('  ',i,'near',k)
f,a=plt.subplots(figsize=(10,10)); t=np.linspace(0,6.3,200); a.plot(720*np.cos(t),720*np.sin(t),'k-',lw=.5)
for i,g in enumerate(G):
    x,y=(g[0]['ra']-RA)*cd*3600,(g[0]['dec']-DE)*3600; a.scatter([x],[y],s=30+20*g[0]['tot'],facecolors='none',edgecolors='r'); a.text(x,y,f' {i}')
a.set_xlim(760,-760); a.set_ylim(-760,760); a.set_xlabel('arcsec (east left)'); a.set_ylabel('arcsec'); a.set_title('RACS sources in the circle; size of ring = brightness; number = place'); plt.savefig('a4_map.png',dpi=55)
