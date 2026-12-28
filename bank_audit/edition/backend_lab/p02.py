def allocate(total: int, weights: list[int]) -> list[int]:
    scale = sum(weights)
    if total < 0 or scale <= 0 or any(w < 0 for w in weights):
        raise ValueError("invalid budget")
    parts = [divmod(total*w, scale) for w in weights]
    out = [q for q, _ in parts]
    order = sorted(range(len(parts)), key=lambda i: -parts[i][1])
    for i in order[:total-sum(out)]:
        out[i] += 1
    return out

print(allocate(10, [1, 1, 2]))
