"""Run from this directory with python demo.py. Online generation is opt-in."""
import argparse
import json
import os
from pathlib import Path
from tempfile import TemporaryDirectory
from engine import Scope, Source, Platform, answer, load_encoder

SUPPORT = Scope("north", "support")
CASES = [("What is the return window for unopened products?", "returns"),
         ("How can I reset my password?", "account"),
         ("What is the ZX-41 warranty?", "warranty"),
         ("Where is parcel tracking available?", "shipping")]


def corpus(directory):
    files = [
        ("north","support","returns","txt","Unopened products have a return window of 30 days. Keep the receipt."),
        ("north","support","account","html","<nav>Noise</nav><p>Reset your password using the account recovery page.</p>"),
        ("north","support","warranty","csv","code,warranty\nZX-41,24 months\n"),
        ("north","support","shipping","txt","Parcel tracking is available in the dispatch email."),
        ("north","support","hours","txt","Phone support opens at nine on weekdays."),
        ("south","support","returns","txt","Unopened products have a return window of 90 days."),
        ("north","staff","payroll","txt","Payroll review is scheduled for Monday.")]
    sources = []
    for i,(tenant,group,doc,suffix,text) in enumerate(files):
        path = Path(directory)/f"{i}.{suffix}"
        path.write_text(text, encoding="utf-8")
        sources.append(Source(tenant, group, doc, "v1", path))
    return sources


def evaluate(engine, cases, scope):
    if not cases:
        raise ValueError("No labels")
    for mode in ("sparse","dense","hybrid"):
        ranks = []
        for query, target in cases:
            hits = engine.retrieve(query, scope, mode=mode, k=3)
            ranks.append(next((i for i,r in enumerate(hits,1) if r["doc"] == target),0))
        n = len(ranks)
        yield dict(mode=mode, ranks=ranks, hit_at_1=ranks.count(1)/n,
                   recall_at_3=sum(bool(i) for i in ranks)/n,
                   mrr_at_3=sum(1/i for i in ranks if i)/n)


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--query", default=CASES[0][0])
    p.add_argument("--manifest", type=Path, help="Trusted local JSON dataset")
    p.add_argument("--reranker", help="Local path to a one-score cross-encoder")
    p.add_argument("--online-model", help="Explicitly send selected text to an OpenAI model")
    args = p.parse_args()
    with TemporaryDirectory() as tmp:
        if args.manifest:
            config = json.loads(args.manifest.read_text(encoding="utf-8"))
            sources = [Source(s["tenant"],s["group"],s["doc"],s["revision"],
                              args.manifest.parent/s["path"]) for s in config["sources"]]
            scope = Scope(**config["scope"])
        else:
            sources, scope = corpus(tmp), SUPPORT
        reranker = None
        if args.reranker:
            from sentence_transformers import CrossEncoder
            reranker = CrossEncoder(args.reranker, local_files_only=True)
        engine = Platform(sources,load_encoder(),reranker)
        try:
            if not args.manifest:
                for row in evaluate(engine,CASES,scope):
                    print(json.dumps(row))
            client = None
            if args.online_model:
                from openai import OpenAI
                client = OpenAI(api_key=os.environ["OPENAI_API_KEY"], timeout=30, max_retries=1)
            print(json.dumps(answer(engine,args.query,scope,client,args.online_model),indent=2))
        finally:
            engine.close()

