def build(required, candidates, total, reserve, count):
    limit = total-reserve
    if reserve < 0 or count(required)>limit:
        raise ValueError("mandatory overflow")
    prompt = required
    for passage in candidates:
        trial = prompt+" "+passage
        if count(trial) <= limit:
            prompt = trial
    return prompt

print(build("policy question",["many extra words here","short fact"],
            7,2,lambda text:len(text.split())))
