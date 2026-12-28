def route(task, evidence_complete):
    if task == "public_faq" and evidence_complete is True:
        return "draft"
    return "human_review"

assert route("public_faq", True) == "draft"
assert route("eligibility", True) == "human_review"
assert route("unknown", False) == "human_review"
