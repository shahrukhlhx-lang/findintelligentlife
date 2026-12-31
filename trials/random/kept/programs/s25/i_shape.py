# i_shape.py : in the single exposures: thickness of the marks in pixels (across the stroke), where they are, and how many pixels are lit
import numpy as np,pathlib; from PIL import Image; from scipy.ndimage import label,distance_transform_edt
H=pathlib.Path(__file__).resolve().parent
for f in sorted((H/'raw/single').glob('*image.jpg')):
    P=np.asarray(Image.open(f).convert('L')).astype(float); m=np.median(P[P>5]) if (P>5).any() else 0; s=1.48*np.median(abs(P[P>5]-m)) if (P>5).any() else 1; L,k=label(P>m+6*s,np.ones((3,3))); o=[]
    for i in range(1,k+1):
        q=L==i
        if q.sum()<8: continue
        y,x=np.nonzero(q); C=np.linalg.eigvalsh(np.cov(np.vstack([x,y]))); o.append((round(x.mean()),round(y.mean()),int(q.sum()),'long',round(4*C[1]**.5*.262,1),'arcsec; thickest place',round(2*distance_transform_edt(np.pad(q,1)).max()-1,1),'pixels'))
    print(f.name,'noise',round(s,1),o)
