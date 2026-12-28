"""Offline demonstration. Local SQLite simulates a separate idempotent credit service."""
from __future__ import annotations
import sqlite3
from contextlib import closing
from typing import TypedDict, Literal
from dataclasses import dataclass
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.types import Command, interrupt
from pydantic import BaseModel, ConfigDict, Field


class Proposal(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True, frozen=True)
    op: str = Field(min_length=1, max_length=60)
    tenant: str
    order: str
    cents: int = Field(gt=0, le=5000)
    currency: Literal["USD"]
    revision: int = Field(gt=0)
    expires: int


@dataclass(frozen=True)
class Reviewer:
    # Constructed by trusted application code after authentication.
    subject: str
    tenant: str
    can_approve: bool


class State(TypedDict, total=False):
    proposal: dict
    evidence: str
    eligible: bool
    approved: bool
    reviewer: str
    status: str
    receipt: str


class CreditService:
    def __init__(self, path):
        self.path = path
        with closing(sqlite3.connect(path)) as db, db:
            db.executescript("""
            CREATE TABLE IF NOT EXISTS orders(
             tenant TEXT, ref TEXT, revision INTEGER, remaining INTEGER,
             PRIMARY KEY(tenant,ref));
            INSERT OR IGNORE INTO orders VALUES ('north','A17',1,4200);
            CREATE TABLE IF NOT EXISTS credits(
             op TEXT PRIMARY KEY, payload TEXT NOT NULL, reviewer TEXT NOT NULL);
            """)

    def order(self, p):
        with closing(sqlite3.connect(self.path)) as db:
            return db.execute("SELECT revision,remaining FROM orders WHERE tenant=? AND ref=?",
                              (p.tenant,p.order)).fetchone()

    def apply(self, p, reviewer, now):
        # Trusted executor only. Real service must independently verify the grant.
        payload = p.model_dump_json()
        with closing(sqlite3.connect(self.path, timeout=5)) as db, db:
            db.execute("BEGIN IMMEDIATE")
            row = db.execute("SELECT payload FROM credits WHERE op=?", (p.op,)).fetchone()
            if row:
                if row[0] != payload:
                    raise ValueError("operation key reused with different proposal")
                return p.op
            if now >= p.expires:
                raise PermissionError("expired")
            changed = db.execute("""UPDATE orders SET remaining=remaining-?, revision=revision+1
                WHERE tenant=? AND ref=? AND revision=? AND remaining>=?""",
                (p.cents,p.tenant,p.order,p.revision,p.cents))
            if changed.rowcount != 1:
                raise PermissionError("order changed or unavailable")
            db.execute("INSERT INTO credits VALUES (?,?,?)", (p.op,payload,reviewer))
            return p.op


def build(service, clock, reviewers, crash_once=False):
    # Parallel workers write distinct keys. Join requires both.
    def lookup(s):
        p = Proposal.model_validate(s["proposal"])
        row = service.order(p)
        return {"evidence":"current" if row and row[0]==p.revision and row[1]>=p.cents
                else "unavailable"}

    def policy(s):
        p = Proposal.model_validate(s["proposal"])
        return {"eligible":p.tenant=="north" and clock()<p.expires}

    def join(s):
        ok = s["evidence"]=="current" and s["eligible"]
        return {"status":"pending" if ok else "blocked"}

    def review(s):
        p = Proposal.model_validate(s["proposal"])
        # No irreversible work before interrupt. The node starts again on resume.
        decision = interrupt({"approval_required":p.model_dump()})
        reviewer = reviewers.get(decision["subject"])
        ok = bool(reviewer and reviewer.can_approve and reviewer.tenant==p.tenant
                  and decision["approve"] is True and decision["seen"]==p.model_dump_json()
                  and clock()<p.expires)
        return {"approved":ok, "reviewer":decision["subject"],
                "status":"approved" if ok else "rejected"}

    def execute(s):
        nonlocal crash_once
        p = Proposal.model_validate(s["proposal"])
        principal = reviewers.get(s["reviewer"])
        if not (s["approved"] and principal and principal.tenant==p.tenant
                and principal.can_approve):
            return {"status":"blocked"}
        try:
            receipt = service.apply(p,principal.subject,clock())
        except PermissionError:
            return {"status":"reconcile"}
        if crash_once:
            crash_once=False
            raise RuntimeError("simulated lost response after commit")
        return {"receipt":receipt, "status":"confirmed"}

    g = StateGraph(State)
    for name, fn in [("lookup",lookup),("policy",policy),("join",join),
                     ("review",review),("execute",execute)]:
        g.add_node(name,fn)
    g.add_edge(START,"lookup")
    g.add_edge(START,"policy")
    g.add_edge(["lookup","policy"],"join")
    g.add_conditional_edges("join",lambda s:"review" if s["status"]=="pending" else END)
    g.add_conditional_edges("review",lambda s:"execute" if s["approved"] else END)
    g.add_edge("execute",END)
    return g.compile(checkpointer=InMemorySaver())


def begin(graph, config, proposal):
    # Do not accept client-supplied state or reuse a thread for a new operation.
    if graph.get_state(config).values:
        raise ValueError("thread already in use")
    return graph.invoke({"proposal":proposal.model_dump()},config)


def decide(graph, config, principal, seen, approve):
    # Demo host supplies the authenticated principal, never the model.
    value = dict(subject=principal.subject,seen=seen.model_dump_json(),approve=approve)
    return graph.invoke(Command(resume=value),config)


def example():
    return Proposal(op="credit-1",tenant="north",order="A17",cents=1200,
                    currency="USD",revision=1,expires=200)


if __name__=="__main__":
    from tempfile import TemporaryDirectory
    from pathlib import Path
    with TemporaryDirectory() as folder:
        p = example()
        svc = CreditService(Path(folder)/"credits.db")
        user = Reviewer("r1","north",True)
        cfg = {"configurable":{"thread_id":"demo-1"}}
        agent = build(svc,lambda:100,{"r1":user},crash_once=True)
        begin(agent,cfg,p)
        print("Awaiting review:",agent.get_state(cfg).next)
        try:
            decide(agent,cfg,user,p,True)
        except RuntimeError as err:
            if "simulated lost response" not in str(err):
                raise
            print(err)
        result = agent.invoke(None,cfg)
        print(result["status"], result["receipt"], "remaining cents:",svc.order(p)[1])

