from dataclasses import dataclass

@dataclass(frozen=True)
class User:
    tenant: str
    grants: frozenset[str]

def read(user: User, doc: int, records):
    if "docs:read" not in user.grants:
        return "unavailable"
    return records.get((user.tenant,doc),"unavailable")

records = {("B",7):"internal"}
user = User("A",frozenset({"docs:read"}))
print(read(user,7,records))
