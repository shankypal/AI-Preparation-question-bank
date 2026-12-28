import numpy as np

def pool(tokens, mask):
    x = np.asarray(tokens, dtype=float)
    keep = np.asarray(mask, dtype=bool)
    if x.ndim != 2 or keep.shape != (len(x),) or not keep.any():
        raise ValueError("bad mask")
    v = x[keep].mean(axis=0)
    norm = np.linalg.norm(v)
    if not np.isfinite(norm) or norm == 0:
        raise ValueError("bad vector")
    return v/norm

print(pool([[3,0],[0,4],[99,99]],[1,1,0]).tolist())
