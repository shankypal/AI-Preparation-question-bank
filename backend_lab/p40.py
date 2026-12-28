from threading import Lock
from uuid import uuid4
from chromadb import EphemeralClient
from chromadb.config import Settings

client = EphemeralClient(Settings(anonymized_telemetry=False))
lock = Lock()
names = []
def build(version, encode):
    name = "snap-"+uuid4().hex
    col = client.create_collection(name, embedding_function=None)
    names.append(name)
    ids = ["cat","dog"]
    col.upsert(ids=ids, embeddings=[encode(i) for i in ids])
    pair = (version, encode, col)
    if col.count()!=2 or lookup(pair,"cat")!="cat":
        raise RuntimeError("bad snapshot")
    return pair

def lookup(pair, word):
    _, encode, col = pair
    return col.query(query_embeddings=[encode(word)], n_results=1)["ids"][0][0]

try:
    active = build("v1", lambda w:[1.,0.] if w=="cat" else [0.,1.])
    new = build("v2", lambda w:[0.,1.] if w=="cat" else [1.,0.])
    with lock:
        active = new
    with lock:
        pinned = active
    print(pinned[0], lookup(pinned,"cat"))
finally:
    for name in names:
        client.delete_collection(name)
