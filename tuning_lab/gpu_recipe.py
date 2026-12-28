"""Illustrative single-GPU LoRA / QLoRA recipe. Requires compatible additional packages.
Inputs: local Llama-style checkpoint and reviewed JSONL with prompt and answer strings.
Plain completion template only. Do not reuse this template for chat checkpoints.
"""
import argparse, json, torch
from torch.utils.data import DataLoader
from transformers import AutoTokenizer, AutoModelForCausalLM, BitsAndBytesConfig
from peft import LoraConfig, get_peft_model, prepare_model_for_kbit_training


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("base")
    parser.add_argument("train")
    parser.add_argument("valid")
    parser.add_argument("output")
    parser.add_argument("--four-bit",action="store_true")
    args = parser.parse_args()
    if not torch.cuda.is_available() or not torch.cuda.is_bf16_supported():
        raise RuntimeError("Example requires a BF16-capable CUDA GPU")
    tok = AutoTokenizer.from_pretrained(args.base,local_files_only=True)
    if tok.eos_token_id is None:
        raise ValueError("No EOS token")
    cfg = {}
    if args.four_bit:
        cfg["quantization_config"] = BitsAndBytesConfig(load_in_4bit=True,
            bnb_4bit_quant_type="nf4", bnb_4bit_use_double_quant=True,
            bnb_4bit_compute_dtype=torch.bfloat16)
    model = AutoModelForCausalLM.from_pretrained(args.base,local_files_only=True,
            dtype=torch.bfloat16,device_map={"":0},**cfg)
    model.config.use_cache = False
    if args.four_bit:
        model = prepare_model_for_kbit_training(model,use_gradient_checkpointing=True)
    model = get_peft_model(model,LoraConfig(task_type="CAUSAL_LM",r=8,lora_alpha=16,
                              lora_dropout=.05,target_modules=["q_proj","v_proj"]))
    model.print_trainable_parameters()

    def read(path):
        rows = []
        with open(path,encoding="utf8") as f:
            for line in f:
                item=json.loads(line)
                prompt=item["prompt"].strip()
                answer=item["answer"].strip()
                if not prompt or not answer:
                    raise ValueError("empty example")
                prefix=tok.encode(prompt+"\nAnswer:",add_special_tokens=False)
                if tok.bos_token_id is not None:
                    prefix=[tok.bos_token_id]+prefix
                reply=tok.encode(" "+answer,add_special_tokens=False)+[tok.eos_token_id]
                if len(prefix)+len(reply)>1024:
                    raise ValueError("split or review long examples")
                rows.append(dict(input_ids=torch.tensor(prefix+reply),
                                 labels=torch.tensor([-100]*len(prefix)+reply)))
        if not rows:
            raise ValueError("empty split")
        return rows

    train,valid=read(args.train),read(args.valid)
    opt=torch.optim.AdamW((p for p in model.parameters() if p.requires_grad),lr=1e-4)
    torch.cuda.reset_peak_memory_stats()
    for epoch in range(2):
        model.train()
        for batch in DataLoader(train,batch_size=1,shuffle=True):
            opt.zero_grad(set_to_none=True)
            loss=model(**{k:v.cuda() for k,v in batch.items()}).loss
            if not torch.isfinite(loss):
                raise ValueError("nonfinite loss")
            loss.backward()
            torch.nn.utils.clip_grad_norm_(model.parameters(),1.)
            opt.step()
        model.eval()
        total=count=0
        with torch.no_grad():
            for batch in DataLoader(valid,batch_size=1):
                n=int((batch["labels"]!=-100).sum())
                loss=model(**{k:v.cuda() for k,v in batch.items()}).loss
                total+=loss.item()*n
                count+=n
        print(epoch,"validation NLL",total/count,"peak allocated GiB",
              torch.cuda.max_memory_allocated()/2**30)
        folder=f"{args.output}/epoch-{epoch}"
        model.save_pretrained(folder)
        tok.save_pretrained(folder)


if __name__=="__main__":
    main()

