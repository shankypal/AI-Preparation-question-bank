def telemetry(event):
    code = event.get("code")
    ms = event.get("ms")
    if code not in ("ok","blocked") or type(ms) is not int or not 0 <= ms <= 60000:
        raise ValueError("invalid event")
    return {"code":code, "ms":ms}

assert telemetry({"code":"ok","ms":12,"notes":"private"}) == {"code":"ok","ms":12}
