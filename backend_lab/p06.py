from graphlib import TopologicalSorter

def schedule(graph: dict[str, list[str]]) -> list[str]:
    unknown = {x for deps in graph.values() for x in deps} - graph.keys()
    if unknown:
        raise ValueError(sorted(unknown))
    return list(TopologicalSorter(graph).static_order())

print(schedule({"fetch": [], "extract": ["fetch"], "verify": ["extract"]}))
