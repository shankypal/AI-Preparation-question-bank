import torch
from transformers import GPT2Config, GPT2LMHeadModel

torch.manual_seed(7)
cfg = GPT2Config(vocab_size=32, n_layer=1, n_head=2, n_embd=16,
                 n_positions=16, bos_token_id=1, eos_token_id=2, pad_token_id=0)
model = GPT2LMHeadModel(cfg).eval()
ids = torch.tensor([[1, 5, 6]])
with torch.inference_mode():
    out = model.generate(ids, attention_mask=torch.ones_like(ids),
                         max_new_tokens=2, do_sample=False)
print(out[:, ids.shape[1]:].tolist())
