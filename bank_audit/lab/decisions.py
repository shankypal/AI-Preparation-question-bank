"""Synthetic decision experiments. The fixtures exercise logic, not real model quality."""
from statistics import mean
from math import ceil

def decision():
    # Loss if the customer is not reviewed vs an always incurred review fee.
    p = 0.03
    expected = 100 * p
    variance = 100**2 * p * (1-p)
    assert expected > 2
    print("1.1 expected loss, variance, review fee",expected,round(variance,2),2)
    # Two actions in a finite horizon. Assume confirmed interventions clear future risk.
    now = {"wait":0, "review":-2}
    next_value = {"wait":-expected, "review":0}
    total = {a:now[a]+.9*next_value[a] for a in now}
    print("1.4 myopic",max(now,key=now.get),"two periods",max(total,key=total.get))

def invoice_router():
    # confidence, predicted cents, expected cents, source verified
    models={"small":[(.92,100,100,True),(.87,220,200,False),(.55,300,300,True)],
            "large":[(.98,100,100,True),(.91,200,200,True),(.70,310,300,False)]}
    for name,rows in models.items():
        for t in (.5,.8,.9):
            eligible=[r for r in rows if r[0]>=t]
            accepted=[r for r in eligible if r[3]]
            assert all(r[1]==r[2] for r in accepted)
            print("2.5",name,t,"eligible, wrong, verified, abstained",
                  len(eligible),sum(r[1]!=r[2] for r in eligible),len(accepted),len(rows)-len(accepted))

def prompts():
    # Illustrative labeled outcomes for four identical tasks per cell.
    data={("random",128):[0,0,1,0],("random",256):[0,1,1,0],
          ("relevant",128):[1,1,1,0],("relevant",256):[1,1,1,1]}
    gain = [mean(data["relevant",n])-mean(data["random",n]) for n in (128,256)]
    print("4.4 relevance lifts and interaction",gain,gain[1]-gain[0])
    assert gain==[.5,.5]

def migration():
    # Same size, different embedding geometry. Never mix encoder/index pairs.
    v1={"contract":(1,0),"delivery":(0,1)}
    v2={"contract":(0,1),"delivery":(1,0)}
    def query(q,docs):
        return max(docs,key=lambda d:sum(a*b for a,b in zip(q,docs[d])))
    assert query((0,1),v1)=="delivery"
    assert query((0,1),v2)=="contract"
    manifests={"r1":("prompt1",v1,(1,0)),"r2":("prompt2",v2,(0,1))}
    pointer="r1"
    for change in ("r2","r1"):
        pointer=change
        prompt,docs,vec=manifests[pointer]
        assert query(vec,docs)=="contract"
        print("6.5 / 10.3",pointer,prompt,"correct")

def load():
    # Capacity model with one-second buckets, not a hardware measurement.
    pending=0
    for rate in (20,200,200,20,20):
        arrivals=pending+rate
        served=min(arrivals,60)
        deferred=min(arrivals-served,60)
        rejected=arrivals-served-deferred
        pending=deferred
        print("16.5 offered, served, deferred, shed",rate,served,pending,rejected)
        assert pending<=60
    assert pending==0
    assert ceil(14/2)*3==21

def incident():
    for version,success,lat in (("before",90,[1]*90+[3]*10),("after",45,[.8]*90+[4.8]*10)):
        times=sorted(lat)
        print("17.5",version,"mean, p50, p95, cost/success",
              round(mean(times),2),times[49],times[94],9/success)
        assert abs(mean(times)-1.2)<1e-8

if __name__=="__main__":
    for run in (decision,invoice_router,prompts,migration,load,incident):run()
