"""Offline Transformers integration using the toy integer vocabulary from train.py."""
import tempfile
import torch
from transformers import GPT2Config, GPT2LMHeadModel
from train import examples, SORT, PAD, BOS, EOS


def main():
    torch.manual_seed(17)
    train, valid = examples(SORT)
    config = GPT2Config(vocab_size=10,n_positions=8,n_embd=32,n_layer=1,n_head=4,
                        bos_token_id=BOS,eos_token_id=EOS,pad_token_id=PAD,
                        resid_pdrop=0.,attn_pdrop=0.,embd_pdrop=0.)
    model = GPT2LMHeadModel(config)
    labels = train.clone()
    # Transformers shifts inside the model, so mask the first five ORIGINAL positions.
    labels[:,:5] = -100
    opt = torch.optim.AdamW(model.parameters(),lr=.006)
    model.train()
    losses = []
    for step in range(40):
        opt.zero_grad(set_to_none=True)
        out = model(input_ids=train,labels=labels,use_cache=False)
        assert torch.isfinite(out.loss)
        losses.append(out.loss.item())
        out.loss.backward()
        torch.nn.utils.clip_grad_norm_(model.parameters(),1.)
        opt.step()
    assert losses[-1] < losses[0]
    model.eval()
    with tempfile.TemporaryDirectory() as folder, torch.no_grad():
        model.save_pretrained(folder)
        restored = GPT2LMHeadModel.from_pretrained(folder,local_files_only=True).eval()
        expected = model(input_ids=valid).logits
        actual = restored(input_ids=valid).logits
        torch.testing.assert_close(actual,expected)
        print("Loss first and last",losses[0],losses[-1])
        print("Restored Transformers checkpoint matches validation logits")


if __name__=="__main__":
    main()

