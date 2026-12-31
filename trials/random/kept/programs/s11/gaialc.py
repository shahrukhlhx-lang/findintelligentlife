# gaialc.py <shot> <picked.csv> : Gaia DR4 light curves of the picked sources (ESA data server, 25 per question, untouched answers lc_NN.bin); curves() reads them
import sys,csv,io,zipfile; from lib import *; import numpy as np
def fetch(n,ids,tag='lc'):
    ids=sorted(set(ids))
    for k in range(0,len(ids),25):
        f=get(n,'https://gea.esac.esa.int/data-server/data',f'{tag}_{k//25:02d}.bin',dict(RETRIEVAL_TYPE='EPOCH_PHOTOMETRY',FORMAT='csv',ID=','.join('Gaia DR4 '+i for i in ids[k:k+25])),release='Gaia DR4 epoch photometry',timeout=400); print(tag,k,f and f.stat().st_size,flush=True)
def curves(n,tag='lc'):
    L={}
    for f in sorted((W/f's{n}').glob(f'{tag}_*.bin')):
        b=f.read_bytes(); T=[b.decode()]
        if b[:2]==b'PK': z=zipfile.ZipFile(io.BytesIO(b)); T=[z.read(x).decode() for x in z.namelist() if x.endswith('.csv')]
        for t in T:
            for r in csv.DictReader(io.StringIO(t)): L.setdefault(r['source_id'],[]).append([float(r[c]) if r[c] not in('','null','NaN') else np.nan for c in('g_obs_time','g_flux','g_flux_error','g_mag','bp_mag','rp_mag','bp_flux_over_error','rp_flux_over_error')])
    return {k:np.array(sorted(v)) for k,v in L.items()}
if __name__=='__main__':
    fetch(sys.argv[1],[r['source_id'] for r in csv.DictReader(open(sys.argv[2]))]); c=curves(sys.argv[1]); print(len(c),'curves; measurements',sorted(len(v) for v in c.values()))
