import os
from guidance import models, select
lm = models.Transformers(os.environ["MODEL"])
result = lm + "Ticket: Duplicate charge. Route: " + select(
    ["billing", "shipping", "review"], name="route")
print(result["route"])
