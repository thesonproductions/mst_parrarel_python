
import numpy as np

class DSU:
    """
    Disjoint Set Union (Union-Find) with path compression + union by rank.
    Uses NumPy arrays for speed and memory efficiency.
    """
    def __init__(self, n: int):
        self.parent = np.arange(n, dtype=np.int64)
        self.rank = np.zeros(n, dtype=np.int8)
        self.count = n  # number of components

    def find(self, x: int) -> int:
        # Iterative find with path halving
        parent = self.parent
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def union(self, a: int, b: int) -> bool:
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return False
        # union by rank
        if self.rank[ra] < self.rank[rb]:
            ra, rb = rb, ra
        self.parent[rb] = ra
        if self.rank[ra] == self.rank[rb]:
            self.rank[ra] += 1
        self.count -= 1
        return True

    def relabel(self):
        """
        Compress and return component labels for every node.
        """
        for i in range(self.parent.shape[0]):
            self.parent[i] = self.find(i)
        return self.parent.copy()
