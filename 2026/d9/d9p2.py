import sys

with open(sys.argv[1]) as f:
    mat = [list(x) for x in f.read().strip().splitlines()]

n, m = len(mat), len(mat[0])

def li(x):
    if x == "|":
        return ((-1, 0), (1, 0))
    if x == "-":
        return ((0, -1), (0, 1))
    if x == "F":
        return ((1, 0), (0, 1))
    if x == "J":
        return ((-1, 0), (0, -1))
    if x == "L":
        return ((-1, 0), (0, 1))
    if x == "7":
        return ((1, 0), (0, -1))
    return ()

def sy(a):
    if a == {(-1, 0), (1, 0)}:
        return "|"
    if a == {(0, -1), (0, 1)}:
        return "-"
    if a == {(1, 0), (0, 1)}:
        return "F"
    if a == {(-1, 0), (0, -1)}:
        return "J"
    if a == {(-1, 0), (0, 1)}:
        return "L"
    if a == {(1, 0), (0, -1)}:
        return "7"

def couleurs(mat):
    v = {
        (i, j): []
        for i in range(n)
        for j in range(m)
        if mat[i][j] != "#"
    }

    for i, j in v:
        for di, dj in li(mat[i][j]):
            ni, nj = i + di, j + dj

            if not (0 <= ni < n and 0 <= nj < m):
                continue

            if mat[ni][nj] == "." or (-di, -dj) in li(mat[ni][nj]):
                v[i, j].append((ni, nj))
                v[ni, nj].append((i, j))

    D = {}
    c = 0

    for x in v:
        if x in D:
            continue

        D[x] = c
        p = [x]

        while p:
            x = p.pop()

            for y in v[x]:
                if y not in D:
                    D[y] = c
                    p.append(y)

        c += 1

    return D

continuer = True

while continuer:
    continuer = False
    D = couleurs(mat)
    nmat = [x.copy() for x in mat]

    for i in range(n):
        for j in range(m):
            if mat[i][j] != ".":
                continue

            certaines = set()
            impossibles = set()

            for di, dj in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                ni, nj = i + di, j + dj

                if not (0 <= ni < n and 0 <= nj < m):
                    impossibles.add((di, dj))
                    continue

                if mat[ni][nj] == "#":
                    impossibles.add((di, dj))
                    continue

                if (-di, -dj) in li(mat[ni][nj]):
                    certaines.add((di, dj))
                    continue

                if li(mat[ni][nj]):
                    impossibles.add((di, dj))
                    continue

                if D[i, j] == D[ni, nj]:
                    impossibles.add((di, dj))

            possibles = {
                (-1, 0),
                (1, 0),
                (0, -1),
                (0, 1)
            } - impossibles

            if len(certaines) == 2:
                retenues = certaines
            elif len(possibles) == 2:
                retenues = possibles
            else:
                continue

            nmat[i][j] = sy(retenues)
            continuer = True

    mat = nmat

with open(sys.argv[2], "w", encoding="utf-8") as f:
    for x in mat:
        print("".join(x), file=f)
