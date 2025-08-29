
from __future__ import annotations
import argparse
import numpy as np
from .io_utils import read_edge_list, write_edge_list
from .kruskal import kruskal_mst
from .prim import prim_mst
from .boruvka import boruvka_mst

ALGOS = {
    "kruskal": kruskal_mst,
    "prim": prim_mst,
    "boruvka": boruvka_mst,
}

def main():
    parser = argparse.ArgumentParser(description="PyParallel-MST: MST/MSF algorithms in Python")
    parser.add_argument("--algo", choices=ALGOS.keys(), default="kruskal")
    parser.add_argument("--input", required=True, help="Path to edge list CSV (u,v,w)")
    parser.add_argument("--sep", default=",", help="CSV separator")
    parser.add_argument("--header", action="store_true", help="Set if input has a header row")
    parser.add_argument("--n", type=int, default=None, help="Number of nodes (if not provided, inferred)")
    parser.add_argument("--save_mst", default=None, help="Path to save MST edge list CSV")
    args = parser.parse_args()

    n, edges = read_edge_list(args.input, sep=args.sep, header=args.header, infer_n=(args.n is None))

    if args.n is not None:
        n = args.n

    algo_fn = ALGOS[args.algo]
    mst, total = algo_fn(n, edges)

    print(f"Algorithm   : {args.algo}")
    print(f"Nodes (n)   : {n}")
    print(f"Edges (m)   : {edges.shape[0]}")
    print(f"MST edges   : {mst.shape[0]}")
    print(f"Total weight: {total:.6f}")

    if args.save_mst:
        write_edge_list(args.save_mst, mst, header="u,v,w")
        print(f"Saved MST to: {args.save_mst}")

if __name__ == '__main__':
    main()
