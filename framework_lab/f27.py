from qdrant_client import QdrantClient, models as m
c = QdrantClient(":memory:")
c.create_collection("docs", vectors_config=m.VectorParams(size=2, distance=m.Distance.COSINE))
c.upsert("docs", points=[m.PointStruct(id=1, vector=[1.,0.], payload={"org":"A"})])
scope = m.Filter(must=[m.FieldCondition(key="org", match=m.MatchValue(value="A"))])
print([p.id for p in c.query_points("docs", query=[1.,0.], query_filter=scope,
                                    limit=1).points])
