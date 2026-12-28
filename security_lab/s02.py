def summarize_job(document):
    return {"task":"summarize", "body":document["text"], "tools":()}

job = summarize_job({"text":"Supplier note", "tools":["send_mail"]})
assert job["body"] == "Supplier note"
assert job["tools"] == ()
