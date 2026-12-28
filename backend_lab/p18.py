from typing import TypedDict, Literal, assert_never

class Success(TypedDict):
    kind: Literal["ok"]
    text: str

class Failure(TypedDict):
    kind: Literal["error"]
    status: int

def display(result: Success | Failure) -> str:
    if result["kind"] == "ok":
        return result["text"]
    if result["kind"] == "error":
        return "retry later" if result["status"] == 503 else "failed"
    assert_never(result)

print(display({"kind":"error", "status":503}))
