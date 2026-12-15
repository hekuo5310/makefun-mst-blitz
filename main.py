"""Minimum spanning tree blitz: read one graph from stdin, print the exact
MST total weight, or -1 when the graph is disconnected.

Input: first line "n m", then m lines "u v w" (0-based endpoints).
Strategy: Kruskal over weight-sorted edges with union-find (path halving,
union by size, stop once n-1 edges are taken). Small inputs stay in pure
Python because importing NumPy costs more than the whole solve; large
inputs use NumPy parsing plus argsort, falling back to pure Python when
NumPy is not installed. Correctness never depends on NumPy.
"""
import sys

NUMPY_THRESHOLD = 1 << 20  # ~1 MiB of stdin before NumPy import pays off


def find(parent, x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]
        x = parent[x]
    return x


def kruskal(n, sorted_edges):
    """sorted_edges yields (weight, u, v) in ascending weight order."""
    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    for w, u, v in sorted_edges:
        ru, rv = find(parent, u), find(parent, v)
        if ru == rv:
            continue
        if size[ru] < size[rv]:
            ru, rv = rv, ru
        parent[rv] = ru
        size[ru] += size[rv]
        total += w
        taken += 1
        if taken == n - 1:
            break
    return total if taken == n - 1 else -1


def solve_numpy(data):
    import numpy as np

    a = np.fromstring(data, dtype=np.int64, sep=' ')
    n, m = int(a[0]), int(a[1])
    if n <= 1:
        return '0\n'
    e = a[2:2 + 3 * m].reshape(-1, 3)
    if len(e) < n - 1:
        return '-1\n'
    order = np.argsort(e[:, 2])
    edges = zip(e[order, 2].tolist(), e[order, 0].tolist(),
                e[order, 1].tolist())
    return f'{kruskal(n, edges)}\n'


def solve_pure(data):
    it = iter(map(int, data.split()))
    n = next(it)
    next(it)  # edge count; the remaining triples are the edges
    if n <= 1:
        return '0\n'
    edges = sorted((w, u, v) for u, v, w in zip(it, it, it))
    return f'{kruskal(n, edges)}\n'


def solve(data):
    if not data.split():
        return ''
    if len(data) >= NUMPY_THRESHOLD:
        try:
            return solve_numpy(data)
        except ImportError:
            pass
    return solve_pure(data)


if __name__ == '__main__':
    sys.stdout.write(solve(sys.stdin.buffer.read()))
