import sys
from collections import deque


DP = {}
def f(a, b):
  if (a, b) in DP:
    return DP[(a, b)] 
  tmp = False
  for j in range(len(DJ[b])):
    if DJ[b][j][0] > a:
      tmp = True
      if DJ[b][j][1]:
        res1 += 1
      DJ[b][j] = (DJ[b][j][0], False)
      res = f(DJ[b][j][0], b+1) + f(DJ[b][j][0], b-1)
      DP[(a, b)] = res
      return res
      break
  if not tmp:
    DP[(a, b)] = 1
    return DP[(a, b)]

with open(sys.argv[1], 'r') as file:
  lines = file.read().strip().split("\n")
  m = [list(l) for l in lines]
  DJ = [[] for i in range(len(m[0]))]
  ys = 0
  for i in range(len(m)):
    for j in range(len(m[0])):
      if m[i][j] == "^":
        DJ[j].append((i, True))  
  for i in range(len(m[0])):
    if m[0][i] == "S": 
      Q = [(0, i)]
      ys = i
      break
  res1, res2 = 0, 0
  while Q:
    a, b = Q.pop()
    tmp = False
    for j in range(len(DJ[b])):
      if DJ[b][j][0] > a:
        tmp = True
        if not DJ[b][j][1]:
          break
        res1 += 1
        DJ[b][j] = (DJ[b][j][0], False)
        Q.append((DJ[b][j][0], b+1))
        Q.append((DJ[b][j][0], b-1))
        break
    if not tmp:
      res2 += 1


  print(res1, f(0, ys))
    
