"""Certify the global prefilter with exact annular counts at EVERY pixel.
Also check that the four maps and their stack reconcile to the output tables.
Run after census.py. Uses Python integers as packed vectors of uint16 counts.
"""
from survey import *
from itertools import accumulate
def counts(bits):
    # Sum horizontal intervals by subtracting shifted inclusive prefix sums.
    # Counts are at most 7652 so no carry/borrow across columns.
    one=((1<<(16*W))-1)//65535
    mask=one*65535
    pref=[]
    for y in range(L):
        row=array.array('H',accumulate(bits[y*W:(y+1)*W]+bytearray(50)))
        pref.append(int.from_bytes(row.tobytes(),'little'))
    ranges=[(dy,isqrt(2500-dy*dy),isqrt(63-dy*dy) if abs(dy)<8 else -1) for dy in range(-50,51)]
    res=array.array('H')
    for y in range(L):
        total=0
        for dy,dx,inner in ranges:
            if not 0<=y+dy<L: continue
            row=pref[y+dy]
            total+=(row>>(16*dx))-(row<<(16*(dx+1)))
            if inner>=0: total-=(row>>(16*inner))-(row<<(16*(inner+1)))
        res.frombytes((total&mask).to_bytes(W*2,'little'))
    return res
assert sys.byteorder=='little'
size=counts(bytearray([1])*(W*L))
assert size[W*550+550]==7652
with open('measurements.csv') as f:rows=list(csv.DictReader(f))
with open('thresholds.csv') as f:th=list(csv.DictReader(f))
for k,a in enumerate(A,1):
    assert all(map(isfinite,a))
    s=noise(list(a[::13]))[1]
    # Bound median within +/-0.18s. Cover possible medians by three bins
    # of half-width 0.06s. If < half of pixels lie within 0.59s of each
    # bin center, then raw MAD > 0.53s. Exceptions are checked directly.
    assert 5*1.4826022185*.53-.18 > 3.7
    bad=set()
    for lo,hi in [(-inf,-.18),(.18,inf),(-.71,.47),(-.59,.59),(-.47,.71)]:
        lower,upper=s*lo,s*hi
        ns=counts(bytearray(lower<=z<=upper for z in a))
        bad.update(i for i,(m,n) in enumerate(zip(ns,size)) if 2*m>=n)
    print(k,'direct checks',len(bad),flush=True)
    for i in bad:
        bg,sig=ann(a,i%W,i//W)
        assert (5*sig-abs(bg))>3.7*s
    pos={(r['x'],r['y']) for r in th if int(r['map'])==k and float(r['sn50'])>5}
    assert pos=={(r['x'],r['y']) for r in rows if int(r['map'])==k and r['detected']=='True'}
    print(k,'verified',len(pos),flush=True)
