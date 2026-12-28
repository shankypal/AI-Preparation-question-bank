from phoenix.otel import register

provider = register(project_name="interview", auto_instrument=False)
tracer = provider.get_tracer("demo")
with tracer.start_as_current_span("search") as span:
    span.set_attribute("openinference.span.kind", "RETRIEVER")
    span.set_attribute("demo.hit_count", 2)
provider.force_flush()
