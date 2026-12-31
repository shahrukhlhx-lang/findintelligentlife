# l_sep.py : distances named in the shot file, arcmin
import numpy as np
s=lambda a,b,c,d:np.hypot((a-c)*np.cos(np.radians(b)),b-d)*60
print('gone together 2129.398',s(285.85766,-12.30062,285.96993,-12.32456),'; 3009.149',s(285.89755,-12.34696,285.95795,-12.29947),'; jump pair',s(286.08113,-12.27083,285.84102,-12.32153))
