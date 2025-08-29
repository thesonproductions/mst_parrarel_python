
from __future__ import annotations
import numpy as np
from .dsu import DSU

def kruskal_mst(n: int, edges: np.ndarray):
    """
    Kruskal's algorithm for undirected MST / MSF.
    Args:
        n: number of nodes
        edges: np.ndarray of shape (m, 3) with columns (u, v, w)
    Returns:
        mst_edges: np.ndarray of edges; for connected graphs, (n-1) edges
        total_weight: float
    Notes:
        - Works as MSF (forest) if graph is disconnected.
        - Sorting is stable by (w, u, v) to ensure deterministic output.
    """
    edges = np.asarray(edges, dtype=float)
    if edges.size == 0:
        return np.empty((0, 3), dtype=float), 0.0

    # sort by weight, then u, v for determinism
    order = np.lexsort((edges[:,1], edges[:,0], edges[:,2]))
    e_sorted = edges[order]

    dsu = DSU(n)
    mst = []
    total = 0.0

    for u, v, w in e_sorted:
        u = int(u); v = int(v)
        if dsu.union(u, v):
            mst.append((u, v, w))
            total += float(w)
            # early stop is optional for connected graphs; we keep scanning in case it's a forest

    if len(mst) == 0:
        return np.empty((0, 3), dtype=float), 0.0
    return np.array(mst, dtype=float), total
