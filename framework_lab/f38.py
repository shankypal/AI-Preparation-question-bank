def call_api(prompt, options, context):
    label = "billing" if "invoice" in prompt.casefold() else "general"
    return {"output":label}

if __name__ == "__main__":
    assert call_api("Invoice issue", {}, {})["output"] == "billing"
    print(call_api("Invoice issue", {}, {}))
