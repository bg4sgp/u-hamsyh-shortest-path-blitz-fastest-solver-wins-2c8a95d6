"""Shortest Path Blitz: fastest exact solver.

Reads the single case file in /input, writes answers to /output.
One search per distinct query source, stopping as soon as every
target asked from that source is settled. Exact integers throughout
(no floats anywhere: answers can pass 2**53).

Two search engines, picked by the case's largest edge weight:
  * max weight <= 2: Dial's algorithm with 3 circular buckets
    (a deque per distance mod 3). Frontier distances always lie
    within [d, d + 2], so a bucket is never reused before its
    distance is past. Each edge is relaxed once, no heap at all.
  * otherwise: Dijkstra with heapq.

Distances use a generation stamp instead of a fresh list per
source, so a case with hundreds of sources costs nothing to start.
"""

import os
from collections import deque
from heapq import heappop, heappush

INF = 1 << 62


def main():
    in_dir = "/input"
    out_dir = "/output"
    in_path = None
    case_id = None
    for name in os.listdir(in_dir):
        if name.endswith(".in"):
            in_path = os.path.join(in_dir, name)
            case_id = name[:-3]
            break
    if in_path is None:
        return

    with open(in_path, "rb") as f:
        data = f.read()
    nums = list(map(int, data.split()))
    if not nums:
        return
    n, m, q = nums[0], nums[1], nums[2]

    # Build adjacency: adj[u] is a list of (v, w). Track the max weight.
    adj = [[] for _ in range(n)]
    idx = 3
    max_w = 0
    for _ in range(m):
        u = nums[idx]
        v = nums[idx + 1]
        w = nums[idx + 2]
        idx += 3
        if w > max_w:
            max_w = w
        adj[u].append((v, w))

    # Group queries by source; s == t is 0 without any search.
    queries = [-1] * q
    by_source = {}
    for i in range(q):
        s = nums[idx]
        t = nums[idx + 1]
        idx += 2
        if s == t:
            queries[i] = 0
        else:
            lst = by_source.get(s)
            if lst is None:
                by_source[s] = [(i, t)]
            else:
                lst.append((i, t))

    if by_source:
        dist = [0] * n
        seen = [0] * n
        mark = 0
        if max_w <= 2:
            _solve_dial(adj, by_source, queries, dist, seen)
        else:
            _solve_dijkstra(adj, by_source, queries, dist, seen)

    out_path = os.path.join(out_dir, case_id + ".out")
    with open(out_path, "w") as f:
        f.write("\n".join(str(a) for a in queries))
        f.write("\n")


def _targets(qlist):
    """Distinct targets per source -> list of query indexes each."""
    pending = {}
    for qi, t in qlist:
        lst = pending.get(t)
        if lst is None:
            pending[t] = [qi]
        else:
            lst.append(qi)
    return pending


def _solve_dijkstra(adj, by_source, queries, dist, seen):
    mark = 0
    push = heappush
    pop = heappop
    for s, qlist in by_source.items():
        mark += 1
        pending = _targets(qlist)
        remaining = len(pending)
        dist[s] = 0
        seen[s] = mark
        heap = [(0, s)]
        while heap and remaining:
            d, u = pop(heap)
            if seen[u] != mark or dist[u] != d:
                continue
            hit = pending.pop(u, None)
            if hit is not None:
                for qi in hit:
                    queries[qi] = d
                remaining -= 1
                if not remaining:
                    break
            for v, w in adj[u]:
                nd = d + w
                if seen[v] != mark or nd < dist[v]:
                    seen[v] = mark
                    dist[v] = nd
                    push(heap, (nd, v))


def _solve_dial(adj, by_source, queries, dist, seen):
    # Buckets for distances d, d+1, d+2 (circular, size 3). A node is
    # final the first time it leaves its bucket: every edge adds at
    # most 2, so nothing still unprocessed can reach it cheaper.
    mark = 0
    buckets = [deque(), deque(), deque()]
    for s, qlist in by_source.items():
        mark += 1
        pending = _targets(qlist)
        remaining = len(pending)
        dist[s] = 0
        seen[s] = mark
        cur = 0
        buckets[0].append(s)
        # buckets hold nodes grouped by distance; (cur, bucket index)
        # advance together. Track the smallest non-empty distance.
        while remaining:
            b = buckets[cur % 3]
            if not b:
                # No node at distance cur: jump to the next bucket
                # that holds one (at most cur + 2 away).
                if buckets[(cur + 1) % 3]:
                    cur += 1
                    continue
                if buckets[(cur + 2) % 3]:
                    cur += 2
                    continue
                break  # nothing reachable is left
            u = b.popleft()
            if seen[u] != mark or dist[u] != cur:
                continue
            hit = pending.pop(u, None)
            if hit is not None:
                for qi in hit:
                    queries[qi] = cur
                remaining -= 1
                if not remaining:
                    break
            for v, w in adj[u]:
                nd = cur + w
                if seen[v] != mark or nd < dist[v]:
                    seen[v] = mark
                    dist[v] = nd
                    buckets[nd % 3].append(v)
        for b in buckets:
            b.clear()


def main_entry():
    main()


if __name__ == "__main__":
    main()
