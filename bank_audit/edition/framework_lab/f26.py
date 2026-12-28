import numpy as np, faiss
x = np.array([[3,0],[0,1]], dtype="float32")
q = np.array([[1,1.5]], dtype="float32")
for a in (x,q):
    if (np.linalg.norm(a,axis=1)==0).any():
        raise ValueError("zero vector")
    faiss.normalize_L2(a)
index = faiss.IndexFlatIP(2)
index.add(x)
scores, ids = index.search(q, 1)
print(ids.tolist(), scores.tolist())
