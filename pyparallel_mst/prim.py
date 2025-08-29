
from __future__ import annotations
import heapq
import numpy as np
from typing import List, Tuple

def prim_mst(n: int, edges: np.ndarray, start: int = 0):
    """
    Prim's algorithm using adjacency lists + binary heap.
    Args:
        n: number of nodes
        edges: np.ndarray (m, 3) with (u, v, w), undirected
        start: starting node (ignored for disconnected graphs; we'll restart prim for each component)
    Returns:
        mst_edges: np.ndarray of shape (? , 3)
        total_weight: float
    Note:
        - Handles disconnected graphs by restarting Prim on unvisited nodes (MSF).
    """
    edges = np.asarray(edges, dtype=float)
    adj: List[List[Tuple[int, float]]] = [[] for _ in range(n)]
    for u, v, w in edges:
        u = int(u); v = int(v); w = float(w)
        adj[u].append((v, w))
        adj[v].append((u, w))

    visited = [False] * n
    mst = []
    total = 0.0

    for s in range(n):
        if visited[s]:
            continue
        visited[s] = True
        heap = []
        for v, w in adj[s]:
            heapq.heappush(heap, (w, s, v))
        while heap:
            w, u, v = heapq.heappop(heap)
            if visited[v]:
                continue
            visited[v] = True
            mst.append((u, v, w))
            total += w
            for x, wx in adj[v]:
                if not visited[x]:
                    heapq.heappush(heap, (wx, v, x))

    return np.array(mst, dtype=float), float(total)
