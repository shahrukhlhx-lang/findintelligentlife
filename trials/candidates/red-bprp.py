# (b) Gaia DR4 BP-RP against i-z of DR10 for the red dwarfs of the field; R3 and R4. And one-star kinds are looked at with these colours.
import runpy,pathlib,csv,io,contextlib,numpy as np; D=pathlib.Path(__file__).resolve().parent; X=runpy.run_path(str(D/'red-net.py'))
with contextlib.redirect_stdout(io.StringIO()): Q=runpy.run_path(str(D/'red-real.py'),run_name='x')
g,r,i,z,q,psf,cg,ra,de=[Q[k] for k in('g','r','i','z','q','psf','cg','ra','de')]
G=X['tap'](X['ESA'],'gaia4_field.csv',"SELECT source_id,ra,dec,parallax,parallax_error,pmra,pmdec,phot_g_mean_mag,bp_rp,phot_bp_mean_flux_over_error,phot_rp_mean_flux_over_error FROM gaiadr4.gaia_source WHERE 1=CONTAINS(POINT(ra,dec),CIRCLE(296.9342,-56.3008,0.26)) AND phot_g_mean_mag>16 AND bp_rp>1.2",timeout=110)
f=lambda k:np.array([float(m[k] or 'nan') for m in G]); a,d=f('ra'),f('dec'); rows=[]
for k in range(len(G)):
    h=np.hypot((ra-a[k])*.555,de-d[k])*3600; j=h.argmin()
    if h[j]<.6 and psf[j] and .25<q[j]<1 and r[j]-z[j]>1: rows.append((j,k))
J=np.array([x[0] for x in rows]); K=np.array([x[1] for x in rows]); c=f('bp_rp')[K]; e=1.086*np.hypot(1/f('phot_bp_mean_flux_over_error')[K],1/f('phot_rp_mean_flux_over_error')[K]); M=f('phot_g_mean_mag')[K]; own=np.array([min(np.hypot((ra[j]-x)*.555,de[j]-y) for x,y in((296.84994,-56.43883),(296.63567,-56.41587)))<3e-4 for j in J]); w=~own&(M<18.5)&np.isfinite(c)
for _ in range(4): p=np.polyfit(q[J][w],c[w],2); o=c-np.polyval(p,q[J]); s=1.4826*np.median(abs(o[w])); w=w&(abs(o)<4*s)
print('red dwarfs with G below 18.5:',w.sum(),'scatter %.3f'%s); n=~own&(M>18.9)&(M<20.3)&np.isfinite(o); u=o/np.hypot(s,e); print('as faint as R3, R4:',n.sum(),'offset middle %.2f, scatter %.2f mag; in errors scatter %.2f; bluest'%(np.median(o[n]),1.4826*np.median(abs(o[n]-np.median(o[n]))),1.4826*np.median(abs(u[n]-np.median(u[n])))),np.sort(u[n])[:5].round(1))
for v in np.flatnonzero(own): print('%.4f %.4f'%(ra[J[v]],de[J[v]]),'G %.2f BP-RP %.2f normal %.2f: %.2f mag = %.1f errors'%(M[v],c[v],np.polyval(p,q[J[v]]),o[v],u[v]))
import pickle; pickle.dump([(int(G[k]['source_id']),float(q[j]),float(o_),float(m)) for j,k,o_,m in zip(J,K,o,M)],open(X['H']/'field_dwarfs.pkl','wb'))
