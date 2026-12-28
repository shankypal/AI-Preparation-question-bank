# Fine-tuning lab

Tested locally with Python 3.14.3, PyTorch 2.15.0+cpu and Transformers 5.26.0. Use a fresh virtual environment with compatible PyTorch wheels. The scripts initialize small models locally, require no credentials or downloaded model weights, and use synthetic data. Run from this directory with assertions enabled.

```sh
python -m pip install -r requirements.txt
python train.py
python numerics.py
python transformers_lab.py
```

## Measured CPU results

The custom causal decoder uses ten token IDs. It first learns to echo two input symbols, then learns a sorting task. There are 12 training and four held-out combinations per task. The full update uses 90 steps and the rank-four output-head adapter uses 140 steps. These are deliberately small diagnostic runs with different budgets. They cannot rank methods for an enterprise workload.

| Model | Trainable parameters in stage | Sort validation loss | Sort exact / 4 | Echo exact / 4 |
|---|---:|---:|---:|---:|
| Base after echo | 9,450 | 3.5674 | 2 | 4 |
| Full SFT | 9,450 | 6.4288 | 0 | 0 |
| LoRA on output head | 168 | 3.0066 | 1 | 1 |

The original echo model can get already-sorted examples right by copying. The fully tuned model reached a printed training loss of 0.0000 while failing all held-out sorting cases. Both adapted variants lose earlier skills. Neither passes a sensible release gate. Repeat with more combinations, several seeds, matched budgets and retained-task examples. Select settings on a development split and add a separate final test before claiming generalization. Small numerical differences across devices and versions are expected.

train.py checks causal masking, frozen parameters, factor reload and merged logits. Its custom adapter illustrates the math and is not a PEFT checkpoint. The temporary checkpoint is removed when the exercise ends.

transformers_lab.py uses a randomly initialized one-layer GPT-2 configuration and the toy token IDs. Its training loss moved from 2.3048 to 0.0136 and reload reproduced validation logits. This checks the serialization path. Compare the unshifted label mask in this file with manual shifting in train.py. The library selected its default causal language-model loss.

numerics.py checks DPO, the clipped PPO surrogate, temperature-scaled distillation, symmetric fake quantization, memory estimation and LoRA parameter counts. Fake four-bit codes occupy int8 containers. This exercise does not implement packed GPU kernels. No GPU training, distributed cluster, production benchmark, real teacher endpoint or full preference-training run was performed.

## Optional single-GPU recipe

gpu_recipe.py is a syntax-checked, unexecuted example for a local, compatible Llama-style plain completion checkpoint with q_proj and v_proj. In a separate compatible CUDA environment install Transformers, Accelerate, PEFT, PyTorch and bitsandbytes for the four-bit path. It expects separate train and validation JSONL files with one object per line, such as `{"prompt":"Route a late parcel","answer":"shipping"}`. Group and deduplicate data before splitting. The template encodes the two parts separately by design. Use the checkpoint-specific chat template and verified masks for chat models.

```sh
python gpu_recipe.py ./base train.jsonl valid.jsonl ./runs/lora
python gpu_recipe.py ./base train.jsonl valid.jsonl ./runs/qlora --four-bit
```

This small-data example loads rows into memory, uses one example per step and saves inference adapters per epoch. It is not a resumable distributed trainer. Compare validation loss, generation quality and retention before choosing an epoch. Keep the original base revision and adapter configuration. GPU packages are deliberately separate from the CPU requirements.
