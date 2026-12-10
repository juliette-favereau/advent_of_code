import sys
from collections import deque
from heapq import heappush, heappop


sys.setrecursionlimit(10_000)
blocks = list(map(lambda x : x.split("\n"), open(sys.argv[1]).read().strip().split("\n\n")))

D = {}
def f(i, j, d, mat):
    n, m = len(mat), len(mat[0])
    if (i, j) in D:
        return D[(i, j)] 
    D[(i, j)] = float("inf")
    if i < 0 or i >= n or j < 0 or j >= m or mat[i][j] == "#":
        D[(i, j)] = float('inf')
        return float("inf")
    elif mat[i][j] == "S":
        D[(i, j)] = d
        return d
    else:
        D[(i, j)] = min(f(i+1, j, d+1, mat), f(i-1, j, d+1, mat), f(i, j+1, d+1, mat), f(i, j-1, d+1, mat))
        return D[(i, j)]

def g(l, d, mat):
    n, m = len(mat), len(mat[0])
    if str(l) in D:
        return D[str(l)] 
    D[str(l)] = float("inf")
    if any(i < 0 or i >= n or j < 0 or j >= m or mat[i][j] == "#" for i, j in l):
        D[str(l)] = float('inf')
        return float("inf")
    elif all(mat[i][j] == 'S' for i, j in l) :
        D[str(l)] = d
        return d
    else:
        al = [(i+1, j) if mat[i+1][j] != "#" else (i, j) for i, j in l]
        bl = [(i-1, j) if mat[i-1][j] != "#" else (i, j) for i, j in l]
        cl = [(i, j+1) if mat[i][j+1] != "#" else (i, j) for i, j in l]
        dl = [(i, j-1) if mat[i][j-1] != "#" else (i, j) for i, j in l]
        D[str(l)] = min(g(al, d+1, mat), g(bl, d+1, mat), g(cl,d+1, mat), g(dl, d+1, mat)) 
        return D[str(l)]


def h2(l, d, mat):
    D = {tuple(l): d}
    q = deque([l])

    while q:
        l = q.popleft()
        d = D[tuple(l)]

        if all(mat[i][j] == 'S' for i, j in l):
            return d

        al = [(i+1, j) if mat[i+1][j] != "#" else (i, j) for i, j in l]
        bl = [(i-1, j) if mat[i-1][j] != "#" else (i, j) for i, j in l]
        cl = [(i, j+1) if mat[i][j+1] != "#" else (i, j) for i, j in l]
        dl = [(i, j-1) if mat[i][j-1] != "#" else (i, j) for i, j in l]

        for x in (al, bl, cl, dl):
            if tuple(x) not in D:
                D[tuple(x)] = d + 1
                q.append(x)

    return float("inf")

res = 1
for block in blocks:
    n, m = len(block), len(block[0])
    tmp = 0
    for i in range(n):
        for j in range(m):
            if block[i][j] == "@":
                D = {}
                tmp += f(i, j, 0, block)
    res *= tmp

def h(l, d, mat):
    n, m = len(mat), len(mat[0])

    S = {i * m + j for i in range(n) for j in range(m) if mat[i][j] == 'S'}

    T = {}

    for i in range(n):
        for j in range(m):
            if mat[i][j] != '#':
                p = i * m + j

                T[p] = ((i + 1) * m + j if mat[i + 1][j] != '#' else p, (i - 1) * m + j if mat[i - 1][j] != '#' else p, i * m + j + 1 if mat[i][j + 1] != '#' else p, i * m + j - 1 if mat[i][j - 1] != '#' else p)

    P = {p: [] for p in T}

    for p in T:
        for x in T[p]:
            P[x].append(p)

    D = {p: 0 for p in S}
    q = deque(S)

    while q:
        p = q.popleft()

        for x in P[p]:
            if x not in D:
                D[x] = D[p] + 1
                q.append(x)

    l = tuple(sorted(i * m + j for i, j in l))

    if any(p not in D for p in l):
        return float('inf')

    vus = {l: d}
    q = [(d + max(D[p] for p in l), d, l)]

    while q:
        _, d, l = heappop(q)

        if d != vus[l]:
            continue

        if all(p in S for p in l):
            return d

        al = tuple(sorted(T[p][0] for p in l))
        bl = tuple(sorted(T[p][1] for p in l))
        cl = tuple(sorted(T[p][2] for p in l))
        dl = tuple(sorted(T[p][3] for p in l))

        for x in {al, bl, cl, dl}:
            nd = d + 1

            if x not in vus or nd < vus[x]:
                vus[x] = nd
                heappush(q, (nd + max(D[p] for p in x), nd, x))

    return float('inf')

res2 = 1
count = 0
for block in blocks:
    n, m = len(block), len(block[0])
    tmp = 0
    l = []
    for i in range(n):
        for j in range(m):
            if block[i][j] == "@":
                l.append((i, j))
    D = {}
    
    res2 *= h(l, 0, block)
    print(count)
    count += 1




print(res)
print(res2)
            

