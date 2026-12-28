"""Standard-library decision exercises. Run with python operations.py."""
from collections import Counter
from contextlib import closing
from random import Random
import re
import sqlite3
import json
import unicodedata

def invoice():
    pages=[("row","Total: USD 10.25",1025),("column","Total\nUSD 9.50",950),
           ("scan","Total USD ?.??",1100),("row","Total: USD 1.01",101)]
    for layout in ("row","column","scan"):
        total=correct=accepted=0
        for kind,page,expected in pages:
            if kind!=layout:continue
            total+=1
            m=re.search(r"Total:?\s+USD\s+(\d+)\.(\d{2})\b",page)
            if not m: continue
            cents=100*int(m[1])+int(m[2])
            span=m.span()
            assert page[slice(*span)]==m[0]
            accepted+=1
            correct+=int(cents==expected)
        print(layout,"correct / accepted / total",correct,accepted,total)

def reporting():
    # Only trusted report IDs select SQL. User text never becomes a SQL fragment.
    with closing(sqlite3.connect(":memory:")) as db:
        db.executescript("""
        CREATE TABLE orders(org TEXT, id INT, cents INT, PRIMARY KEY(org,id));
        CREATE TABLE lines(org TEXT, order_id INT, sku TEXT);
        INSERT INTO orders VALUES ('a',1,700),('a',2,700),('b',1,900);
        INSERT INTO lines VALUES ('a',1,'X'),('a',1,'Y'),('a',2,'X'),('b',1,'Z');
        PRAGMA query_only=ON;
        """)
        wrong=db.execute("SELECT sum(cents) FROM orders o JOIN lines l ON o.org=l.org AND o.id=l.order_id WHERE o.org=?",("a",)).fetchone()[0]
        reports={"revenue":"""SELECT sum(o.cents) FROM orders o WHERE o.org=?
             AND EXISTS(SELECT 1 FROM lines l WHERE l.org=o.org AND l.order_id=o.id)
             LIMIT 1"""}
        def run(report,verified_org):
            if report not in reports or not verified_org:raise PermissionError
            # Illustrative instruction budget. A real warehouse also needs a time limit.
            db.set_progress_handler(lambda:1,100000)
            return db.execute(reports[report],(verified_org,)).fetchone()[0]
        assert wrong==2100 and run("revenue","a")==1400 and run("revenue","b")==900
        try:run("unapproved","a")
        except PermissionError:pass
        else:raise AssertionError
        print("wrong join",wrong,"verified cents",run("revenue","a"))

def feature():
    rows=[(1,2,100),(3,7,120),(6,6,200)]
    eligible=lambda t:max(r for r in rows if r[0]<=t and r[1]<=t)[2]
    assert eligible(4)==100
    print("at time 4, event-time-only would give 120, actually available",eligible(4))

def metrics():
    ref="payment is allowed".split()
    pred="payment is not allowed".split()
    hits=sum((Counter(pred)&Counter(ref)).values())
    print("ROUGE-1 recall",hits/len(ref),"F1",2*hits/(len(ref)+len(pred)),"polarity mismatch")
    # A unit is one independent synthetic account. Each pair stays together.
    changes=[1,0,-1,1,0,0,-1,0,1,0,0,0]
    rng=Random(41)
    stats=sorted(sum(rng.choices(changes,k=len(changes)))/len(changes) for _ in range(5000))
    print("paired mean + 95% percentile interval",round(sum(changes)/len(changes),3),
          round(stats[124],3),round(stats[4874],3))
    assert stats[124]<=0<=stats[4874]

def adapters():
    def assemble(events):
        buffers,closed={},{}
        for key,kind,payload in events:
            if key in closed:raise ValueError("late event")
            if kind=="delta":buffers[key]=buffers.get(key,"")+payload
            elif kind=="snapshot":buffers[key]=payload
            elif kind=="finish":
                if key not in buffers:raise ValueError("no arguments")
                obj=json.loads(buffers.pop(key))
                if type(obj)!=dict or set(obj)!={"id"} or type(obj["id"])!=int:
                    raise ValueError("schema")
                closed[key]=obj
            else:raise ValueError("unknown")
        if buffers:raise ValueError("incomplete")
        return closed
    old=[("a","delta",'{"id":'),("b","delta",'{"id":2}'),("a","delta","1}"),
         ("b","finish",""),("a","finish","")]
    new=[("a","snapshot",'{"id":1}'),("b","snapshot",'{"id":2}'),
         ("a","finish",""),("b","finish","")]
    assert assemble(old)==assemble(new)
    for bad in (old[:-1],new+new[:1]):
        try:assemble(bad)
        except ValueError:pass
        else:raise AssertionError
    print("adapter parity passed, missing and duplicate events rejected")

def reconnect():
    # Application policy fixture, not a wire implementation.
    state={"task":"T","owner":"A","state":"cancel_requested","artifacts":set()}
    def update(task,owner,final,artifact):
        if (task,owner)!=(state["task"],state["owner"]):raise PermissionError
        if state["state"] in ("completed","canceled") and state["state"]!=final:
            raise ValueError("reconcile conflicting terminal states")
        state["state"]=final
        if final=="completed":state["artifacts"].add(artifact)
    for _ in range(2):update("T","A","completed","artifact-1")
    assert state["artifacts"]=={"artifact-1"}
    try:update("T","B","completed","artifact-2")
    except PermissionError:pass
    else:raise AssertionError
    print("late completion reconciled once, cross-tenant update denied")

def offsets():
    raw="Cafe\u0301 tea"
    norm=unicodedata.normalize("NFC",raw)
    assert raw.index("tea")==6 and norm.index("tea")==5
    print("source character offset",raw.index("tea"),"NFC offset",norm.index("tea"))

if __name__=="__main__":
    for f in (invoice,reporting,feature,metrics,adapters,reconnect,offsets):f()
