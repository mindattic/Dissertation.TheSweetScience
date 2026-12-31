import numpy as np
def facing(X):
    """Direction the boxer mostly punches in, from the farthest forward reaches."""
    r=np.concatenate([X[:,9]-X[:,5],X[:,10]-X[:,6]])[:,[0,2]]; q=np.linalg.norm(r,axis=-1); r=r[q>np.percentile(q,90)]; return np.arctan2(r[:,0].mean(),r[:,1].mean())
