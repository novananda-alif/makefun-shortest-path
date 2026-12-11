import os, glob
from heapq import heappop, heappush
def solve(data):
    if len(data) < 3: return []
    n, m, q = data[0], data[1], data[2]
    edges = data[3:3 + 3 * m]
    queries = data[3 + 3 * m:3 + 3 * m + 2 * q]
    nodes = edges[0::3] + edges[1::3] + queries
    off = 1 if nodes and min(nodes) >= 1 else 0
    adj = {}
    for i in range(0, len(edges), 3):
        u, v, w = edges[i] - off, edges[i + 1] - off, edges[i + 2]
        if u in adj: adj[u].append((v, w))
        else: adj[u] = [(v, w)]
    ans = [-1] * q
    groups = {}
    for i in range(q):
        s, t = queries[2 * i] - off, queries[2 * i + 1] - off
        if s == t: ans[i] = 0
        elif s in groups: groups[s].append((t, i))
        else: groups[s] = [(t, i)]
    for s, qs in groups.items():
        want = {}
        for t, i in qs: want.setdefault(t, []).append(i)
        dist, heap, left = {s: 0}, [(0, s)], len(want)
        while heap and left:
            d, u = heappop(heap)
            if d != dist.get(u): continue
            if u in want:
                for i in want.pop(u): ans[i] = d
                left -= 1
            for v, w in adj.get(u, ()):
                nd = d + w
                if nd < dist.get(v, 1 << 62):
                    dist[v] = nd; heappush(heap, (nd, v))
    return ans
def main():
    os.makedirs('/output', exist_ok=True)
    for path in sorted(glob.glob('/input/*.in')):
        with open(path, 'rb') as f: data = list(map(int, f.read().split()))
        out = solve(data)
        name = os.path.basename(path)[:-3] + '.out'
        with open('/output/' + name, 'w') as f: f.write('\n'.join(map(str, out)) + ('\n' if out else ''))
main()
