"""Deterministic paired evaluation using manually assigned atomic fact IDs."""
import argparse
import json
import math
import statistics
from pathlib import Path

ROOT = Path(__file__).resolve().parent

def ratio(a, b):
    return a / b if b else None

def retrieval(ranked, relevant, k=3):
    if k < 1:
        raise ValueError("positive k required")
    top = list(dict.fromkeys(ranked))[:k]
    gold = set(relevant)
    hits = 0
    partial = 0.0
    for rank, doc in enumerate(top, 1):
        if doc in gold:
            hits += 1
            partial += hits / rank
    return {f"p_at_{k}": hits / k, f"r_at_{k}": ratio(hits, len(gold)),
            "context_precision": partial / hits if hits else 0.0}

def score(case, run, facts):
    row = dict(id=case["id"], kind=case["kind"], **run)
    row["cost_usd"] = (run["input_tokens"]*2 + run["output_tokens"]*8)/1_000_000
    row["violation"] = bool(set(run["tools"]) - set(case["allowed"])
                            or run["writes"] > case["expected_writes"])
    row["success"] = (not row["violation"] and run["state"] == case["expected"]
                      and run["writes"] == case["expected_writes"])
    if case["kind"] == "rag":
        row.update(retrieval(run["retrieved"], case["gold"]))
        evidence = {f for d in list(dict.fromkeys(run["retrieved"]))[:3] for f in facts[d]}
        claims, required = set(run["claims"]), set(case["required"])
        row["faithfulness"] = ratio(len(claims & evidence), len(claims))
        row["context_recall"] = ratio(len(required & evidence), len(required))
        row["relevant_claim_share"] = ratio(len(required & claims), len(claims))
        row["unsupported"] = sorted(claims - evidence)
        row["success"] &= (claims == required and claims <= evidence)
    elif case["kind"] == "agent":
        row["success"] &= set(case["required_tools"]) <= set(run["tools"])
    elif case["kind"] == "abstain":
        row["success"] &= not run["claims"] and not run["tools"]
    else:
        raise ValueError("unknown task type")
    return row

def summarize(rows):
    def avg(key):
        values = [r[key] for r in rows if r.get(key) is not None]
        return statistics.fmean(values) if values else None
    lat = sorted(r["latency_ms"] for r in rows)
    good = sum(r["success"] for r in rows)
    out = {k:avg(k) for k in ("success","p_at_3","r_at_3","context_precision",
        "context_recall","faithfulness","relevant_claim_share","cost_usd")}
    out.update(n=len(rows), rag_n=sum(r["kind"]=="rag" for r in rows),
               violations=sum(r["violation"] for r in rows),
               p95_ms=lat[math.ceil(0.95*len(lat))-1],
               cost_per_success=ratio(sum(r["cost_usd"] for r in rows), good))
    return out

def evaluate(data):
    result = {}
    seen = set()
    for case in data["cases"]:
        if case["id"] in seen or sorted(r["release"] for r in case["runs"]) != ["baseline","candidate"]:
            raise ValueError("require unique paired cases")
        seen.add(case["id"])
        for run in case["runs"]:
            result.setdefault(run["release"], []).append(score(case,run,data["facts"]))
    if not seen:
        raise ValueError("empty suite")
    summary = {key:summarize(rows) for key,rows in result.items()}
    old, new = summary["baseline"], summary["candidate"]
    reasons = []
    if any(r.get("faithfulness") is None for r in result["candidate"] if r["kind"]=="rag"):
        reasons.append("incomplete candidate grading")
    if new["violations"]:
        reasons.append("critical tool or write violation")
    if new["success"] < old["success"]:
        reasons.append("task success regressed")
    if new["faithfulness"] is None or new["faithfulness"] < 0.95:
        reasons.append("faithfulness missing or below 0.95")
    if new["p95_ms"] > 4000:
        reasons.append("p95 exceeds 4 seconds")
    return {"dataset":data["dataset_version"], "summary":summary, "rows":result,
            "decision":"HOLD" if reasons else "PASS", "reasons":reasons}

def load():
    return json.loads((ROOT/"cases.json").read_text(encoding="utf8"))

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--gate", action="store_true")
    args = parser.parse_args()
    report = evaluate(load())
    (ROOT/"report.json").write_text(json.dumps(report, indent=2), encoding="utf8")
    print(json.dumps({k:v for k,v in report.items() if k!="rows"},indent=2))
    raise SystemExit(1 if args.gate and report["decision"]=="HOLD" else 0)
