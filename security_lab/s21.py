def safe_error(exc):
    return {"event":"provider_failure",
            "reason":"timeout" if isinstance(exc, TimeoutError) else "unavailable"}

assert safe_error(TimeoutError("private"))["reason"] == "timeout"
assert "private" not in str(safe_error(ValueError("private")))
