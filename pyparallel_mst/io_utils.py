
from __future__ import annotations
import numpy as np
from typing import Optional

def read_edge_list(path: str, sep: str = ",", header: bool = False, infer_n: bool = True, dtype=float):
    """
    Read undirected weighted edge list CSV-like file with columns: u sep v sep w
    - u, v: integer node ids (0-based recommended)
    - w: weight (float or int)
    Returns: (n, edges_np) where edges_np is shape (m, 3) as (u, v, w)
    """
    skip = 1 if header else 0
    try:
        data = np.loadtxt(path, delimiter=sep, dtype=dtype, skiprows=skip)
    except Exception:
        # Fallback for mixed dtypes: read as str then cast
        data = np.genfromtxt(path, delimiter=sep, dtype=None, names=None, encoding=None, skip_header=skip)
    arr = np.asarray(data)
    if arr.ndim == 1:
        arr = arr[None, :]
    # Ensure shape (m, 3)
    if arr.shape[1] < 3:
        raise ValueError("Edge list must have at least 3 columns: u, v, w")
    edges = arr[:, :3].astype(float)
    # Round u, v to int (handles floats if file had them)
    edges[:, 0] = np.round(edges[:, 0]).astype(np.int64)
    edges[:, 1] = np.round(edges[:, 1]).astype(np.int64)
    # Infer n
    if infer_n:
        n = int(max(edges[:, 0].max(), edges[:, 1].max())) + 1
    else:
        n = None
    return n, edges

def write_edge_list(path: str, edges: np.ndarray, sep: str = ",", header: Optional[str] = "u,v,w"):
    """
    Write edge list (u, v, w) to path.
    """
    edges = np.asarray(edges)
    with open(path, "w", encoding="utf-8") as f:
        if header:
            f.write(header + "\n")
        for u, v, w in edges:
            f.write(f"{int(u)}{sep}{int(v)}{sep}{float(w)}\n")
