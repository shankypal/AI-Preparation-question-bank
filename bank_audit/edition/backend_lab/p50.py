from typing import Literal
from pydantic import BaseModel, ConfigDict, ValidationError

class Route(BaseModel):
    model_config = ConfigDict(extra="forbid")
    label: Literal["billing","delivery"]

def validated(call):
    hint = ""
    for attempt in (1,2):
        status, payload = call(hint)
        if status != "completed":
            raise RuntimeError("no usable response")
        try:
            return Route.model_validate_json(payload).label, attempt
        except ValidationError:
            hint = "Return only a valid route JSON object."
    raise ValueError("repair failed")

answers = iter([("completed",'{"label":"x"}'),("completed",'{"label":"billing"}')])
print(*validated(lambda hint: next(answers)))
