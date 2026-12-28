"""Python 3.10+ • dependencies: pydantic>=2,<3 and langchain-core
Run python Prompt-Labs.py with assertions enabled. No credentials needed.
"""
if not __debug__:
    raise RuntimeError("Please run with assertions enabled")

# 5.6 Render a ticket without letting its text define template variables.
from langchain_core.prompts import ChatPromptTemplate

template = ChatPromptTemplate.from_messages([
    ("system", "Classify as billing, delivery or review. Use one label."),
    ("human", "Ticket data: {ticket}")
])
messages = template.format_messages(ticket="Order {ref} is late")
assert [m.type for m in messages] == ["system", "human"]
assert messages[1].content == "Ticket data: Order {ref} is late"


# 8.7 Stop a read-only tool loop on duplicate requests or budget exhaustion.
def run(steps, permitted_records, limit=3):
    seen, observations = set(), []
    for i, (action, key) in enumerate(steps):
        if i >= limit:
            return "budget", observations
        if action == "finish":
            return "finished", observations
        if action != "lookup" or key not in permitted_records:
            return "denied", observations
        if key in seen:
            return "repeat", observations
        seen.add(key)
        observations.append(permitted_records[key])
    return "incomplete", observations

read = ("lookup", "T1")
assert run([read, read], {"T1":"open"}) == ("repeat", ["open"])
assert run([read], {})[0] == "denied"
assert run([read], {"T1":"open"}, 0)[0] == "budget"


# 10.6 Vote on normalized labels and abstain without a strict majority.
from collections import Counter

def vote(outputs):
    labels = [x.strip().casefold() for x in outputs]
    counts = Counter(x for x in labels if x in {"yes", "no"})
    if counts:
        label, n = counts.most_common(1)[0]
        if 2 * n > len(outputs):
            return label
    return "review"

assert vote([" YES ", "yes", "No"]) == "yes"
assert vote(["yes", "no"]) == vote(["yes", "?", "?"]) == "review"


# 14.7 Enforce evidence for every affirmative extraction using Pydantic.
from typing import Literal
from pydantic import BaseModel, ConfigDict, ValidationError, model_validator

class Finding(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)
    status: Literal["found", "unknown"]
    value: str | None
    source: str | None

    @model_validator(mode="after")
    def consistent(self):
        if self.status == "found":
            if not all(x and x.strip() for x in (self.value, self.source)):
                raise ValueError("value and evidence required")
        elif self.value is not None or self.source is not None:
            raise ValueError("unknown must have null fields")
        return self

assert Finding(status="found", value="June", source="p2").source == "p2"
for bad in [("found", "June", None), ("unknown", "June", None)]:
    try:
        Finding(status=bad[0], value=bad[1], source=bad[2])
    except ValidationError:
        continue
    raise AssertionError("invalid record accepted")


# 15.6 Serialize a document as XML and reject duplicate keys in JSON.
import json
import xml.etree.ElementTree as ET

def envelope(text):
    root = ET.Element("record")
    ET.SubElement(root, "body").text = text
    return ET.tostring(root, encoding="unicode")

def unique_object(pairs):
    obj = dict(pairs)
    if len(obj) != len(pairs):
        raise ValueError("duplicate key")
    return obj

text = "A & B <example>"
assert ET.fromstring(envelope(text)).findtext("body") == text
try:
    json.loads('{"record":{"id":1,"id":2}}', object_pairs_hook=unique_object)
except ValueError:
    pass
else:
    raise AssertionError("duplicate key accepted")


# 19.6 Compare two saved prompt runs on matched cases with an abstention label.
def paired(rows):
    if not rows:
        raise ValueError("empty set")
    wins = losses = answered = 0
    for expected, old, new in rows:
        wins += (new == expected and old != expected)
        losses += (old == expected and new != expected)
        answered += new != "unknown"
    return wins, losses, (wins-losses)/len(rows), answered/len(rows)

cases = [("yes","no","yes"), ("no","no","unknown"),
         ("unknown","yes","unknown"), ("yes","yes","yes")]
