import chromadb
from uuid import uuid4
from chromadb.config import Settings
client = chromadb.EphemeralClient(Settings(anonymized_telemetry=False))
c = client.create_collection("demo"+uuid4().hex, embedding_function=None)
c.add(ids=["a","b"], embeddings=[[1.,0.],[0.,1.]],
      metadatas=[{"scope":"demo"},{"scope":"other"}])
print(c.query(query_embeddings=[[1.,0.]], where={"scope":"demo"},
              n_results=1)["ids"][0])
