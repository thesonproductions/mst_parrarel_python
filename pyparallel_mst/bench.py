
from __future__ import annotations
import time
import numpy as np
from .kruskal import kruskal_mst
from .prim import prim_mst
from .boruvka import boruvka_mst

def gen_er_graph(n: int, p: float, weight_low: float = 1.0, weight_high: float = 10.0, seed: int = 42):
    rng = np.random.default_rng(seed)
    us, vs, ws = [], [], []
    for i in range(n):
        for j in range(i+1, n):
            if rng.random() < p:
                us.append(i); vs.append(j); ws.append(rng.uniform(weight_low, weight_high))
    if not us:
        return np.empty((0,3), dtype=float)
    edges = np.column_stack([np.array(us), np.array(vs), np.array(ws)]).astype(float)
    return edges

def run_bench(n: int = 2000, p: float = 0.002):
    edges = gen_er_graph(n, p, seed=0)
    algos = [
        ("kruskal", kruskal_mst),
        ("prim", prim_mst),
        ("boruvka", boruvka_mst),
    ]
    for name, fn in algos:
        t0 = time.time()
        mst, tot = fn(n, edges)
        dt = time.time() - t0
        print(f"{name:8s} | edges={edges.shape[0]:7d} | mst={mst.shape[0]:7d} | total={tot:10.4f} | {dt:7.3f}s")

if __name__ == "__main__":
    run_bench()
