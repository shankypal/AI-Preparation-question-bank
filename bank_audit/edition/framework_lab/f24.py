import os
from pinecone import Pinecone
pc = Pinecone(api_key=os.environ["PINECONE_API_KEY"])
index = pc.Index(host=os.environ["INDEX_HOST"])
hits = index.query(namespace="demo", vector=[1.0,0.0], top_k=3,
                   filter={"active":{"$eq":True}}, include_metadata=True)
print([m.id for m in hits.matches])
