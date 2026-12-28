import os, outlines
from typing import Literal
from transformers import AutoModelForCausalLM, AutoTokenizer

name = os.environ["MODEL"]
model = outlines.from_transformers(AutoModelForCausalLM.from_pretrained(name),
                                   AutoTokenizer.from_pretrained(name))
print(model("Classify: duplicate charge", Literal["billing","shipping","review"]))
