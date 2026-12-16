import heapq
import math
import os
import re
import sys
file = next(os.scandir('/input')).path
sys.stdout = open(file.replace('in', 'out'), 'w')
for rows in re.findall(r'\n[^ \d]+', open(file).read()):
    source = rows.find('E')
    best = {source: 0}
    heap = [(0, source)]
    while heap:
        d, node = heapq.heappop(heap)
        if d > best.get(node, math.inf):
            continue
        for nxt in node - 1, node + 1, node - rows.find('\n', 1), node + rows.find('\n', 1):
            if nxt in range(len(rows)) and rows[nxt] > '#':
                nd = d + 1
                if nd < best.get(nxt, math.inf):
                    best[nxt] = nd
                    heapq.heappush(heap, (nd, nxt))
    print(best.get(rows.find('S'), -1))