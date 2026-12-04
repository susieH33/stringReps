def deBruijnFromKmers(patterns: list[str]) -> list[list[str]]:
    """Return the de Bruijn graph of the k-mers as rows [source, destination] (BA3E).

    Each row contains one directed edge, with the source first.
    Row order does not matter. Preserve duplicate rows for parallel edges.
    """
    edgeGraph = {}

    for x in patterns:
       prefix = x[:-1]
       suffix = x[1:]
       if prefix in edgeGraph:
          edgeGraph[prefix] = edgeGraph[prefix]+","+suffix
       else:
          edgeGraph[prefix]=suffix

    edgeGraph= dict(sorted(edgeGraph.items()))
    listOutput = result = [[k, v] for k, v in edgeGraph.items()]
    return listOutput

