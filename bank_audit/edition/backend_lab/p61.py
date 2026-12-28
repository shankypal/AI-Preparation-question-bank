import json
from unittest.mock import Mock
from redis import Redis

def cached(client: Redis, tenant, item, load):
    key = json.dumps(["v1",tenant,item],separators=(",",":"))
    value = client.get(key)
    if value is None:
        value = load()
        client.set(key,value,ex=60)
    return value

client = Mock(spec=Redis)
client.get.side_effect = [None,"ready"]
load = Mock(return_value="ready")
values = [cached(client,"A",7,load) for _ in range(2)]
client.set.assert_called_once_with('["v1","A",7]',"ready",ex=60)
print(*values,load.call_count)
