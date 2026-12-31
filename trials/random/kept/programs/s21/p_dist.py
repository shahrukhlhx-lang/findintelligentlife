# p_dist.py : distances named in the shot file
import numpy as np
s=lambda a,b,c,d:np.hypot((a-c)*np.cos(np.radians(b)),b-d)*3600
print('2RXS from glow arcmin',s(131.2662,-70.4793,(8+45/60+16/3600)*15,-(70+36/60+17/3600))/60)
print('z=0.082 galaxy from blob 4 arcsec',s(130.80943,-70.39692,130.8116884,-70.3955082)); print('z galaxies from glow arcmin',[s(131.2662,-70.4793,a,b)/60 for a,b in((130.8116884,-70.3955082),(130.8173833,-70.4558768))])
