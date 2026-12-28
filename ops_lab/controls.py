"""Illustrative application controls. Single-process only."""
from dataclasses import dataclass
from threading import Lock
import random
import time

class Bucket:
    def __init__(self, capacity, rate, clock=time.monotonic):
        if capacity<=0 or rate<=0:
            raise ValueError("positive capacity and refill rate required")
        self.cap=capacity
        self.rate=rate
        self.tokens=capacity
        self.clock=clock
        self.last=clock()
        self.lock=Lock()

    def take(self, cost):
        if not 0 < cost <= self.cap:
            return False
        with self.lock:
            now=self.clock()
            self.tokens=min(self.cap,self.tokens+(now-self.last)*self.rate)
            self.last=now
            if self.tokens < cost:
                return False
            self.tokens-=cost
            return True

def retry_read(call, budget, attempts=3, clock=time.monotonic,
               sleep=time.sleep, jitter=random.uniform):
    """Only for repeatable reads. Client must enforce its remaining timeout."""
    end=clock()+budget
    for i in range(attempts):
        left=end-clock()
        if left<=0:
            break
        try:
            result=call(left)
        except (TimeoutError,ConnectionError):
            if i==attempts-1:
                raise
            delay=jitter(0,min(2.,.1*2**i))
            if clock()+delay>=end:
                break
            sleep(delay)
        else:
            if clock()<=end:
                return result
            break
    raise TimeoutError("deadline or attempt budget exhausted")

@dataclass(frozen=True)
class Scope:
    tenant: str
    principal: str
    grant_revision: int
    release: str
    index_revision: str

class LocalCache:
    def __init__(self):
        self.data={}

    def read(self, scope, question, authorize, load):
        # Only for non-sensitive demo values, scope from authenticated host.
        if not authorize(scope):
            raise PermissionError("revoked")
        key=(scope,question)
        if key not in self.data:
            self.data[key]=load()
        return self.data[key]

def reconcile(ledger,operation,payload,submit,lookup):
    """Caller owns persistent intent. Downstream receipt lookup uses the same key."""
    if operation in ledger:
        previous=ledger[operation]
        if previous["payload"]!=payload:
            raise ValueError("operation conflict")
        if previous["status"]=="confirmed":
            return previous
        receipt=lookup(operation)
    else:
        ledger[operation]={"payload":payload,"status":"pending"}
        try:
            receipt=submit(operation,payload)
        except TimeoutError:
            receipt=lookup(operation)
    if receipt is not None:
        ledger[operation]={"payload":payload,"status":"confirmed","receipt":receipt}
    return ledger[operation]

