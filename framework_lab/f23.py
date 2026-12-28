import os
from litellm import Router

models = [{"model_name":name, "litellm_params":{"model":"openai/"+os.environ[key]}}
          for name,key in [("main","MODEL"),("backup","BACKUP")]]
router = Router(model_list=models, num_retries=0, fallbacks=[{"main":["backup"]}])
result = router.completion(model="main", messages=[{"role":"user","content":"Say OK"}])
print(result.choices[0].message.content)
