import sys

mat = list(map(list, open(sys.argv[1]).read().strip().split("\n")))


n, m = len(mat), len(mat[0])
continuer = True
while continuer:
    continuer = False
    #for line in mat:
    #    print(*line)
    #print()
    for i in range(len(mat)):
        for j in range(len(mat[0])):
            if mat[i][j] == ".":
                    
                if i == 0 or mat[i-1][j] in ["#", "J", "L", "-"]:
                    if j == 0 or mat[i][j-1] == "#" or mat[i][j-1] == "7" or mat[i][j-1] == "J" or mat[i][j-1] == "|":
                        mat[i][j] = "F"
                        continuer = True
                    elif j == m-1 or mat[i][j+1] == "#" or mat[i][j+1] == "F" or mat[i][j+1] == "L" or mat[i][j+1] == "|":
                        mat[i][j] = "7"
                        continuer = True
                    elif i == n-1 or mat[i+1][j] in ["#", "F", "7", "-"]:
                        mat[i][j] = "-"
                        continuer = True
                if i == n-1 or mat[i+1][j] in ["#", "F", "7", "-"]:
                    if j == 0 or mat[i][j-1] == "#" or mat[i][j-1] == "7" or mat[i][j-1] == "J" or mat[i][j-1] == "|":
                        mat[i][j] = "L"
                        continuer = True
                    elif j == m-1 or mat[i][j+1] == "#" or mat[i][j+1] == "F" or mat[i][j+1] == "L" or mat[i][j+1] == "|":
                        mat[i][j] = "J"
                        continuer = True
                if i != 0 and mat[i-1][j] in ["F", "7", "|"]:
                    if j !=0 and mat[i][j-1] in ["F", "L", "-"]:
                        mat[i][j] = "J"
                        continuer = True
                    elif j!= m-1 and mat[i][j+1] in ["7", "J","-"]:
                        mat[i][j] = "L"
                        continuer = True
                    elif i != n-1 and mat[i+1][j] in ["L", "J", "|"]:
                        mat[i][j] = "|"
                        continuer = True
                if i != n-1 and mat[i+1][j] in ["L", "J", "|"]:
                    if j !=0 and mat[i][j-1] in ["F", "L", "-"]:
                        mat[i][j] = "7"
                        continuer = True
                    elif j!= m-1 and mat[i][j+1] in ["7", "J","-"]:
                        mat[i][j] = "F"
                        continuer = True
                if j !=0 and mat[i][j-1] in ["F", "L", "-"]:
                    if j!= m-1 and mat[i][j+1] in ["7", "J","-"]:
                        mat[i][j] = "-"
                        continuer = True
                if j == 0 or mat[i][j-1] in ["7", "J", "|", "#"]:
                    if j == m-1 or mat[i][j+1] in ["L", "F", "|", "#"]:
                        mat[i][j] = "|"
                        continuer = True


#for line in mat:
#    print(*line[:10])
val = {"|":2, "-":3, "F":5, "J":13, "L":11, "7":7, ".":0, "#":0}
res = 0
for i in range(n):
    for j in range(m):
        res += val[mat[i][j]]*(i+1+1000*j)
print(res)




