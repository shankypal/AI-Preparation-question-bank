import os
from vllm import LLM, SamplingParams

engine = LLM(model=os.environ["MODEL"], max_model_len=1024)
params = SamplingParams(temperature=0, max_tokens=24)
for item in engine.generate(["Explain caching.", "Explain batching."], params):
    print(item.outputs[0].text)
