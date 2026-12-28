from tempfile import TemporaryDirectory
from pathlib import Path
from pymilvus import MilvusClient

with TemporaryDirectory() as folder:
    db = MilvusClient(str(Path(folder)/"demo.db"))
    try:
        db.create_collection(collection_name="docs", dimension=2, metric_type="COSINE")
        db.insert(collection_name="docs", data=[{"id":1,"vector":[1.,0.]}])
        print(db.search(collection_name="docs", data=[[1.,0.]], limit=1,
                        consistency_level="Strong"))
    finally:
        db.close()
