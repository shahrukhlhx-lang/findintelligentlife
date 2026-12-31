"""Regenerate all catalogues with python3 census.py."""
from profiles import *
# Output key: maps 1-4 chronological, map 5 arithmetic mean. Pixels are zero-based.
# J2000 directions use the stack centroid on the last WCS or the single-pass fit.
# pYY and eYY are peak and 1-sigma error in mJy/beam. If no 5-sigma peak matches,
# retain the signed measurement at the discovery pixel. Forced uses that pixel
# even in matched passes. Fit columns are diagnostic, not the photometry used.
# Registration slopes in arcsec/year are relative to other bright isolated peaks.
# The reference scatter and a 0.10 arcsec minimum represent uncertain systematics.
# Chi-square probabilities are nominal, uncorrected for selection. The variability
# flag applies a 0.0027/catalog_size cut and cannot establish single-epoch reality.

def table(name,cols,rows):
    with open(name+'.csv','w',newline='') as f:
        w=csv.writer(f)
        w.writerow(cols.split())
        for row in rows: w.writerow([round(t,7) if isinstance(t,float) else t for t in row])
def consttest(p,e):
    assert len(p)==len(e)==4
    w=[1/t**2 for t in e]
    m=sum(x*y for x,y in zip(w,p))/sum(w)
    chi=sum(((v-m)/s)**2 for v,s in zip(p,e))
    u=sqrt(chi/2)
    return m,chi,erfc(u)+2*u*exp(-u*u)/sqrt(pi)
def slope(t,v,e):
    w=[1/z**2 for z in e]
    tm=sum(x*y for x,y in zip(t,w))/sum(w)
    d=sum((x-tm)**2*y for x,y in zip(t,w))
    return sum((x-tm)*y*z for x,y,z in zip(t,w,v))/d,1/sqrt(d)
def peaks_list():
    p=sorted((t for k in range(5) for t in detect(k)),reverse=True)
    sel=[t for t in p if t[0]>5]
    other=[]
    for q,k,x,y,z,b,n in p:
        if abs(q)<4.35:continue
        alt=[]
        for r in (35,70,100):
            bg,s=ann(A[k],x,y,r)
            alt.append((z-bg)/s)
        if max(map(abs,[q,*alt]))>5:
            other.append([k+1,x,y,*sky(x,y),z,b,n,q,*alt])
    table('thresholds','map x y ra dec pixel bg sigma sn50 sn35 sn70 sn100',other)
    groups=[]
    for t in sorted(sel,key=lambda t:(t[1]!=4,-t[0])):
        q,k,x,y,*_=t
        for g in groups:
            if hypot(g[0][2]-x,g[0][3]-y)<=2 and not any(u[1]==k for u in g):
                g.append(t)
                break
        else: groups.append([t])
    assert sum(map(len,groups))==len(sel)
    return groups
def run():
    gs=peaks_list()
    times=[datetime.datetime.fromisoformat(h['DATE-OBS']) for h in H]
    t=[(x-times[0]).total_seconds()/31557600 for x in times]
    rec={}
    for idx,g in enumerate(gs,1):
        q,k,x,y,*_=g[0]
        nearest=min((u[0][2:4] for u in gs if u!=g),key=lambda v:dist(v,(x,y)))
        partner=nearest if dist(nearest,(x,y))<5 else None
        rep=len(g)==5
        prof=[]
        for j,a in enumerate(A):
            b,n=ann(a,x,y)
            m=next((u for u in g if u[1]==j),None)
            px,py=m[2:4] if m else (x,y)
            bg,sig=m[5:7] if m else (b,n)
            peak=a[py*W+px]-bg
            forced=a[y*W+x]-b
            psf=beam(H[j]) if j<4 else (2.7,1.85,25)
            shape=fit(a,x,y,b,psf,rep and not partner,partner) if rep or j==k else ()
            prof.append([px,py,peak,hypot(sig,.15*peak),forced,hypot(n,.15*forced),bg,sig,peak/sig,bool(m),*shape])
        rec[idx]=(g,prof,partner)
    cat=[]; details=[]; motions=[]
    for idx,(g,f,partner) in rec.items():
        q,k,x,y,*_=g[0]
        rep=len(g)==5
        ra,dec=sky(*f[k][10:12],H[min(k,3)])
        p=[u[2] for u in f[:4]]
        e=[u[3] for u in f[:4]]
        m,chi,prob=consttest(p,e)
        motion='unconstrained'
        if rep:
            ref=[u for i,(a,u,v) in rec.items() if i!=idx and len(a)==5 and not v and a[0][0]>20]
            results=[]
            for axis in [10,11]:
                # Common pixel grid, relative offsets absorb small WCS differences.
                delta=[[r[j][axis]-mean(s[axis] for s in r[:4]) for r in ref] for j in range(4)]
                offset=[median(v) for v in delta]
                err=[hypot(max(.10,stdev(v)),beam(H[j])[axis==10]/(2*f[j][8])) for j,v in enumerate(delta)]
                vals=[u[axis]-z for u,z in zip(f[:4],offset)]
                s,se=slope(t,vals,err)
                if axis==10:s=-s
                results.extend([s,se])
                for j,u in enumerate(f[:4]):
                    motions.append([idx,j+1,'west' if axis==10 else 'north',t[j],u[axis],offset[j],vals[j],err[j],len(ref)])
            stat=hypot(results[0]/results[1],results[2]/results[3])
            motion='no evidence' if stat<3.44 else 'candidate'
        else: results=['']*4
        change=('no evidence' if rep else 'inconclusive') if prob>.0027/len(gs) else 'candidate if real'
        cat.append([idx,ra,dec,x,y,'+'.join(str(u[1]+1) for u in sorted(g,key=lambda t:t[1])),max(row[0] for row in g),
                    *[v for u in f[:4] for v in u[2:4]],f[4][2],f[4][8],chi,prob,change,*results,motion,
                    'close pair' if partner else 'repeat' if rep else 'mean only' if k==4 else 'single pass'])
        for j,u in enumerate(f):
            details.append([idx,j+1,*u,*(['']*(16-len(u)))])
    table('catalog','id RA_deg Dec_deg x0 y0 detections best_map_SN p18 e18 p20 e20 p23 e23 p26 e26 mean_pixel mean_SN chi2_3df p_constant variability muEast errEast muNorth errNorth motion type',cat)
    table('measurements','id map x y peak error forced forced_error background sigma SN detected fit_x fit_y fit_peak major minor PA',details)
    table('registration','id pass axis years pixel reference_offset corrected_pixel assumed_error references',motions)
if __name__=='__main__': run()
