import sys


def kruskal(n, edges):
    """edges: iterable of (weight, u, v) sorted by weight. Exact MST total or -1."""
    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    for w, u, v in edges:
        ru = u
        while parent[ru] != ru:
            parent[ru] = parent[parent[ru]]
            ru = parent[ru]
        rv = v
        while parent[rv] != rv:
            parent[rv] = parent[parent[rv]]
            rv = parent[rv]
        if ru != rv:
            if size[ru] < size[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            size[ru] += size[rv]
            total += w
            taken += 1
            if taken == n - 1:
                break
    return total if taken == n - 1 else -1


def solve(data):
    if not data.split():
        return ""
    # Small inputs: pure Python avoids the ~130 ms NumPy import cost.
    # Large inputs: NumPy parsing + argsort is several times faster.
    # If NumPy is unavailable, fall back to pure Python at any size.
    if len(data) >= 1 << 20:
        try:
            import numpy as np
        except ImportError:
            np = None
        if np is not None:
            a = np.fromstring(data, dtype=np.int64, sep=" ")
            n, m = int(a[0]), int(a[1])
            if n <= 1:
                return "0\n"
            e = a[2:2 + 3 * m].reshape(-1, 3)
            if len(e) < n - 1:
                return "-1\n"
            order = np.argsort(e[:, 2])
            edges = zip(e[order, 2].tolist(), e[order, 0].tolist(),
                        e[order, 1].tolist())
            return str(kruskal(n, edges)) + "\n"
    it = iter(map(int, data.split()))
    n = next(it)
    m = next(it)
    if n <= 1:
        return "0\n"
    edges = sorted((w, u, v) for u, v, w in zip(it, it, it))
    return str(kruskal(n, edges)) + "\n"


def main():
    sys.stdout.write(solve(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()
