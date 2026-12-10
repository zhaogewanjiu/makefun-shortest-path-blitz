import os
from heapq import heappop, heappush
from collections import defaultdict


def solve(data):
    nums = list(map(int, data.split()))
    n, m, q = nums[0], nums[1], nums[2]
    adj = [[] for _ in range(n)]
    i = 3
    for _ in range(m):
        u, v, w = nums[i], nums[i + 1], nums[i + 2]
        i += 3
        adj[u].append((v, w))
    queries = []
    by_source = defaultdict(list)
    for qi in range(q):
        s, t = nums[i], nums[i + 1]
        i += 2
        queries.append((s, t))
        by_source[s].append(t)
    cache = {}
    for s, targets in by_source.items():
        want = set(targets)
        dist = {s: 0}
        heap = [(0, s)]
        settled = {}
        get = dist.get
        while heap and len(settled) < len(want):
            d, u = heappop(heap)
            if d != get(u):
                continue
            if u in want:
                settled[u] = d
            for v, w in adj[u]:
                nd = d + w
                if nd < get(v, 1 << 62):
                    dist[v] = nd
                    heappush(heap, (nd, v))
        for t in want:
            cache[(s, t)] = settled.get(t, -1)
    return '\n'.join(str(cache[(s, t)]) for s, t in queries)


def main():
    names = os.listdir('/input')
    name = names[0]
    with open('/input/' + name, 'rb') as fh:
        data = fh.read()
    os.makedirs('/output', exist_ok=True)
    with open('/output/' + name[:-3] + '.out', 'w') as fh:
        fh.write(solve(data))


if __name__ == '__main__':
    main()
