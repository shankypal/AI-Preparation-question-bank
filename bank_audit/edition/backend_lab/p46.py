import json

def collect(events):
    buffers, done = {}, {}
    total = 0
    for i, (key, fragment, final) in enumerate(events):
        if i>=1000 or not isinstance(key,str) or not 0<len(key)<=64:
            raise ValueError("event limit or key")
        if key in done or type(final) is not bool or not isinstance(fragment,str):
            raise ValueError("invalid event")
        total += len(fragment.encode())
        if total>8192:
            raise ValueError("too large")
        buffers.setdefault(key,[]).append(fragment)
        if final:
            value = json.loads("".join(buffers.pop(key)))
            if type(value) is not dict:
                raise ValueError("object needed")
            done[key] = value
    if buffers:
        raise ValueError("incomplete")
    return done

print(collect([("x",'{"n":',False),("y",'{"n":2}',True),("x","1}",True)]))
