def deBruijnFromString(k: int, text: str) -> list[list[str]]:
    """Return the de Bruijn graph of text as rows [source, destination] (BA3D).

    Each row contains one directed edge, with the source first.
    Row order does not matter. Preserve duplicate rows for parallel edges.
    """
    #need to ask about why the edges are k-1?
    i = 0
    kmer = []
    edgeGraph = {}

    while i<len(text)-k+1:
       kmer = text[i:i+k]
       prefix = kmer[:-1]
       suffix = kmer[1:]
       if prefix in edgeGraph:
          edgeGraph[prefix] = edgeGraph[prefix]+","+suffix
       else:
          edgeGraph[prefix]=suffix
       i=i+1

    edgeGraph= dict(sorted(edgeGraph.items()))
    listOutput = result = [[k, v] for k, v in edgeGraph.items()]
    return listOutput


