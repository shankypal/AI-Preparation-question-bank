"""Offline CPU exercise. PyTorch only. Uses a toy vocabulary and random initialization."""
import copy, math, tempfile
from pathlib import Path
import torch
from torch import nn
from torch.nn import functional as F

torch.set_num_threads(1)
torch.manual_seed(27)
VOCAB = "pad bos red blue green amber sort echo sep eos".split()
PAD, BOS, RED, BLUE, GREEN, AMBER, SORT, ECHO, SEP, EOS = range(len(VOCAB))


def examples(task):
    # Split by input combination, never by individual tokens.
    rows = []
    for a in range(RED, AMBER+1):
        for b in range(RED, AMBER+1):
            target = [a,b] if task == ECHO else sorted([a,b])
            rows.append([BOS,task,a,b,SEP,*target,EOS])
    x = torch.tensor(rows)
    held = torch.tensor([i in (2,7,8,13) for i in range(len(rows))])
    return x[~held], x[held]


class Decoder(nn.Module):
    def __init__(self):
        super().__init__()
        self.word = nn.Embedding(10,32)
        self.pos = nn.Embedding(8,32)
        self.block = nn.TransformerEncoderLayer(32,4,64,dropout=0.,batch_first=True,
                                                norm_first=True)
        self.head = nn.Linear(32,10)
    def forward(self, ids):
        t = ids.size(1)
        h = self.word(ids) + self.pos(torch.arange(t))
        causal = torch.ones(t,t,dtype=torch.bool).triu(1)
        return self.head(self.block(h,src_mask=causal))


def loss(model, rows, response_only):
    # Position 4 (SEP) predicts the first answer token at position 5.
    logits = model(rows[:,:-1])
    labels = rows[:,1:].clone()
    if response_only:
        labels[:,:4] = -100
    return F.cross_entropy(logits.flatten(0,1),labels.flatten(),ignore_index=-100)


class Adapter(nn.Module):
    def __init__(self, base, rank=4, alpha=8):
        super().__init__()
        self.base = base
        self.a = nn.Linear(base.in_features,rank,bias=False)
        self.b = nn.Linear(rank,base.out_features,bias=False)
        nn.init.zeros_(self.b.weight)
        self.scale = alpha / rank
    def forward(self,x):
        return self.base(x) + self.scale * self.b(self.a(x))
    @torch.no_grad()
    def merge(self):
        layer = copy.deepcopy(self.base)
        layer.weight.add_(self.scale * self.b.weight @ self.a.weight)
        return layer


def fit(model, rows, steps, response_only=True):
    trainable = [p for p in model.parameters() if p.requires_grad]
    opt = torch.optim.AdamW(trainable,lr=.012,weight_decay=.01)
    model.train()
    before = loss(model,rows,response_only).item()
    for _ in range(steps):
        opt.zero_grad(set_to_none=True)
        value = loss(model,rows,response_only)
        if not torch.isfinite(value):
            raise ValueError("non-finite loss")
        value.backward()
        nn.utils.clip_grad_norm_(trainable,1.)
        opt.step()
    after = loss(model,rows,response_only).item()
    print(f"{sum(p.numel() for p in trainable)} trainable | loss {before:.4f} -> {after:.4f}")
    assert after < before


@torch.no_grad()
def measure(model, rows):
    model.eval()
    out = rows[:,:5]
    for _ in range(3):
        token = model(out)[:,-1].argmax(-1,keepdim=True)
        out = torch.cat([out,token],dim=1)
    return round(loss(model,rows,True).item(),4), int((out==rows).all(1).sum())


def main():
    echo, old = examples(ECHO)
    train, valid = examples(SORT)
    base = Decoder()
    print("Toy causal pretraining on echo rows")
    fit(base,echo,100,False)
    full = copy.deepcopy(base)
    print("Full response-only SFT")
    fit(full,train,90)
    tuned = copy.deepcopy(base).requires_grad_(False)
    tuned.head = Adapter(tuned.head)
    assert torch.allclose(tuned(train),base(train))
    frozen = {n:p.detach().clone() for n,p in tuned.named_parameters() if not p.requires_grad}
    print("Rank-4 output-head LoRA")
    fit(tuned,train,140)
    for n,p in tuned.named_parameters():
        if n in frozen:
            assert torch.equal(p,frozen[n])
    # Serialize just the factors. The matching base and scaling are required.
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder)/"adapter.pt"
        torch.save({"a":tuned.head.a.weight.detach(),"b":tuned.head.b.weight.detach()},path)
        state = torch.load(path,weights_only=True)
        restored = copy.deepcopy(base)
        restored.head = Adapter(restored.head)
        with torch.no_grad():
            restored.head.a.weight.copy_(state["a"])
            restored.head.b.weight.copy_(state["b"])
        assert torch.allclose(tuned(valid),restored(valid))
        restored.head = restored.head.merge()
        torch.testing.assert_close(tuned(valid),restored(valid),rtol=1e-4,atol=1e-5)
    # Changing a future target must not affect prefix scores.
    changed = train.clone()
    changed[:,5:] = PAD
    torch.testing.assert_close(base(train)[:,:5],base(changed)[:,:5])
    print("Validation (response loss, exact matches out of four)")
    for tag,model in [("base",base),("full",full),("adapter",tuned)]:
        print(tag,"sort",measure(model,valid),"echo",measure(model,old))
    print("Frozen weights, causal masking, adapter reload and merge checks passed.")


if __name__=="__main__":
    main()

