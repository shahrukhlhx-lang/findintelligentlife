# repeat-28-numbers.py : the testing agent's own numbers for look 28. Runs in the work folder s28 (raw answers of the look). Offline.
import csv,numpy as np
R=list(csv.DictReader(open('raw/decaps_box.csv'))); f=lambda k:np.array([float(r[k] or 'nan') for r in R]); c=np.cos(np.radians(48.1063)); ra,de=f('ra'),f('dec')
z=np.load('rated.npz'); idx=z['idx']; gi=f('mean_mag_g')-f('mean_mag_i'); S=z['S']; print('rated',len(idx),'pass the limit',int((S>0).sum()))
print('-- the stars with g-i below -0.1 whose brightness is the same in every single measurement (scatter below 0.1 mag in g, r, i)')
sc={b:1.0857*f('stdev_'+b)/f('mean_'+b) for b in'grizy'}
for i in sorted(idx,key=lambda i:gi[i]):
    if gi[i]<-.1 and max(sc[b][i] for b in'gri')<.1: print('  %.5f %.5f r %.2f g-i %.2f own light in r %.2f'%(ra[i],de[i],f('mean_mag_r')[i],gi[i],f('fracflux_avg_r')[i]))
print('-- neighbours behind the own measurement (plan: at least 10; the head line of own.csv has four names too many, so read by position)'); O=list(csv.reader(open('own.csv')))[1:]; n=[int(o[8]) for o in O]; print('  extremes: least %d, most %d; all 60: least %d, most %d; with 10 or more: %d'%(min(n[:30]),max(n[:30]),min(n),max(n),sum(q>=10 for q in n)))
for o in O[22:25]: print('  No.',o[0],'neighbours',o[8],'own minus catalogue g r i z Y',o[7])
print('-- single measurements that disagree by more than 0.5 mag'); P=S>0
for b in'grizy': print('  ',b,'among all rated',int((sc[b][idx]>.5).sum()),'among the 875',int(((sc[b]>.5)&P).sum()))
only=[i for i in idx if sc['y'][i]>.5 and max(sc[b][i] for b in'griz')<.1 and P[i]]; print('   only Y off, passing the limit:',len(only))
print('-- the star 265.27901 -48.19694'); i=np.argmin(np.hypot((ra-265.27901)*c,de+48.19694)); print('  sum of distances %.1f, limit passed %s, rank among passed %s'%(S[i],S[i]>0,int((S>S[i]).sum())+1),'scatter',[round(sc[b][i],3) for b in'grizy'])
print('-- SIMBAD answer kept by the look, within 6 arcsec')
for n,A,D in(('23',265.12949,-48.05766),('24',265.22359,-48.1901),('25',265.41683,-48.04885),('4th blue',265.13046,-48.29121),('5th blue',265.03441,-48.22774),('variable',265.27901,-48.19694)):
    print('  ',n,[(r['main_id'],r['otype'],r['nbref']) for r in csv.DictReader(open('raw/simbad.csv')) if r['ra'] and np.hypot((float(r['ra'])-A)*c,float(r['dec'])-D)*3600<6])
print('-- distance and true brightness, with dust. Gaia DR3 (copy at IRSA; 4th and 5th fetched by the testing agent); dust E(B-V) 0.186 (IRSA dust service, whole line of sight, so a most), taken as 0.55 mag in G')
AG=.55
for n,p,e,pm,G in(('23',.3875,.0765,np.hypot(3.069,.553),17.061),('24',.3887,.2486,np.hypot(3.313,3.804),18.852),('25',-.0958,.3660,np.hypot(6.937,11.146),19.698),('4th',2.3394,.5022,np.hypot(1.694,12.254),19.885),('5th',2.8541,.5674,np.hypot(2.518,18.622),19.895)):
    M=lambda q,a:G-a+5*np.log10(q/100); print('  ',n,'%.1f sigma, motion %.1f mas/yr;'%(p/e,pm),'M_G without dust %.1f, with %.1f'%(M(p,0),M(p,AG)) if p>0 else 'no distance',' | '.join('if M_G %s: parallax %.2f (%.1f sigma off), %.0f km/s'%(m,q,(q-p)/e,4.74*pm/q) for m in(1,4.5,8,9,10) for q in[100*10**((m-G+AG)/5)]))
q=100*10**((10-19.698)/5); print('   No. 25 as in shot 28 (M_G 10, no dust): parallax would be %.2f, measured -0.10 +- 0.37: %.1f sigma off'%(q,(q+.0958)/.366))
D=z['D']; ff=np.nanmin(np.array([f('fracflux_avg_'+b) for b in'griz']),0); bad=np.any(np.array([sc[b]>.5 for b in'grizy']),0)
print('-- rated in all 4 colour differences',int(np.isfinite(D[:,idx]).all(0).sum()),'in fewer',int((~np.isfinite(D[:,idx]).all(0)).sum()))
print('-- of the 875: a wild single measurement',int((P&bad).sum()),'| own light below 0.9 in g, r, i or z',int((P&(ff<.9)).sum()),'| neither',int((P&~bad&(ff>=.9)).sum()))
