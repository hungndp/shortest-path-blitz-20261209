"""Shortest Path Blitz — single-source shortest path solver.

Reads one case from MAKEFUN_INPUT_DIR/<id>.in (default /input) and writes
one answer per query to MAKEFUN_OUTPUT_DIR/<id>.out (default /output).

Design: one binary-heap Dijkstra run per distinct query source, stopping as
soon as every target asked from that source is settled. Distances live in a
single list reused across sources; only nodes touched by a run are reset, so
a case with hundreds of sources never pays an O(N) clear per source. All
arithmetic is exact Python int (path totals reach ~1e16, past float exactness).
Standard library only.
"""

import os
import sys
from heapq import heappop, heappush

INF = float("inf")


def solve(data):
    nums = list(map(int, data.split()))
    if not nums:
        return ""
    n = nums[0]
    m = nums[1]
    q = nums[2]
    # Index-based walk is faster than iter/next over ~300k ints.
    p = 3

    # No-edges case: only s == t is reachable, at cost 0.
    if m == 0:
        out = []
        for _ in range(q):
            s = nums[p]
            t = nums[p + 1]
            p += 2
            out.append("0" if s == t else "-1")
        return "\n".join(out) + "\n"

    adj = [[] for _ in range(n)]
    for _ in range(m):
        u = nums[p]
        v = nums[p + 1]
        w = nums[p + 2]
        p += 3
        adj[u].append((v, w))

    # Group queries by source: source -> list of (query_index, target).
    by_src = {}
    for qi in range(q):
        s = nums[p]
        t = nums[p + 1]
        p += 2
        lst = by_src.get(s)
        if lst is None:
            by_src[s] = [(qi, t)]
        else:
            lst.append((qi, t))

    ans = [-1] * q
    dist = [INF] * n
    touched = []

    for s, qlist in by_src.items():
        # Targets still unsettled for this source (target -> query indices).
        pending = {}
        for qi, t in qlist:
            if t == s:
                ans[qi] = 0
            else:
                lst = pending.get(t)
                if lst is None:
                    pending[t] = [qi]
                else:
                    lst.append(qi)
        if not pending:
            continue

        # A source with no outgoing edges reaches nothing else.
        if not adj[s]:
            continue

        dist[s] = 0
        touched.append(s)
        heap = [(0, s)]
        remaining = len(pending)
        push = heappush
        pop = heappop
        dist_l = dist
        adj_l = adj
        while heap and remaining:
            d, u = pop(heap)
            if d != dist_l[u]:
                continue
            hit = pending.pop(u, None)
            if hit is not None:
                for qi in hit:
                    ans[qi] = d
                remaining -= 1
                if not remaining:
                    break
            for v, w in adj_l[u]:
                nd = d + w
                if nd < dist_l[v]:
                    if dist_l[v] is INF:
                        touched.append(v)
                    dist_l[v] = nd
                    push(heap, (nd, v))

        # Reset only the nodes this run touched.
        for node in touched:
            dist[node] = INF
        touched.clear()

    return "\n".join(map(str, ans)) + "\n"


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    in_path = None
    case_id = None
    try:
        names = sorted(os.listdir(in_dir))
    except OSError:
        names = []
    for name in names:
        if name.endswith(".in"):
            in_path = os.path.join(in_dir, name)
            case_id = name[:-3]
            break
    if in_path is None:
        # No mounted case file (local dev): fall back to stdin/stdout.
        data = sys.stdin.buffer.read()
        sys.stdout.write(solve(data))
        return
    with open(in_path, "rb") as f:
        data = f.read()
    out = solve(data)
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, case_id + ".out"), "w") as f:
        f.write(out)


if __name__ == "__main__":
    main()
