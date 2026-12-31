import sys; sys.path.insert(0,'./data/random')
from c import *; import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
d=load('random/s1/g.csv'); g=d['phot_g_mean_mag']; pm=np.hypot(d['pmra'],d['pmdec']); vt=4.74*pm/d['parallax']; pmsig=np.hypot(d['pmra']/d['pmra_error'],d['pmdec']/d['pmdec_error'])
x=(d['ra']-183.9667)*np.cos(np.radians(40.4095))*60; y=(d['dec']-40.4095)*60
f,a=plt.subplots(2,2,figsize=(15,14)); a=a.ravel()
m=pmsig>5
a[0].quiver(x[m],y[m],d['pmra'][m],d['pmdec'][m],scale=900,width=.0015); a[0].invert_xaxis(); a[0].set_title('sky, arcmin, motion')
a[1].scatter(d['pmra'],d['pmdec'],s=4,c=np.clip(g,10,21)); a[1].set_xlim(-120,120);a[1].set_ylim(-120,120); a[1].set_title('proper motion')
M=g+5*np.log10(pm/1000)+5
a[2].scatter(d['bp_rp'][m],M[m],s=5); a[2].invert_yaxis(); a[2].set_title('reduced PM')
q=m&(d['parallax']/d['parallax_error']>5)
a[3].scatter(d['bp_rp'][q],g[q]+5*np.log10(d['parallax'][q]/100),s=6,c=np.clip(vt[q],0,400)); a[3].invert_yaxis(); a[3].set_title('HR, colour=tang. velocity')
plt.tight_layout(); plt.savefig('random/s1/pm.png',dpi=65)
def show(o,n=14):
    for i in o[:n]: print(d['source_id'][i],f"{d['ra'][i]:.5f} {d['dec'][i]:+.5f} G{g[i]:.2f} c{d['bp_rp'][i]:.2f} plx{d['parallax'][i]:.2f}+-{d['parallax_error'][i]:.2f} pm({d['pmra'][i]:.1f},{d['pmdec'][i]:.1f}) vt{vt[i]:.0f} ruwe{d['ruwe'][i]:.2f} mp{d['ipd_frac_multi_peak'][i]:.0f} rv{d['radial_velocity'][i]:.0f} n{d['num_selected_g_fov'][i]:.0f} sd{d['std_dev_mag_g_fov'][i]:.3f} {d['phot_variable_flag'][i]} {d['phot_variable_best_class'][i]}")
print('PM top');show(np.argsort(-np.nan_to_num(pm*(pmsig>5))))
print('vt top');show(np.argsort(-np.nan_to_num(vt*q)))
print('rv');show(np.argsort(-np.abs(np.nan_to_num(d['radial_velocity']))),6)
print('ruwe');show(np.argsort(-np.nan_to_num(d['ruwe'])),8)
s=d['std_dev_over_rms_err_mag_g_fov'];print('var');show(np.argsort(-np.nan_to_num(s)),14)
print('var & moving');show(np.argsort(-np.nan_to_num(d['std_dev_mag_g_fov']*(pmsig>6))),12)
