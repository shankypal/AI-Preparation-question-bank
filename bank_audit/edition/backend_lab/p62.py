from redis import Redis
from unittest.mock import Mock

def consume(client: Redis, commit):
    batch = client.xreadgroup("workers","w1",{"jobs":">"},count=10,block=100)
    for stream, rows in batch:
        for msg_id, fields in rows:
            values = {k.decode() if isinstance(k,bytes) else k: v for k,v in fields.items()}
            commit(values["op"], values["value"])
            client.xack(stream,"workers",msg_id)

ledger = {}
def apply(key, value):
    if ledger.setdefault(key,value) != value:
        raise ValueError("payload conflict")

client = Mock(spec=Redis)
client.xreadgroup.return_value = [("jobs",[
    ("1-0",{"op":"K","value":"done"}),("2-0",{"op":"K","value":"done"})])]
consume(client,apply)
print(len(ledger),client.xack.call_count)
