import sys
from shapely.geometry import Polygon
import matplotlib.pyplot as plt


with open(sys.argv[1], 'r') as file:
  lines = file.read().strip().split("\n")
  coords = []
  for line in lines:
    a, b = line.split(",")
    coords.append((int(a), int(b)))
  res1, res2 = 0, 0
  env = Polygon(coords)
  x1, y1, x2, y2 = 0, 0, 0, 0
  for i in range(len(coords)):
    for j in range(i+1, len(coords)):
      ai, bi = coords[i]
      aj, bj = coords[j]
      tmp = (abs(ai-aj)+1)*(abs(bi-bj)+1)
      if tmp > res1:
        res1 = tmp
      if tmp > res2 and Polygon([(ai, bi), (aj, bi), (aj, bj), (ai, bj)]).within(env):
        res2 = tmp
        x1, y1, x2, y2 = ai, bi, aj, bj
  print(res1, res2)
  xs = [p[0] for p in coords]
  ys = [p[1] for p in coords]

  plt.figure(figsize=(8,8))
  plt.scatter(xs, ys, s=5, color='red')
  xmin = min(x1, x2)
  xmax = max(x1, x2)
  ymin = min(y1, y2)
  ymax = max(y1, y2)

  rect_x = [xmin, xmax, xmax, xmin, xmin]
  rect_y = [ymin, ymin, ymax, ymax, ymin]

  plt.plot(rect_x, rect_y, color='green', linewidth=2)

  plt.gca().set_aspect('equal', adjustable='box')
  plt.grid(True)
  plt.show()


