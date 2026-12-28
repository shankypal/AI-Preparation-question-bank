from langfuse import get_client
client = get_client()
with client.start_as_current_observation(as_type="span", name="answer") as root:
    with client.start_as_current_observation(as_type="span", name="lookup") as child:
        child.update(output={"document_ids":["policy-1"]})
    root.update(output={"supported":True})
client.flush()
