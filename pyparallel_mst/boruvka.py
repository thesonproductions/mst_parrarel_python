
from __future__ import annotations
import numpy as np
from .dsu import DSU

def boruvka_mst(n: int, edges: np.ndarray, max_iters: int = 1_000):
    """
    Borůvka's algorithm for MST / MSF on undirected graphs.
    Args:
        n: number of nodes
        edges: (m, 3) array (u, v, w)
        max_iters: safety cap for number of phases
    Returns:
        (mst_edges, total_weight)
    """
    edges = np.asarray(edges, dtype=float)
    if edges.size == 0 or n <= 1:
        return np.empty((0, 3), dtype=float), 0.0

    dsu = DSU(n)
    mst = []
    total = 0.0

    # Pre-cast columns for speed
    U = edges[:, 0].astype(np.int64)
    V = edges[:, 1].astype(np.int64)
    W = edges[:, 2].astype(float)

    for _phase in range(max_iters):
        comp = np.array([dsu.find(i) for i in range(n)], dtype=np.int64)
        # sentinel inf
        INF = np.inf
        best_w = np.full(n, INF, dtype=float)
        best_u = np.full(n, -1, dtype=np.int64)
        best_v = np.full(n, -1, dtype=np.int64)

        # scan all edges
        for i in range(edges.shape[0]):
            cu = comp[U[i]]
            cv = comp[V[i]]
            if cu == cv:
                continue
            w = W[i]
            # candidate for cu
            if w < best_w[cu] or (w == best_w[cu] and (U[i] < best_u[cu] or (U[i] == best_u[cu] and V[i] < best_v[cu]))):
                best_w[cu] = w; best_u[cu] = U[i]; best_v[cu] = V[i]
            # candidate for cv
            if w < best_w[cv] or (w == best_w[cv] and (V[i] < best_u[cv] or (V[i] == best_u[cv] and U[i] < best_v[cv]))):
                best_w[cv] = w; best_u[cv] = V[i]; best_v[cv] = U[i]

        merges = 0
        for cid in range(n):
            u = int(best_u[cid]); v = int(best_v[cid]); w = float(best_w[cid])
            if u < 0 or v < 0 or not np.isfinite(w):
                continue
            if dsu.union(u, v):
                mst.append((u, v, w))
                total += w
                merges += 1

        if merges == 0:
            break
        if dsu.count == 1:
            break

    if len(mst) == 0:
        return np.empty((0, 3), dtype=float), 0.0
    return np.array(mst, dtype=float), float(total)
