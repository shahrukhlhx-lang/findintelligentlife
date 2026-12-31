import numpy as np
C=np.load('s8/cand.npy'); C=C[np.argsort(C[:,0])]; K=[]
for i,c in enumerate(C):
    d=np.hypot(C[:,2]-c[2],C[:,3]-c[3]); dt=C[:,0]-c[0]; same=(d<1.6)&(abs(dt)<.02)&(np.arange(len(C))!=i)&((C[:,0]!=c[0])|(C[:,1]!=c[1])); oth=(d<2.2)&(abs(dt)>.3)
    if same.any() and not oth.any(): K.append(np.r_[c,same.sum()])
K=np.array(K); print('seen twice within half an hour, never on other days:',len(K)); [print('%.4f D%d x%d y%d s%.1f n%d %.4f %.4f lam %.2f twins %d'%tuple(k)) for k in K]
