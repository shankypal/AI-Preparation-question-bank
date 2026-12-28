from typing import Literal, Self, Annotated
from pydantic import BaseModel, ConfigDict, Field, model_validator

class Outcome(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True, str_strip_whitespace=True)
    status: Literal["answered","abstain"]
    sources: list[Annotated[str, Field(min_length=1)]]

    @model_validator(mode="after")
    def consistent(self) -> Self:
        if bool(self.sources) != (self.status == "answered"):
            raise ValueError("evidence mismatch")
        if len(self.sources) != len(set(self.sources)):
            raise ValueError("duplicate citation")
        return self

print(Outcome(status="answered", sources=["P7"]).model_dump_json())
