import sys
from collections import deque
from heapq import heappush, heappop


blocks = open(sys.argv[1]).read().strip().split("\n\n\n")


GAUCHE_DROITE = 1
HAUT_BAS = 2
HAUT_GAUCHE = 4
HAUT_DROITE = 8
BAS_GAUCHE = 16
BAS_DROITE = 32


def connextion(grid):
    n = len(grid)
    m = len(grid[0])

    haut = (0, m // 2)
    bas = (n - 1, m // 2)
    gauche = (n // 2, 0)
    droite = (n // 2, m - 1)

    points = {
        "haut": haut,
        "bas": bas,
        "gauche": gauche,
        "droite": droite
    }

    directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]

    def parcours(depart):
        if grid[depart[0]][depart[1]] == "#":
            return {}

        distance = {depart: 0}
        file = deque([depart])

        while file:
            x, y = file.popleft()

            for dx, dy in directions:
                nx, ny = x + dx, y + dy

                if (
                    0 <= nx < n
                    and 0 <= ny < m
                    and grid[nx][ny] == "."
                    and (nx, ny) not in distance
                ):
                    distance[(nx, ny)] = distance[(x, y)] + 1
                    file.append((nx, ny))

        return distance

    distance_haut = parcours(points["haut"])
    distance_bas = parcours(points["bas"])
    distance_gauche = parcours(points["gauche"])

    resultat = {}

    if points["droite"] in distance_gauche:
        resultat[GAUCHE_DROITE] = distance_gauche[points["droite"]]

    if points["bas"] in distance_haut:
        resultat[HAUT_BAS] = distance_haut[points["bas"]]

    if points["gauche"] in distance_haut:
        resultat[HAUT_GAUCHE] = distance_haut[points["gauche"]]

    if points["droite"] in distance_haut:
        resultat[HAUT_DROITE] = distance_haut[points["droite"]]

    if points["gauche"] in distance_bas:
        resultat[BAS_GAUCHE] = distance_bas[points["gauche"]]

    if points["droite"] in distance_bas:
        resultat[BAS_DROITE] = distance_bas[points["droite"]]

    return resultat


def higher_connexions(grille, D):
    n = len(grille)
    m = len(grille[0])

    H, DRT, B, G = 0, 1, 2, 3

    connexions_internes = [
        (GAUCHE_DROITE, G, DRT),
        (HAUT_BAS, H, B),
        (HAUT_GAUCHE, H, G),
        (HAUT_DROITE, H, DRT),
        (BAS_GAUCHE, B, G),
        (BAS_DROITE, B, DRT),
    ]

    voisin = {
        H: (-1, 0, B),
        DRT: (0, 1, G),
        B: (1, 0, H),
        G: (0, -1, DRT),
    }

    def parcours(depart):
        distance = {depart: 0}
        file = [(0, depart)]

        while file:
            distance_actuelle, etat = heappop(file)

            if distance_actuelle != distance[etat]:
                continue

            x, y, cote = etat
            valeur = D[grille[x][y]]

            for bit, cote1, cote2 in connexions_internes:
                if bit not in valeur:
                    continue

                if cote == cote1:
                    etat_suivant = (x, y, cote2)
                elif cote == cote2:
                    etat_suivant = (x, y, cote1)
                else:
                    continue

                nouvelle_distance = distance_actuelle + valeur[bit]

                if (
                    etat_suivant not in distance
                    or nouvelle_distance < distance[etat_suivant]
                ):
                    distance[etat_suivant] = nouvelle_distance
                    heappush(file, (nouvelle_distance, etat_suivant))

            dx, dy, cote_oppose = voisin[cote]
            nx, ny = x + dx, y + dy

            if 0 <= nx < n and 0 <= ny < m:
                etat_suivant = (nx, ny, cote_oppose)
                nouvelle_distance = distance_actuelle + 1

                if (
                    etat_suivant not in distance
                    or nouvelle_distance < distance[etat_suivant]
                ):
                    distance[etat_suivant] = nouvelle_distance
                    heappush(file, (nouvelle_distance, etat_suivant))

        return distance

    haut = (0, m // 2, H)
    bas = (n - 1, m // 2, B)
    gauche = (n // 2, 0, G)
    droite = (n // 2, m - 1, DRT)

    distance_haut = parcours(haut)
    distance_bas = parcours(bas)
    distance_gauche = parcours(gauche)

    resultat = {}

    if droite in distance_gauche:
        resultat[GAUCHE_DROITE] = distance_gauche[droite]

    if bas in distance_haut:
        resultat[HAUT_BAS] = distance_haut[bas]

    if gauche in distance_haut:
        resultat[HAUT_GAUCHE] = distance_haut[gauche]

    if droite in distance_haut:
        resultat[HAUT_DROITE] = distance_haut[droite]

    if gauche in distance_bas:
        resultat[BAS_GAUCHE] = distance_bas[gauche]

    if droite in distance_bas:
        resultat[BAS_DROITE] = distance_bas[droite]

    return resultat

D = {}

for block in blocks:
    a, b, c = block.split("\n\n")
    name = a[-3]
    c = c.split("\n")
    con = connextion(c)
    D[name] = con


for _ in range(9):
    nD = {}
    for block in blocks:
        a, b, c = block.split("\n\n")
        name = a[-3]
        b = b.split("\n")
        con = higher_connexions(b, D)
        nD[name] = con
    D = nD

print(D["T"])
