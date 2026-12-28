import os, instructor
from pydantic import BaseModel, Field

class Invoice(BaseModel):
    cents: int | None = Field(default=None, ge=0)

client = instructor.from_provider("openai/"+os.environ["MODEL"])
obj = client.create(response_model=Invoice, max_retries=2, messages=[
    {"role":"user","content":"Extract cents or null. Invoice total USD 12.50."}])
print(obj.model_dump())
