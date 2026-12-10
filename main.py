"""Minimum spanning tree weight, fastest-solver style.

Reads the single graph in /input/<id>.in and writes the MST total
weight (or -1 when disconnected) to /output/<id>.out.

Kruskal with union-find (path halving, union by size). All parsing
and edge building happens in C-level loops (bytes.split, map(int),
map with operator functions, list.sort); the only Python-level loop
is the union-find scan, which stops as soon as the tree is complete.

Two edge layouts, chosen by density, both measured faster than the
other on the shapes where they are used:
- m > 2n: sort edge indices by weight (key=ws.__getitem__), keeping
  u/v/w in flat parallel lists.
- m <= 2n: pack each edge into one int, w<<32 | u<<16 | v
  (u, v < 50000 < 2**16), and sort the packed ints.
"""

import os
from itertools import repeat
from operator import lshift, or_


def solve():
    name = os.listdir("/input")[0]
    with open("/input/" + name, "rb") as f:
        data = f.read()

    # Header first: trivial cases never pay for parsing the edges.
    head = data[: data.find(b"\n")].split()
    n = int(head[0])
    m = int(head[1])
    if n == 1:
        ans = 0
    elif m < n - 1:
        ans = -1
    else:
        nums = list(map(int, data.split()))
        us = nums[2::3]
        vs = nums[3::3]
        ws = nums[4::3]
        del nums, data

        parent = list(range(n))
        size = [1] * n
        total = 0
        need = n - 1

        if m > 2 * n:
            order = list(range(m))
            order.sort(key=ws.__getitem__)
            for i in order:
                u = us[i]
                v = vs[i]
                # Same parent (loops included) means same tree.
                if parent[u] == parent[v]:
                    continue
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
                    total += ws[i]
                    need -= 1
                    if not need:
                        break
        else:
            edges = list(
                map(
                    or_,
                    map(lshift, ws, repeat(32)),
                    map(or_, map(lshift, us, repeat(16)), vs),
                )
            )
            del us, vs, ws
            edges.sort()
            for e in edges:
                u = (e >> 16) & 65535
                v = e & 65535
                if parent[u] == parent[v]:
                    continue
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
                    total += e >> 32
                    need -= 1
                    if not need:
                        break
        ans = total if not need else -1

    with open("/output/" + name[:-2] + "out", "w") as f:
        f.write(str(ans) + "\n")


solve()
