
# PyParallel-MST

**MST / MSF algorithms in pure Python** (Kruskal, Prim, Borůvka) with a simple CLI and tests.  
Ported conceptually from parallel MST coursework projects (e.g., CMU 15-618), focusing on correctness and clarity first.

## Install (local)

```bash
pip install -e .
# or run directly via: python -m pyparallel_mst.cli --help
```

## Input format

CSV with columns **u,v,w** (0-based node ids), undirected graph (one edge per pair). Example:
```csv
u,v,w
0,1,1
1,2,2
0,2,3
```

## Usage

```bash
python -m pyparallel_mst.cli --algo kruskal --input examples/edges_small.csv --header --save_mst mst.csv
python -m pyparallel_mst.cli --algo prim     --input examples/edges_small.csv --header
python -m pyparallel_mst.cli --algo boruvka  --input examples/edges_small.csv --header
```

## Programmatic API

```python
import numpy as np
from pyparallel_mst import kruskal_mst, prim_mst, boruvka_mst

edges = np.array([[0,1,1],[1,2,2],[0,2,3]], dtype=float)
mst, total = kruskal_mst(3, edges)
```

## Benchmarks (toy)

```bash
python -m pyparallel_mst.bench
```

## Notes

- **MSF support:** If the graph is disconnected, returned edges form a minimum **spanning forest**.
- **Determinism:** Stable tiebreakers so output is reproducible for equal weights.
- **Speed-ups:** For large graphs, consider Numba JIT or use libraries like graph-tool/SciPy/cuGraph.
