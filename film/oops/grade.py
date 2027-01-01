import sys,numpy as np; from PIL import Image
a=np.asarray(Image.open(sys.argv[1]).convert('RGB')).astype(float); k=float(sys.argv[3]); L=(a@[.2126,.7152,.0722])[...,None]; b=L+(a-L)*k; b=np.where(b>205,205+(b-205)*.62,b); b=np.where(b<90,b-(90-b)*.10,b); Image.fromarray(np.clip(b,0,255).astype('u1')).save(sys.argv[2])
