from dataclasses import dataclass

@dataclass(frozen=True)
class Credit:
    actor: str
    account: str
    cents: int

def matches(request, approved, expires, now):
    return now < expires and request == approved

grant = Credit("sam","A",2000)
assert matches(grant, grant, 20, 10)
assert not matches(Credit("sam","A",20000), grant, 20, 10)
assert not matches(grant, grant, 20, 20)
