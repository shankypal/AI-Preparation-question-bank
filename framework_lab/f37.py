import mlflow

@mlflow.trace
def retrieve(query: str):
    return ["policy-1"] if "return" in query else []

mlflow.set_experiment("retrieval-interview")
with mlflow.start_run():
    mlflow.log_params({"index":"v3","prompt":"v2"})
    ids = retrieve("return policy")
    mlflow.log_metric("hit_at_1", float(ids[:1] == ["policy-1"]))
    print(ids)
