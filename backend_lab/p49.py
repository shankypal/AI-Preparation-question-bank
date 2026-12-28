import json
from typing import Literal
from pydantic import BaseModel, ConfigDict, Field

class Invoice(BaseModel):
    model_config = ConfigDict(strict=True, extra="forbid")
    cents: int = Field(gt=0)
    currency: Literal["USD","EUR"]

def unique(pairs):
    data = dict(pairs)
    if len(data) != len(pairs):
        raise ValueError("duplicate key")
    return data

def parse(raw):
    return Invoice.model_validate(json.loads(raw, object_pairs_hook=unique))

try:
    parse('{"cents":1,"cents":2,"currency":"USD"}')
except ValueError:
    pass
else:
    raise AssertionError("duplicate accepted")
r = parse('{"cents":125,"currency":"USD"}')
print(r.cents,r.currency)
