# ADDED 31 December 2026, asked by a reader: how much should W1 fade per change in r, if dark spots of temperature Ts grow on a star of 5,110 K? Blackbodies, small spots, one star.
import numpy as np
B=lambda l,T: 1/(np.exp(14387.77/(l*T))-1)
T=5110
for Ts in (4800,4500,4200,4000,3800,3500,3000):
    f=lambda l: 1-B(l,Ts)/B(l,T)
    print(Ts,'W1/r',round(f(3.353)/f(.644),2),'g/r',round(f(.481)/f(.644),2))
