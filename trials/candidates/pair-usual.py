# how usual: up to 60 eclipsing pairs nearest on the sky, period 2 to 30 days, 15.5 to 17.5 mag, ZTF measured as in the main test.
# CHANGE of plan: Gaia DR3 list (VizieR copy, I/358/veb) instead of DR4, because the Gaia archive refused (503) again and again.
import runpy,pathlib,re,csv,io,numpy as np
D=pathlib.Path(__file__).parent; T_=runpy.run_path(str(D/'pair-trend.py'),run_name='x'); season,mids,line=[T_[k] for k in('season','mids','line')]; N=T_['N']; get,RA,DE,SID=[N[k] for k in('get','RA','DE','SID')]
b=get('https://vizier.idia.ac.za/viz-bin/asu-tsv','veb.tsv',{'-source':'I/358/veb','-c':f'{RA}{DE:+}','-c.rd':'7','-out':'Source,TimeRef,Freq,magModRef,PhaseE1,DurE1,DepthE1,PhaseE2,DurE2,DepthE2,RA_ICRS,DE_ICRS','-out.add':'_r','-sort':'_r','-out.max':'5000','Freq':'0.03333..0.5','magModRef':'15.5..17.5'},timeout=200)
L=[x for x in b.decode().split('\n') if x and x[0]!='#']; h=L[0].split('\t'); R=[dict(zip(h,x.split('\t'))) for x in L[3:]]; print(len(R),'pairs in 7 degrees'); R=[r for r in R if r['Source'].strip()!=SID][:60]; print('furthest',R[-1]['_r'])
out=[]
for r in R:
    a=get('https://irsa.ipac.caltech.edu/cgi-bin/ZTF/nph_light_curves',f"eb/{r['Source'].strip()}.csv",{'POS':f"CIRCLE {r['RA_ICRS'].strip()} {r['DE_ICRS'].strip()} 0.0004",'FORMAT':'CSV','BAD_CATFLAGS_MASK':'32768'},timeout=120)
    if not a: continue
    c={}
    for x in csv.DictReader(io.StringIO(a.decode())):
        if int(x['catflags'])==0 and x['filtercode'] in('zg','zr'): c.setdefault((x['filtercode'],x['oid']),[]).append([float(x[k]) for k in('hjd','mjd','mag')])
    for f in ('zg','zr'):
        k=[v for (g,o),v in c.items() if g==f]
        if not k: continue
        v=np.array(max(k,key=len)); P=1/float(r['Freq']); ph=((v[:,0]-2455197.5-float(r['TimeRef']))/P)%1; o=np.ones(len(v),bool)
        for n in '12':
            try: p,d=float(r['PhaseE'+n]),float(r['DurE'+n]); o&=abs((ph-p+.5)%1-.5)>min(d,.25)/2
            except ValueError: pass
        m=mids(v[o,1],v[o,2]); 
        if len(m)<6 or max(m)-min(m)<6: continue
        s,e=line(m); w=7; out.append((r['Source'].strip(),f,P,float(r['magModRef']),len(m),s*w,e*w,np.ptp(list(m.values()))))
with open(D/'pair-usual.csv','w') as f: w=csv.writer(f); w.writerow('gaia_dr3,colour,period_d,mag,seasons,change_7yr,uncertainty,range_of_seasons'.split(',')); w.writerows([(a,b,round(c,4),round(d,2),e,round(x,4),round(y,4),round(z,4)) for a,b,c,d,e,x,y,z in out])
for f,me in (('zg',.125),('zr',.106)):
    q=[x for x in out if x[1]==f]; c=np.array([x[5] for x in q]); e=np.array([x[6] for x in q]); g=np.array([x[7] for x in q]); print(f,'pairs measured',len(q),'| change in 7 years: middle',np.median(abs(c)).round(4),'above .05:',(abs(c)>.05).sum(),'as much as ours:',(abs(c)>=me).sum(),'| of these above 3 errors',((abs(c)>=me)&(abs(c)>3*e)).sum(),'| range of seasons .1 or more',(g>=.1).sum()); print('  ',[(x[0],round(x[2],2),x[3],round(x[5],3),round(x[6],3),round(x[7],3)) for x in sorted(q,key=lambda x:-abs(x[5]))[:8]])
