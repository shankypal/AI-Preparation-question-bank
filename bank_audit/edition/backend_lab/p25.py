from pydantic import BaseModel, ConfigDict, Field, ValidationError

class Request(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True, str_strip_whitespace=True)
    prompt: str = Field(min_length=1, max_length=4096)
    max_tokens: int = Field(ge=1, le=512)

try:
    Request(prompt=" ", max_tokens=True)
except ValidationError as exc:
    assert exc.error_count() == 2
r = Request.model_validate({"prompt":" Hello ","max_tokens":16})
print(r.prompt, r.max_tokens)