assert paired(cases) == (2, 1, 0.25, 0.5)


# 21.7 Enforce a read-only policy independently of model output.
def execute(proposal, session_scope, records):
    if type(proposal) is not dict or set(proposal) != {"op","id"}:
        return "denied"
    rid = proposal["id"]
    if proposal["op"] != "read" or type(rid) is not str:
        return "denied"
    if rid not in session_scope:
        return "denied"
    return records.get(rid, "denied")

data = {"a":"ready", "b":"closed"}
assert execute({"op":"read","id":"a"}, {"a"}, data) == "ready"
assert execute({"op":"send","id":"a"}, {"a"}, data) == "denied"
assert execute({"op":"read","id":"b"}, {"a"}, data) == "denied"


# 24.6 Pack evidence while reserving room for mandatory inputs and generation.
def pack(window, fixed, reserve, ranked):
    left = window - fixed - reserve
    if min(window, fixed, reserve, left) < 0:
        raise ValueError("mandatory overflow")
    chosen = []
    for ref, cost in ranked:
        if cost < 0:
            raise ValueError("invalid cost")
        if ref not in chosen and cost <= left:
            chosen.append(ref)
            left -= cost
    return chosen, left

assert pack(20, 8, 5, [("A",4),("A",4),("B",5),("C",3)]) == (["A","C"],0)
try:
    pack(5, 4, 2, [])
except ValueError:
    pass
else:
    raise AssertionError("overflow ignored")


# 26.7 Combine lexical and semantic rankings using reciprocal rank fusion.
from collections import defaultdict

def fuse(rankings, k=60):
    if k <= 0:
        raise ValueError("positive constant required")
    scores = defaultdict(float)
    for ranking in rankings:
        for i, doc in enumerate(dict.fromkeys(ranking), 1):
            scores[doc] += 1 / (k+i)
    return sorted(scores, key=lambda d: (-scores[d], d))

assert fuse([["A","B"], ["C","B"]]) == ["B","A","C"]
assert fuse([["A","A"],["B"]]) == ["A","B"]


# 27.7 Inject only confirmed, scoped and unexpired language preferences.
def language(rows, tenant, subject, now):
    valid = [r for r in rows if r["tenant"] == tenant
             and r["subject"] == subject and r["confirmed"] is True
             and r["purpose"] == "support" and r["key"] == "language"
             and r["value"] in {"en", "fr", "hi"}
             and r["updated"] <= now < r["expires"]]
    return max(valid, key=lambda r:r["updated"])["value"] if valid else None

row = dict(tenant="A", subject="u1", confirmed=True, key="language",
           purpose="support", value="fr", updated=1, expires=10)
assert language([row], "A", "u1", 5) == "fr"
assert language([row], "B", "u1", 5) is None
assert language([row], "A", "u1", 10) is None


# 28.6 Create matched early, middle and late evidence fixtures.
def positions(fact, distractors):
    if len(distractors) < 2 or fact in distractors:
        raise ValueError("need distinct positions and one target")
    for i in (0, len(distractors)//2, len(distractors)):
        yield distractors[:i] + [fact] + distractors[i:]

trials = list(positions("P7: 14 days", ["P2: 30 days","P3: 60 days"]))
assert [t.index("P7: 14 days") for t in trials] == [0,1,2]
assert len({tuple(sorted(t)) for t in trials}) == 1


# 30.6 Block a release that improves accuracy but violates a critical gate.
def gate(m):
    checks = {"unauthorized": m["unauthorized"] == 0,
              "accuracy": m["accuracy"] >= .90,
              "coverage": m["coverage"] >= .80,
              "p95_ms": m["p95_ms"] <= 2000}
    return [name for name, passed in checks.items() if not passed]

base = dict(unauthorized=0, accuracy=.92, coverage=.82, p95_ms=1700)
assert gate(base) == []
assert gate(dict(base, accuracy=.98, unauthorized=1)) == ["unauthorized"]

print("All 12 labs passed.")
