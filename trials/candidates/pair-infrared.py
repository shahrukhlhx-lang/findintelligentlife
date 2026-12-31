# ADDED 31 December 2026, after an outside text: infrared change per red change, W1 and W2, each half-year against the red season line. Secondary, not a main test.
import runpy,pathlib,json,csv,contextlib,io,numpy as np
D=pathlib.Path(__file__).parent
s=open(D/'pair-ps1neo.py').read(); i=s.index("print('\\nNEOWISE')"); head=s[:s.index("B='grizy'")]
t=json.load(open(D.parents[1]/'data/candidates/pair/trend.json'))['r']; Y=np.array(t['Y'],float); R=np.array(t['d'])-np.mean(t['d'])
for b in ('w1','w2'):
    c=s[i:].replace('w1mpro',b+'mpro').replace('w1sigmpro',b+'sigmpro').replace("['w1sigmpro']",f"['{b}sigmpro']").replace("['cc_flags'][0]",f"['cc_flags'][{int(b[1])-1}]").replace("['moon_masked'][0]",f"['moon_masked'][{int(b[1])-1}]")
    if b=='w2': c=c.replace('14.2<','14.0<').replace('<15.3','<15.5')
    g={'__file__':str(D/'pair-ps1neo.py')}; o=io.StringIO()
    try:
        with contextlib.redirect_stdout(o): exec(head+c,g)
    except Exception as e: print(b,'failed',type(e).__name__,e,o.getvalue()[-300:]); continue
    u=np.array(list(g['ho'])); m=56990+u*182.6; k=m>58331; yr=(m-58331)/365.25+2018-.5; q=g['q'][k]; w=np.array(g['w'])[k]; r=np.interp(yr[k],Y,R)
    def ratio(q): A=np.c_[np.ones(len(r)),r]/w[:,None]; z=np.linalg.lstsq(A,q/w,rcond=None)[0]; e=np.sqrt(np.linalg.inv(A.T@A)[1,1]); x=((q/w-A@z)**2).sum()/(len(r)-2); return z[1],e*max(1,x**.5),x
    a=ratio(q); n=[ratio((l-g['E'])[k])[0] for l in g['L']]; e=max(a[1],1.4826*np.median(np.abs(n))) if n else a[1]
    print(b,'half-years',len(r),'like stars',len(n),f'change per red change {a[0]:.2f} +- {a[1]:.2f}, chi2/n {a[2]:.1f}; the same number for stars that do not change: spread {1.4826*np.median(np.abs(n)):.2f}; used error {e:.2f}; from spots (0.45) {abs(a[0]-.45)/e:.1f}, from dust (0.07) {abs(a[0]-.07)/e:.1f}, from equal in all colours (1) {abs(a[0]-1)/e:.1f}')
