from transformers import LlamaConfig, LlamaForCausalLM
from peft import LoraConfig, get_peft_model

base = LlamaForCausalLM(LlamaConfig(vocab_size=64, hidden_size=32,
    intermediate_size=64, num_hidden_layers=1, num_attention_heads=4,
    num_key_value_heads=4))
cfg = LoraConfig(r=4, lora_alpha=8, target_modules=["q_proj","v_proj"],
                 task_type="CAUSAL_LM")
model = get_peft_model(base, cfg)
model.print_trainable_parameters()
assert any("lora_" in n and p.requires_grad for n,p in model.named_parameters())
