"""Offline supervisor simulation. Synthetic observations, scripted decision policies."""
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
from time import monotonic


@dataclass(frozen=True)
class Job:
    role: str
    required: bool
    calls: int


def specialist(job, read, deadline, trace):
    # Each policy chooses its next permitted lookup from its observations.
    allowed = {"terms":{"policy","exception"}, "history":{"orders"}, "survey":{"feedback"}}
    key = {"terms":"policy", "history":"orders", "survey":"feedback"}[job.role]
    evidence = {}
    for _ in range(job.calls):
        if key not in allowed[job.role] or key in evidence:
            return "blocked", evidence
        remaining = deadline - monotonic()
        if remaining <= 0:
            raise TimeoutError
        trace.append((job.role,key))
        value = read(job.role,key,remaining)
        if monotonic() >= deadline:
            raise TimeoutError
        if value is None:
            return "missing", evidence
        evidence[key]=value
        if key=="policy" and value=="exception applies":
            key="exception"
        else:
            return "done", evidence
    return "limit", evidence


def supervise(read, total_calls=4, timeout=.5, parallel=2):
    if parallel < 1 or timeout <= 0 or total_calls < 0:
        raise ValueError("invalid capacity")
    jobs=[Job("terms",True,2),Job("history",True,1),Job("survey",False,1)]
    trace=[]
    deadline=monotonic()+timeout
    def bounded(job):
        try:
            end = deadline if job.required else deadline-timeout*.5
            return specialist(job,read,end,trace)
        except TimeoutError:
            return "timeout",{}
        except ConnectionError:
            return "unavailable",{}
    tasks={}
    results={}
    with ThreadPoolExecutor(max_workers=parallel) as group:
        for job in jobs:
            if job.calls <= total_calls:
                total_calls-=job.calls
                tasks[job.role]=group.submit(bounded,job)
            else:
                results[job.role]=("budget",{})
    results.update({k:v.result() for k,v in tasks.items()})
    complete=all(results[j.role][0]=="done" for j in jobs if j.required)
    return {"status":"ready" if complete else "review",
            "workers":results,"calls":len(trace),"trace":trace}


def fixture(role,key,remaining):
    return {"policy":"exception applies","exception":"retain receipt",
            "orders":"order verified","feedback":"positive"}[key]


def checks():
    result=supervise(fixture)
    assert result["status"]=="ready" and result["calls"]==4
    assert (supervise(fixture,3))["workers"]["survey"][0]=="budget"
    assert (supervise(fixture,2))["status"]=="review"
    def offline(role,key,remaining):
        if role=="history":
            raise ConnectionError
        return fixture(role,key,remaining)
    assert (supervise(offline))["status"]=="review"
    def slow(role,key,remaining):
        if role=="survey":
            if remaining < 1:
                raise TimeoutError("fixture needs one second")
        return fixture(role,key,remaining)
    result=supervise(slow,timeout=.2)
    assert result["status"]=="ready" and result["workers"]["survey"][0]=="timeout"
    print("Five supervision scenarios passed.",result)


if __name__=="__main__":
    checks()

