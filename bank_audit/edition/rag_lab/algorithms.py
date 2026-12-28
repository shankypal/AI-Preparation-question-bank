"""Small reference algorithms. Pass only authorized, snapshot-consistent inputs."""
from math import log2, sqrt
from collections import deque


def compare(a,b):
    if len(a) != len(b):
        raise ValueError("incompatible dimensions")
    dot = sum(x*y for x,y in zip(a,b))
    norm = sqrt(sum(x*x for x in a))*sqrt(sum(y*y for y in b))
    if norm == 0:
        raise ValueError("undefined cosine")
    return {"dot":dot, "cosine":dot/norm,
            "l2":sqrt(sum((x-y)**2 for x,y in zip(a,b)))}


def expand(hits, parents, tenant, group):
    seen, result = set(), []
    for hit in hits:
        if (hit["tenant"], hit["group"]) != (tenant,group):
            raise PermissionError("child out of scope")
        key = (tenant, group, hit["doc"], hit["revision"], hit["parent"])
        if key not in parents:
            raise LookupError("no visible matching parent")
        if key not in seen:
            seen.add(key)
            result.append(parents[key])
    return result


def paths(start, visible_edges, max_hops=2, max_edges=50):
    # One shortest provenance path per node in a prefiltered graph.
    queue = deque([(start,[])])
    seen = {start}
    examined = 0
    while queue:
        node, path = queue.popleft()
        if len(path) >= max_hops:
            continue
        for target, source in visible_edges.get(node, []):
            if examined >= max_edges:
                raise RuntimeError("graph search incomplete")
            examined += 1
            if target in seen:
                continue
            seen.add(target)
            trail = path + [(node,target,source)]
            yield target, trail
            queue.append((target,trail))


def ranking_metrics(ids, relevance, k):
    # Nonnegative graded judgments. Duplicate results consume slots.
    if k < 1 or any(g < 0 for g in relevance.values()):
        raise ValueError("invalid cutoff or grade")
    seen, gains, positions = set(), [], []
    for i, key in enumerate(ids[:k],1):
        grade = 0 if key in seen else relevance.get(key,0)
        seen.add(key)
        gains.append(grade)
        if grade > 0:
            positions.append(i)
    def dcg(seq):
        return sum((2**g-1)/log2(i+1) for i,g in enumerate(seq,1))
    ideal = dcg(sorted(relevance.values(),reverse=True)[:k])
    positives = sum(g>0 for g in relevance.values())
    return dict(precision=len(positions)/k,
                recall=len(positions)/positives if positives else None,
                rr=1/positions[0] if positions else 0,
                ndcg=dcg(gains)/ideal if ideal else None)


def ann_recall(matrix, query, candidates, k):
    import numpy as np
    # Row IDs are integer offsets into the same eligible matrix.
    matrix = np.asarray(matrix, dtype=float)
    query = np.asarray(query, dtype=float)
    if matrix.ndim != 2 or query.shape != (matrix.shape[1],) or not 1 <= k <= len(matrix):
        raise ValueError("invalid shapes or k")
    lengths = np.linalg.norm(matrix, axis=1)
    norm = np.linalg.norm(query)
    if not norm or np.any(lengths == 0):
        raise ValueError("undefined cosine")
    exact = np.argsort(-(matrix @ query / (lengths*norm)),kind="stable")[:k]
    return len(set(exact).intersection(candidates[:k]))/k


if __name__ == "__main__":
    assert compare([1,0],[2,2])["dot"] == 2
    child = dict(tenant="a",group="g",doc="x",revision="1",parent="p")
    assert expand([child,child],{("a","g","x","1","p"):"rule"},"a","g") == ["rule"]
    try:
        expand([child],{},"b","g")
    except PermissionError:
        pass
    else:
        raise AssertionError("tenant violation")
    assert list(paths("A",{"A":[("B","1")],"B":[("A","2"),("C","3")]}))[-1][0]=="C"
    m = ranking_metrics(["x","a","a","b"],{"a":1,"b":2,"c":1,"d":1},5)
    assert m["recall"] == .5 and m["rr"] == .5 and m["precision"] == .4
    assert ranking_metrics(["a"],{"a":1},1)["ndcg"] == 1
    assert ann_recall([[1,0],[0,1],[-1,0]],[1,0],[0,2],2) == .5
    print("Five algorithm exercises passed.")

