import sys
with open(sys.argv[1], 'r') as file:
  lines = file.read().strip().split("\n")
  ll = []
  cnt = 0
  for l in lines:
    a, b, c = l.split(",")
    a, b, c = int(a), int(b), int(c)
    
    ll.append((cnt, a, b, c))
    cnt += 1

  pair = []
  for i in range(len(ll)):
    for j in range(i+1, len(ll)):
      cnti, ai, bi, ci = ll[i]
      cntj, aj, bj, cj = ll[j]
      pair.append(((ai-aj)**2+(bi-bj)**2+(ci-cj)**2, cnti, cntj, ai, aj))

  pair.sort()
  print(pair[4764])
  G = [[] for i in range(len(ll))]
  for i in range(1000):
    _, cnti, cntj, _, _ = pair[i]
    G[cnti].append(cntj)
    G[cntj].append(cnti)

  n = len(G)
  V = set()
  res1, res2 = 1, 0
  sizes = []
  for s in range(n):
    if s not in V:
      Q = [s]
      V.add(s)
      size = 0

      while Q:
        u = Q.pop()
        size += 1
        for v in G[u]:
          if v not in V:
            V.add(v)
            Q.append(v)

      sizes.append(size)
  sizes.sort()
  res1 = sizes[-1]*sizes[-2]*sizes[-3]
  print(res1)

  
  for i in range(1000, 4765):
    _, cnti, cntj, _, _ = pair[i]
    G[cnti].append(cntj)
    G[cntj].append(cnti)

  n = len(G)
  V = set()
  res1, res2 = 1, 0
  sizes = []
  for s in range(n):
    if s not in V:
      Q = [s]
      V.add(s)
      size = 0

      while Q:
        u = Q.pop()
        size += 1
        for v in G[u]:
          if v not in V:
            V.add(v)
            Q.append(v)

      sizes.append(size)
  sizes.sort()
  print(sizes[-1])