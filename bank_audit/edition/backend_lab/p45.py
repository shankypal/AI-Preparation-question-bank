from pydantic import BaseModel, ConfigDict, Field

class Args(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)
    order: int = Field(gt=0)

def dispatch(name, raw, tenant, db):
    if name != "lookup":
        raise PermissionError("tool unavailable")
    args = Args.model_validate(raw)
    return db.get((tenant,args.order),"unavailable")

print(dispatch("lookup",{"order":7},"north",{("north",7):"ready"}))
