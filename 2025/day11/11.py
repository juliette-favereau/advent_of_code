import sys
with open(sys.argv[1], 'r') as file:
  lines = file.read().strip().split("\n")
  G = {}
  for line in lines:
    a, b = line.split(": ")
    b = b.split(" ")
    for bb in b:
      if a in G:
        G[a].append(bb)
      else:
        G[a] = [bb]

  res1, res2 = 0, 0
  def aux(start, end):
    res = 0
    Q = [start]
    while Q:
      v = Q.pop()
      if v == end:
        res += 1
      elif v == "exe" or v == "qzf" or v == "exf":
        continue
      elif v in G:
        for k in G[v]:
          Q.append(k)
    return res

  def aux2(start, end):
    DP = {}
    def recaux(s):
      if s == end:
        return 1
      elif s in DP:
        return DP[s]
      elif s in G:
        tmp = 0
        for k in G[s]:
          tmp += recaux(k)
        DP[s] = tmp
        return tmp
      else:
        DP[s] = 0
        return 0
    return recaux(start)
  print(aux("you", "out"))
  #print(aux("svr", "fft")*aux("fft", "dac")*aux("dac", "out")+aux("svr", "dac")*aux("dac", "fft")*aux("fft", "out"))
  a = aux2("svr", "fft")
  b = aux2("fft", "dac")
  c = aux2("dac", "out")
  print(a*b*c)