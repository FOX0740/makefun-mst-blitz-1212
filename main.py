"""Minimum spanning tree solver (Kruskal) for make.fun.

Reads one undirected weighted graph from the single file in the input
directory and writes the total weight of its minimum spanning tree, or -1
when the graph is not connected, to the output directory.

Input format: first line ``n m`` (vertices, edges), then ``m`` lines of
``u v w`` with 0-based vertices and 0 <= w < 2**62. The answer may exceed
2**63, so all arithmetic is exact Python integer arithmetic -- no floats,
no truncation anywhere.

Algorithm: Kruskal's algorithm -- sort all edges by weight, then grow the
tree with a union-find (path halving, union by size). It stops as soon as
n - 1 edges have been taken, so on dense graphs most edges are never even
examined after the sort. Loops (u == v) are skipped by the union-find
automatically, and repeated edges are handled naturally by the sort order.
"""

import os


def _io_dirs():
    """Return (input_dir, output_dir), honouring the grade-local driver."""
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return in_dir, out_dir


def main():
    in_dir, out_dir = _io_dirs()

    names = os.listdir(in_dir)
    # The grader mounts exactly one input file.
    in_path = os.path.join(in_dir, names[0])
    with open(in_path, "rb") as f:
        data = f.read()

    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1]

    if n == 1:
        answer = 0
    elif m < n - 1:
        # A spanning tree needs at least n - 1 edges; fewer means the
        # graph cannot be connected. Skip building and sorting the edges.
        answer = -1
    else:
        # Edges as (weight, u, v) so a plain list sort orders by weight.
        edges = [
            (nums[i + 2], nums[i], nums[i + 1])
            for i in range(2, 2 + 3 * m, 3)
        ]
        edges.sort()

        parent = list(range(n))
        size = [1] * n
        total = 0
        taken = 0
        need = n - 1
        for w, u, v in edges:
            # Find root of u with path halving.
            while parent[u] != u:
                parent[u] = parent[parent[u]]
                u = parent[u]
            # Find root of v with path halving.
            while parent[v] != v:
                parent[v] = parent[parent[v]]
                v = parent[v]
            if u != v:
                # Union by size.
                if size[u] < size[v]:
                    u, v = v, u
                parent[v] = u
                size[u] += size[v]
                total += w
                taken += 1
                if taken == need:
                    break
        answer = total if taken == need else -1

    out_name = os.path.splitext(names[0])[0] + ".out"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, out_name), "w") as f:
        f.write(str(answer))
        f.write("\n")


if __name__ == "__main__":
    main()
