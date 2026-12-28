from uuid import uuid4
from chromadb import EphemeralClient
from chromadb.config import Settings

client = EphemeralClient(Settings(anonymized_telemetry=False))
name = "docs-"+uuid4().hex
db = client.create_collection(name, embedding_function=None)
try:
    db.add(ids=["n1","s1"], embeddings=[[0.8,0.2],[1.,0.]],
           metadatas=[{"tenant":"north"},{"tenant":"south"}])
    result = db.query(query_embeddings=[[1.,0.]], n_results=1,
                      where={"tenant":"north"}, include=["metadatas"])
    if any(m["tenant"]!="north" for m in result["metadatas"][0]):
        raise PermissionError
    print(result["ids"][0])
finally:
    client.delete_collection(name)
