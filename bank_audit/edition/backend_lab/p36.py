import time

def ask(call, budget, clock=time.monotonic, sleep=time.sleep):
    end = clock()+budget
    for attempt in range(3):
        left = end-clock()
        if left <= 0:
            break
        try:
            answer = call(left)
        except (ConnectionError, TimeoutError):
            delay = 0.1 * 2**attempt
            if attempt == 2 or clock()+delay >= end:
                raise
            sleep(delay)
        else:
            if clock() <= end:
                return answer
            break
    raise TimeoutError("deadline")

now = [0.]
calls = []
def provider(timeout):
    calls.append(timeout)
    if len(calls)==1:
        raise ConnectionError
    return "ok"

print(ask(provider,3,lambda:now[0],lambda d:now.__setitem__(0,now[0]+d)),len(calls))
