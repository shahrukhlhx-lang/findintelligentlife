# i_check.py : Gaia's own hints of a double or stretched image for the clock (ipd columns of DR4 GaiaSource), SDSS shape and spectrum of the three objects, how small a swing ZTF would have seen, and the twins in ZTF alone
import sys,csv,json,pathlib,numpy as np; import gaiabulk as G,pyarrow.parquet as pq; G.URL='https://gaia-dr4.eu-1.cdn77-storage.com/Gaia/gdr4/GaiaSource/'
import e_blocks as B; from fetch import get
H=B.H; f=pq.ParquetFile(B.HB('data/region=613/sector_001/GaiaSource_613_001_001.parquet',262075251)); g=f.metadata.row_group(1); c={g.column(i).path_in_schema:g.column(i).total_compressed_size/1e6 for i in range(g.num_columns)}
W=[x for x in c if x.startswith('ipd_') or x in('phot_variable_flag','in_galaxy_candidates','classprob_dsc_combmod_galaxy','scan_direction_strength_k2')]; print({x:round(c[x],2) for x in W}); W=[x for x in W if c[x]<2.5]
t=f.read_row_group(1,columns=['source_id']+W,use_threads=False); s=t['source_id'].to_numpy(); ids=[int(r['source_id']) for r in csv.DictReader(open(H/'stars.csv'))]; mags={int(r['source_id']):float(r['phot_g_mean_mag'] or 99) for r in csv.DictReader(open(H/'stars.csv'))}
m=np.isin(s,ids); q=t.filter(m).to_pylist(); near=[r for r in q if 19.9<mags[r['source_id']]<20.9]
for i in (3731604991359026304,3731587296093516800,3731598634807025792): print(i,[r for r in q if r['source_id']==i])
for x in W:
    v=np.array([r[x] for r in near if isinstance(r[x],(int,float)) and not isinstance(r[x],bool)],float); a=[r[x] for r in q if r['source_id']==3731604991359026304][0]
    if len(v): print(f'{x}: clock {a}; {len(v)} stars of G 19.9-20.9 have median {np.nanmedian(v):.3g}, share at or above the clock {np.mean(v>=a):.2f}')
for n,ra,de in (('clock',198.58961,8.41421),('twinA',198.77296,8.24479),('twinB',198.69037,8.38024)):
    b=get('https://skyserver.sdss.org/dr18/SkyServerWS/SearchTools/SqlSearch',f'raw/sdss_{n}.json','SDSS DR18',dict(cmd=f"SELECT p.type,p.psfMag_r,p.modelMag_r,p.petroR50_r,p.deVAB_r,p.expAB_r,p.u,p.g,p.r,p.i,p.z,s.class,s.z as redshift,s.zErr,s.zWarning,ph.z as photoz FROM fGetNearbyObjEq({ra},{de},0.05) n JOIN PhotoPrimary p ON p.objID=n.objID LEFT JOIN SpecObj s ON s.bestObjID=p.objID LEFT JOIN Photoz ph ON ph.objID=p.objID",format='json')); print(n,(b or b'NOT CHECKED')[:900])
import io
from astropy.timeseries import LombScargle
r=list(csv.DictReader(open(H/'raw/ztf_clock_r.csv'))); a=lambda k:np.array([float(x[k]) for x in r]); tt,mg,er=a('hjd'),a('mag'),a('magerr'); fl=10**(-.4*(mg-np.median(mg))); k=abs(fl-1)<.8; tt,fl,er=tt[k],fl[k],er[k]*.921*fl[k]; rng=np.random.default_rng(22)
best=lambda y:max(np.hypot(*LombScargle(tt,y,er).model_parameters(1/P)[1:]) for P in np.linspace(53.5,54.2,8)); A=[best(fl[rng.permutation(len(fl))]) for _ in range(300)]; hit=[best(1+(fl[rng.permutation(len(fl))]-1)+.154*np.sin(2*np.pi*tt/53.86+rng.uniform(0,6.28))) for _ in range(300)]; print(f'ZTF r, {len(fl)} points: swing found near 53.86 d {100*best(fl):.1f}%; shuffled data give up to {100*np.percentile(A,99):.1f}% (99 of 100); a real 15.4% swing would be measured as {100*np.percentile(hit,1):.1f}% or more (99 of 100)')
u=[np.loadtxt(H/f'ztf90_{z}_r.txt') for z in ('twinA','twinB')]; y=np.interp(u[0][:,0],u[1][:,0],u[1][:,1]); print('twins in ZTF r, 90-day medians: correlation all years',round(np.corrcoef(u[0][:,1],y)[0,1],2),'; Gaia years only (first 1500 days after 2016.0)',round(np.corrcoef(u[0][u[0][:,0]<2457388.5+1500,1],y[u[0][:,0]<2457388.5+1500])[0,1],2),len(y))
