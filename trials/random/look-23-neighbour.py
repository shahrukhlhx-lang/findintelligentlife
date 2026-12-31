"""Look 23, 31 December 2026: does the faint reading lie where Gaia lists the neighbour? The transit number holds the moment of detection in steps of 204.8 microseconds (bits above 17). Gaia turns 60 arcsec a second. Expected before the calculation: gap in time x 60 = distance of the neighbour along the direction of the pass."""
import csv,numpy as np
D=list(csv.DictReader(open('data/next-21-25/ev/dr4_field23.csv'))); me=[r for r in D if r['source_id']=='4198645099569044096'][0]; ra,de=float(me['ra']),float(me['dec'])
nb=[]
for r in D:
    x=(float(r['ra'])-ra)*np.cos(np.radians(de))*3600; y=(float(r['dec'])-de)*3600
    if 0<np.hypot(x,y)<1: nb.append((x,y)); print('neighbour',r['source_id'],'east %.3f north %.3f distance %.3f'%(x,y,np.hypot(x,y)),'G',r['phot_g_mean_mag'],'star G',me['phot_g_mean_mag'])
S=list(csv.DictReader(open('data/next-21-25/ev/scan23.csv'))); E=list(csv.DictReader(open('trials/random/holl/4198645099569044096-epoch-photometry.csv')))
for day in('1753.85','2129.398'):
    p=sorted([r for r in E if r['g_obs_time'].startswith(day)],key=lambda r:-int(r['g_n_obs']))[:2]; n,f=p; dt=((int(f['transit_id'])>>17)-(int(n['transit_id'])>>17))*204.8e-6; row=[int(x['transit_id'])&0x1ffff for x in p]
    t=float(n['g_obs_time']); c=[(np.hypot((float(s['ra'+k])-ra)*np.cos(np.radians(de)),float(s['dec'+k])-de),float(s['scan_angle'+k])) for s in S for k in('_fov1','_fov2') if abs(float(s['bjd'+k])-t)<.03]; a=min(c)[1]
    for x,y in nb: print(day,'gap %.4f s = %.3f arcsec along the pass, pass angle %.1f, neighbour along it %.3f, across %.3f'%(dt,60*dt,a,x*np.sin(np.radians(a))+y*np.cos(np.radians(a)),x*np.cos(np.radians(a))-y*np.sin(np.radians(a))),'across-pass cell numbers normal, faint',row,'light left %.3f'%(float(f['g_flux'])/float(n['g_flux'])))
# all double detections of this star (asked after a check by another agent, 31 December 2026)
q=sorted(E,key=lambda r:int(r['transit_id'])); x,y=nb[0]
for a_,b_ in zip(q,q[1:]):
    dt=((int(b_['transit_id'])>>17)-(int(a_['transit_id'])>>17))*204.8e-6
    if dt<1:
        n,f=sorted((a_,b_),key=lambda r:-int(r['g_n_obs'] or 0)); d=((int(f['transit_id'])>>17)-(int(n['transit_id'])>>17))*204.8e-6; t=float(n['g_obs_time']); a=min((np.hypot((float(s['ra'+k])-ra)*np.cos(np.radians(de)),float(s['dec'+k])-de),float(s['scan_angle'+k])) for s in S for k in('_fov1','_fov2') if abs(float(s['bjd'+k])-t)<.03)[1]
        print('double %.2f chips %s and %s, gap %+.3f arcsec, neighbour expected %+.3f, pass angle %.1f, faint light %s'%(t,n['g_n_obs'],f['g_n_obs'] or 0,60*d,x*np.sin(np.radians(a))+y*np.cos(np.radians(a)),a,f['g_flux'] or 'none'))
