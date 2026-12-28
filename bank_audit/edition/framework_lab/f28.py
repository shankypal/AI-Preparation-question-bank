import weaviate
from weaviate.classes.query import MetadataQuery
with weaviate.connect_to_local() as client:
    docs = client.collections.use("Article")
    hits = docs.query.hybrid(query="AB12", vector=[1.,0.], alpha=0.35,
                             limit=3, return_metadata=MetadataQuery(score=True))
    for hit in hits.objects:
        print(hit.uuid, hit.metadata.score)
