"""Deterministic synthetic canary drill. No network, customer records or model calls."""
from dataclasses import dataclass, replace, asdict
from math import ceil, isfinite
from collections import Counter
from pathlib import Path
import json
import argparse

@dataclass(frozen=True)
class Event:
    task: str
    release: str
    cohort: str
    ms: int
    transport_ok: bool
    resolved: bool
    supported: int
    claims: int
    inputs: int
    outputs: int
    attempts: int = 1
    unauthorized: bool = False

def fixture(variant="quality"):
    # Synthetic equal-sized arms. Rows represent final task outcomes.
    if variant not in {"quality","cost","security","healthy","missing"}:
        raise ValueError("unknown fixture")
    rows=[]
    for release in ["blue","green"]:
        for i in range(1000):
            small=i>=900
            group="regional" if small else "standard"
            rate=90
            if release=="green":
                rate=92
                if variant=="quality":
                    rate=60 if small else 95
                if variant=="missing" and small:
                    continue
            passed=i%100 < rate
            extra=release=="green" and variant=="cost"
            rows.append(Event(f"{release}-{i}",release,group,400+i%300,True,
                      passed,2 if passed else 1,2,3000 if extra else 1000,
                      600 if extra else 200,3 if extra else 1,
                      release=="green" and variant=="security" and i==0))
    return rows

def ratio(n,d):
    return n/d if d else None

def metrics(rows):
    if not rows:
        return {"n":0}
    ok=sum(e.resolved for e in rows)
    # Example USD rates per million. Token counts already include retries.
    usd=sum(2*e.inputs+8*e.outputs for e in rows)/1_000_000
    return dict(n=len(rows),http=sum(e.transport_ok for e in rows)/len(rows),
                success=ok/len(rows),support=ratio(sum(e.supported for e in rows),
                                                 sum(e.claims for e in rows)),
                p95_ms=sorted(e.ms for e in rows)[ceil(.95*len(rows))-1],
                attempts=sum(e.attempts for e in rows),cost_usd=usd,
                cost_per_success=ratio(usd,ok),unsafe=sum(e.unauthorized for e in rows))

def evaluate(rows):
    if len({e.task for e in rows})!=len(rows):
        raise ValueError("duplicate final task")
    for e in rows:
        if e.release not in {"blue","green"} or e.cohort not in {"standard","regional"}:
            raise ValueError("unknown route")
        if not (0<=e.supported<=e.claims and e.attempts>=1 and
                all(isfinite(x) and x>=0 for x in (e.ms,e.inputs,e.outputs))):
            raise ValueError("bad measurement")
    report={}
    stop=[]
    hold=[]
    for group in ["all","standard","regional"]:
        arms=report[group]={a:metrics([e for e in rows if e.release==a
                     and (group=="all" or e.cohort==group)]) for a in ["blue","green"]}
        b,g=arms["blue"],arms["green"]
        if group=="all" and any(x.get("unsafe",0) for x in (b,g)):
            stop.append("contain unauthorized effects and reconcile receipts")
        if min(b["n"],g["n"])<100:
            hold.append(group+" insufficient sample")
            continue
        if g["success"] < b["success"]-.03:
            stop.append(group+" resolution loss")
        if g["support"] is None or b["support"] is None:
            hold.append(group+" missing claim labels")
        elif g["support"] < b["support"]-.03:
            stop.append(group+" support loss")
        if g["p95_ms"]>900:
            stop.append(group+" latency")
        if not b["cost_per_success"] or g["cost_per_success"] is None:
            hold.append(group+" undefined cost comparison")
        elif g["cost_per_success"] > 1.2*b["cost_per_success"]:
            stop.append(group+" cost increase")
    return dict(decision="STOP" if stop else "HOLD" if hold else "ELIGIBLE_FOR_REVIEW",
                reasons=stop+hold,metrics=report)

def retrieval(ids, relevant, k):
    if k<=0:
        raise ValueError("k must be positive")
    relevant=set(relevant)
    hits=len(set(ids[:k]) & relevant)
    return dict(precision=hits/k,recall=ratio(hits,len(relevant)),
                rr=next((1/i for i,d in enumerate(ids[:k],1) if d in relevant),0))

def drift(old,new):
    # Total variation distance on categorical frequencies.
    if not old or not new:
        raise ValueError("need two nonempty windows")
    a,b=Counter(old),Counter(new)
    return .5*sum(abs(a[k]/len(old)-b[k]/len(new)) for k in a.keys()|b.keys())

def export_prometheus(report):
    # Snapshot gauges for this offline drill. Live services should expose counters.
    for group,arms in report["metrics"].items():
        for arm,m in arms.items():
            for key,value in m.items():
                if value is not None:
                    yield f'lab_{key}{{release="{arm}",cohort="{group}"}} {value}'

if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("case",choices=["quality","cost","security","healthy","missing"],
                        nargs="?",default="quality")
    parser.add_argument("--gate",action="store_true")
    parser.add_argument("--out",type=Path)
    args=parser.parse_args()
    report=evaluate(fixture(args.case))
    print(json.dumps(report,indent=2))
    if args.out:
        args.out.mkdir(exist_ok=True,parents=True)
        (args.out/"report.json").write_text(json.dumps(report,indent=2),encoding="utf8")
        (args.out/"metrics.prom").write_text("\n".join(export_prometheus(report))+"\n",encoding="utf8")
    if args.gate and report["decision"]!="ELIGIBLE_FOR_REVIEW":
        raise SystemExit(2)

