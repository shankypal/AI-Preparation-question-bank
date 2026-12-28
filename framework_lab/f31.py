from langsmith import traceable

@traceable(run_type="retriever")
def retrieve(query: str):
    return [{"page_content":"Return within 30 days", "metadata":{"id":"p1"}}]

@traceable
def respond(query: str):
    return retrieve(query)[0]["page_content"]

print(respond("Return policy?"))
