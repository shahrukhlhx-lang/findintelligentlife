# ADDED after the result of ASAS-SN was known: our pair with each camera left out, and the step from season 2024 to 2025.
import runpy,pathlib,io,contextlib,numpy as np
D=pathlib.Path(__file__).parent
with contextlib.redirect_stdout(io.StringIO()): Q=runpy.run_path(str(D/'pair-asassn-test.py'),run_name='x')
rel,read,A,gmag,against,slope,solve,K,use,R=[Q[k] for k in('rel','read','A','gmag','against','slope','solve','K','use','R')]
g=gmag('ours'); d=read(A/'ours.csv',True)
for u in [None]+list(solve(d)[1]):
    r=rel(d,g,drop_cam=u); print('without',u,'not solvable' if r is None else (lambda y:f'fading {slope(y):+.3f}, step 2024 to 2025 {-(y[7]-y[6])*K:+.3f}')(against(r)))
print('steps of the comparison stars',np.sort([round(float(-(y[7]-y[6])*K),3) for y in (against(R[n],n) for n in use)]))
