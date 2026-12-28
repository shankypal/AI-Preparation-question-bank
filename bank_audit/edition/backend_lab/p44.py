ledger, receipts = {}, {}

def service(op, amount, lose):
    if op in receipts:
        if receipts[op] != amount:
            raise ValueError("payload conflict")
        return "confirmed"
    receipts[op] = amount
    if lose:
        raise TimeoutError
    return "confirmed"

def execute(op, amount, lose=False):
    prior, status = ledger.setdefault(op,(amount,"pending"))
    if prior != amount:
        raise ValueError("changed action")
    if status=="pending":
        status = service(op, amount, lose)
        ledger[op] = amount, status
    return status

try:
    execute("op1",20,True)
except TimeoutError:
    assert ledger["op1"][1]=="pending"
print(execute("op1",20),len(receipts))
