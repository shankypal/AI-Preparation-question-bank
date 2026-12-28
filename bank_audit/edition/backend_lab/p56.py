def gate(rows, required, minimum, tolerance):
    if not required or minimum<1 or not 0<=tolerance<=1:
        raise ValueError("configuration")
    groups = {key:[0,0] for key in required}
    for key, before, after in rows:
        if type(before) is not bool or type(after) is not bool:
            raise ValueError("labels")
        if key in groups:
            groups[key][0] += 1
            groups[key][1] += int(after)-int(before)
    if any(n>=minimum and delta/n < -tolerance for n,delta in groups.values()):
        return "STOP"
    return "HOLD" if any(n<minimum for n,_ in groups.values()) else "REVIEW"

sample = [("main",False,True)]*4 + [("small",True,False)]
print(gate(sample,["main","small"],1,.1))
