"""Export synthetic fixture telemetry. This is a replay, not a live model benchmark."""
from time import sleep
from prometheus_client import Counter, Histogram, Summary, start_http_server
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import SimpleSpanProcessor
from opentelemetry.sdk.trace.export.in_memory_span_exporter import InMemorySpanExporter
from evaluate import load, evaluate

def build():
    provider = TracerProvider()
    memory = InMemorySpanExporter()
    provider.add_span_processor(SimpleSpanProcessor(memory))
    return provider.get_tracer("evaluation-lab"), memory

requests = Counter("eval_requests","Completed logical tasks",["release"])
success = Counter("eval_success","Successful tasks",["release"])
violations = Counter("eval_violations","Tasks with forbidden or excess actions",["release"])
spend = Counter("eval_spend_usd","Simulated dollars",["release"])
latency = Histogram("eval_duration_seconds","Simulated end-to-end time",["release"],
                    buckets=(0.25,0.5,0.75,1,1.25,1.5,1.8,2,2.5,3,3.8,4,6))
faith = Summary("eval_faithfulness","Supported claim fraction per scored RAG answer",["release"])

def emit(tracer, row):
    key = row["release"]
    with tracer.start_as_current_span("evaluation.replay") as span:
        span.set_attributes({"app.release":key,"app.kind":row["kind"],
                             "app.success":row["success"],"app.violation":row["violation"],
                             "app.fixture_latency_ms":row["latency_ms"]})
        with tracer.start_as_current_span("evaluation.record"):
            requests.labels(key).inc()
            success.labels(key).inc(int(row["success"]))
            violations.labels(key).inc(int(row["violation"]))
            spend.labels(key).inc(row["cost_usd"])
            latency.labels(key).observe(row["latency_ms"]/1000)
            if row.get("faithfulness") is not None:
                faith.labels(key).observe(row["faithfulness"])

if __name__ == "__main__":
    import sys
    tracer, memory = build()
    rows = evaluate(load())["rows"]
    if "--test" not in sys.argv:
        start_http_server(9108, addr="0.0.0.0" if "--container" in sys.argv else "127.0.0.1")
    while True:
        for batch in rows.values():
            for row in batch:
                emit(tracer, row)
        spans = memory.get_finished_spans()
        if "--test" in sys.argv:
            from prometheus_client import generate_latest
            assert len(spans) == 2*sum(map(len,rows.values()))
            assert sum(s.parent is not None for s in spans) == len(spans)//2
            assert b'eval_violations_total{release="candidate"} 1.0' in generate_latest()
            print("Nested spans and Prometheus series passed")
            break
        memory.clear()
        sleep(5)
