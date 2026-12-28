"""Small numerical checks for alignment, quantization and sizing. PyTorch CPU."""
import torch
from torch.nn import functional as F


def dpo(policy, reference, beta=.1):
    # Last axis is [chosen, rejected], each a sum of response log probabilities.
    margin = policy - reference.detach()
    return -F.logsigmoid(beta * (margin[...,0]-margin[...,1])).mean()


def ppo_loss(new_logp, old_logp, advantages, eps=.2):
    ratio = (new_logp - old_logp.detach()).exp()
    a = advantages.detach()
    return -torch.minimum(ratio*a, ratio.clamp(1-eps,1+eps)*a).mean()


def distill(student, teacher, labels, temperature=2., soft_weight=.6):
    # Inputs are valid token rows with a shared vocabulary, no padding.
    t = temperature
    kl = F.kl_div(F.log_softmax(student/t,dim=-1),
                  F.softmax(teacher.detach()/t,dim=-1),reduction="batchmean")
    return soft_weight*t*t*kl + (1-soft_weight)*F.cross_entropy(student,labels)


def simulate(weights, bits):
    # Per-row symmetric fake quantization. Uses int8 containers even for four bits.
    if bits not in (4,8):
        raise ValueError("expected 4 or 8")
    limit = 2**(bits-1)-1
    peak = weights.abs().amax(dim=-1,keepdim=True)
    scale = torch.where(peak>0,peak/limit,torch.ones_like(peak))
    codes = (weights/scale).round().clamp(-limit,limit).to(torch.int8)
    return codes, scale, codes.float()*scale


def sizes(parameters, layers, kv_heads, width, tokens, replicas=1):
    return {"4bit_raw_GB":parameters*.5/1e9,
            "8bit_raw_GB":parameters/1e9,
            "bf16_raw_GB":parameters*2/1e9,
            "adam_example_GB":parameters*16/1e9,
            "kv_GiB":2*layers*kv_heads*width*tokens*replicas*2/2**30}


def allocation(rank, dims):
    return sum(rank*(din+dout) for din,dout in dims)


if __name__=="__main__":
    scores = torch.tensor([[-2.,-3.]])
    torch.testing.assert_close(dpo(scores,scores),torch.log(torch.tensor(2.)))
    assert dpo(torch.tensor([[-1.,-5.]]),scores)<dpo(scores,scores)
    torch.testing.assert_close(ppo_loss(torch.log(torch.tensor([1.5,.5])),
        torch.zeros(2),torch.tensor([2.,-2.])),torch.tensor(-.4))
    s = torch.tensor([[.5,1.]],requires_grad=True)
    teacher = torch.tensor([[1.,2.]],requires_grad=True)
    distill(s,teacher,torch.tensor([1])).backward()
    assert s.grad.isfinite().all() and teacher.grad is None
    w = torch.tensor([[0.,.1,.4,-1.],[0.,0.,0.,0.]])
    for bits in (4,8):
        q,scale,deq = simulate(w,bits)
        assert torch.all((deq-w).abs()<=scale/2+1e-6)
        print(bits,"bit simulated MSE",float((deq-w).square().mean()))
    assert allocation(8,[(4096,4096)])==65536
    result=sizes(7_000_000_000,32,8,128,8192)
    assert result["kv_GiB"]==1 and result["adam_example_GB"]==112
    print(result)
    print("All six numerical exercises passed")

