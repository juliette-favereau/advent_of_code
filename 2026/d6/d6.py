import sys
from collections import deque
import math

lines = open(sys.argv[1]).read().strip().split("\n")

def distance_manhattan(a, b):
    x1, y1 = a
    x2, y2 = b
    return abs(x1 - x2) + abs(y1 - y2)


def trouver(points, distances, x_min, x_max, y_min, y_max):

    resultats = []

    for x in range(x_min, x_max + 1):
        for y in range(y_min, y_max + 1):
            position = (x, y)

            erreurs = [
                distance_manhattan(position, point) - distance_donnee
                for point, distance_donnee in zip(points, distances)
            ]

            score = sum(erreur ** 2 for erreur in erreurs)

            resultats.append((score, position, erreurs))

    resultats.sort(key=lambda r: r[0])

    return resultats

D = {}
for line in lines:
    a, b  = line.split("-")
    if "," in b:
        dest = b.split(",")
    else:
        dest = [b]

    if a not in D:
        D[a] = []
    for i in dest:
        if i != '':
            D[a].append(i)

    for d in dest:
        if d != '':
            if d in D:
                D[d].append(a)
            else:
                D[d] = [a]
l = math.sqrt(len(D))

def bfs(graphe, depart, limite):
    visites = {depart}
    file = deque([(depart, 0)])

    while file:
        noeud, profondeur = file.popleft()

        if profondeur == limite:
            continue

        for voisin in graphe[noeud]:
            if voisin not in visites:
                visites.add(voisin)
                file.append((voisin, profondeur + 1))

    return visites

def dfs(graphe, depart, limite, visites):
    def aux(noeud, profondeur):
        if noeud in visites:
            return

        visites.add(noeud)

        if profondeur >= limite:
            return

        for voisin in graphe[noeud]:
            aux(voisin, profondeur + 1)

    aux(depart, 0)


def distances(graphe, depart):
    dist = {sommet: math.inf for sommet in graphe}
    dist[depart] = 0

    file = deque([depart])

    while file:
        sommet = file.popleft()

        for voisin in graphe.get(sommet, []):
            if dist[voisin] == math.inf:
                dist[voisin] = dist[sommet] + 1
                file.append(voisin)

    return dist 


v1, v2, v3, v4 = set(), set(), set(), set()
v = [v1, v2, v3, v4]
k = 0
for i in D:
    if len(D[i]) == 2:
        v[k] = bfs(D, i, l-1)
        k += 1

inter = v[0] & v[1] & v[2] & v[3]
print(inter)

d1, d2, d3 = distances(D, "1"), distances(D, "2"), distances(D, "3")
res = trouver([(47,30), (29,59), (56,35)], [d1["2026"], d2["2026"], d3["2026"]], x_min=-100,
    x_max=100,
    y_min=-100,
    y_max=100)  
for score, position, erreurs in res:
    if erreurs[0] == 0 and erreurs[1] == 0 and erreurs[2] == 0:
        print(erreurs, position)
print(d1["2026"], d2["2026"], d3["2026"])
