# b1b_second.py name ra dec [neo] : b1_second.py without the NOIRLab question, which timed out twice; second archives: (Legacy DR10 catalogue was tried, gave a web page), CatWISE2020 (motion), HEASARC Milliquas, NEOWISE single exposures if a 4th word is given; Galactic frame for a given motion is in b2_frame.py
from net import *; import sys
n,r,d=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]); c=lambda t,s:f"CONTAINS(POINT('ICRS',{t}ra,{t}dec),CIRCLE('ICRS',{r},{d},{s/3600}))=1"
def show(k,b): print('--',k,(b or b'NOT CHECKED').decode('utf8','replace')[:1500])
show('CatWISE2020',get('https://irsa.ipac.caltech.edu/TAP/sync',dict(FORMAT='csv',QUERY=f"SELECT source_name,ra,dec,w1mpro,w1sigmpro,w2mpro,w2sigmpro,pmra,sigpmra,pmdec,sigpmdec,meanobsmjd FROM catwise_2020 WHERE "+c('',4)),f'raw/second/{n}_catwise.csv','CatWISE2020 (IRSA)','motion'))
if len(sys.argv)>4: show('NEOWISE',get('https://irsa.ipac.caltech.edu/TAP/sync',dict(FORMAT='csv',QUERY=f"SELECT ra,dec,mjd,w1mpro,w1sigmpro,w2mpro,w2sigmpro,cc_flags,qual_frame,qi_fact,saa_sep FROM neowiser_p1bs_psd WHERE "+c('',3)),f'raw/second/{n}_neo.csv','NEOWISE-R (IRSA)','single exposures',timeout=170))
from astropy.io.votable import parse_single_table; import io
b=get('https://heasarc.gsfc.nasa.gov/xamin/vo/tap/sync',dict(REQUEST='doQuery',LANG='ADQL',QUERY="SELECT name,ra,dec,rmag,redshift,broad_type FROM milliquas WHERE "+c('',5)),f'raw/second/{n}_mq.xml','Milliquas (HEASARC)','quasars')
try: print('-- Milliquas',parse_single_table(io.BytesIO(b)).to_table())
except Exception as e: print('-- Milliquas NOT CHECKED',repr(e)[:80],(b or b'')[:300])
