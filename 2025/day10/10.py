import sys
import heapq
from collections import deque
import numpy as np
import pulp


def min_sum(A, Y):
    A, Y = np.array(A), np.array(Y)
    m, n = A.shape

    prob = pulp.LpProblem("MinSumX_eq", pulp.LpMinimize)
    x_vars = [pulp.LpVariable(f"x{i}", lowBound=0, cat='Integer') for i in range(n)]
    prob += pulp.lpSum(x_vars)

    for i in range(m):
        prob += pulp.lpSum(A[i,j]*x_vars[j] for j in range(n)) == Y[i]

    prob.solve()

    if pulp.LpStatus[prob.status] != 'Optimal':
        raise ValueError("Problème infaisable ou non optimal")

    x_opt = np.array([v.varValue for v in x_vars])
    val_min = pulp.value(prob.objective)
    return val_min

def bfs(start, goal):
    start = tuple(start)
    goal = tuple(goal)

    q = deque([(start, 0)])
    seen = {start}

    while q:
        x, d = q.popleft()

        if x==goal:
            return d

        for nx in neights(list(x)):
            nx = tuple(nx)
            if nx not in seen:
                seen.add(nx)
                q.append((nx, d + 1))

    return None

with open(sys.argv[1], 'r') as file:
  lines = file.read().strip().split("\n")
  l = []
  res1, res2 = 0, 0
  cnt_line = 0
  for line in lines:
    a, b = line.split(']')
    c, d = b.split("{")
    d = [int(i) for i in d.strip("}").split(",")]
    a = [1 if a[i] == "#" else 0 for i in range(1, len(a))]
    c =   c = c.strip().split(" ")
    c = [tuple(map(int, s.strip("()").split(","))) for s in c]
    def neights(x):
      res = []
      for i in c:
        tmp = x.copy()
        for k in i:
          tmp[k] = (tmp[k]+1)%2
        res.append(tmp)
      return res

    
    res1 += bfs([0 for _ in a], a)
    A = np.array([[1 if i in c[j] else 0 for j in range(len(c))] for i in range(len(a))])
    tmp = min_sum(A, d)
    res2+=tmp
  print(res1, res2)