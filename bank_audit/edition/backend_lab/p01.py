def counts(labels: list[str]) -> dict[str, int]:
    result = {}
    for label in labels:
        key = label.strip().casefold()
        if key:
            result[key] = result.get(key, 0) + 1
    return result

print(counts([" AI ", "ai", "", "RAG"]))
