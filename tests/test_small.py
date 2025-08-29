
import numpy as np
from pyparallel_mst import kruskal_mst, prim_mst, boruvka_mst

def tiny_graph():
    # triangle: 0-1 (1), 1-2 (2), 0-2 (3) -> MST total = 3 (edges 0-1 and 1-2)
    edges = np.array([[0,1,1.0],[1,2,2.0],[0,2,3.0]], dtype=float)
    return 3, edges

def test_algorithms_agree():
    n, edges = tiny_graph()
    mk, wk = kruskal_mst(n, edges)
    mp, wp = prim_mst(n, edges)
    mb, wb = boruvka_mst(n, edges)
    assert abs(wk - 3.0) < 1e-9
    assert abs(wp - 3.0) < 1e-9
    assert abs(wb - 3.0) < 1e-9
    assert mk.shape[0] == mp.shape[0] == mb.shape[0] == n - 1

if __name__ == "__main__":
    test_algorithms_agree()
    print("OK")
