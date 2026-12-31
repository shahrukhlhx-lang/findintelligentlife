# b_probe.py : how is a cut-out built? one tiny cut-out (0.01 deg), sizes of its parts
import csv,io; from part import *; from astropy.io import fits
r=[x for x in csv.DictReader(open(H/'raw/obs.csv')) if x['obs_collection']=='spherex_dr1' and x['energy_bandpassname'][-2:]=='D3'][0]; u=link(r); print(u)
b=part(u+'?center=141.9927,-28.0370&size=0.01','raw/probe_D3.fits',0); print(len(b)); h=fits.open(io.BytesIO(b)); h.info(); print([(x.name,x._data_offset if hasattr(x,'_data_offset') else x.fileinfo()['datLoc'],x.size) for x in h])
