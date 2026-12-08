#import sys

#lines = list(map(lambda e : e.split(" "), open(sys.argv[1]).read().strip().split("\n")))
#string, taille, start, size = list(lines[0][1]), len(lines[0][1]), (int(lines[1][2]), int(lines[1][2])+100000000000000), int(lines[2][2])

#f = lambda pos: (lambda n, t: (string[pos - 1] if t <= len(string) else f(2 * n - (pos - (t - n)))))(next(n for n in range(0, pos + 1) if taille + n * (n + 1) // 2 >= pos), next(taille + n * (n + 1) // 2 for n in range(0, pos + 1) if taille + n * (n + 1) // 2 >= pos))
#print(*["".join([g(start[k]+i) for i in range(size)]) for k in range(2) for g in [f]])
 
(lambda lines : (lambda string, taille, start, size : print(*["".join(g(start[k] + i) for i in range(size)) for k in range(2) for g in [(lambda self: lambda pos: (lambda n, t: string[pos - 1] if t <= len(string) else self(self)(2 * n - (pos - (t - n))))(next(n for n in range(pos + 1) if taille + n * (n + 1) // 2 >= pos), next(taille + n * (n + 1) // 2 for n in range(pos + 1) if taille + n * (n + 1) // 2 >= pos)))(lambda self: lambda pos: (lambda n, t: string[pos - 1] if t <= len(string) else self(self)(2 * n - (pos - (t - n))))(next(n for n in range(pos + 1) if taille + n * (n + 1) // 2 >= pos), next(taille + n * (n + 1) // 2 for n in range(pos + 1) if taille + n * (n + 1) // 2 >= pos)))]]))(list(lines[0][1]), len(lines[0][1]), (int(lines[1][2]), int(lines[1][2])+100000000000000), int(lines[2][2])))(list(map(lambda e : e.split(" "), open(__import__("sys").argv[1]).read().strip().split("\n"))))

#def g(pos):
#    n = 1
#    t = taille
#    while t < pos:
#        t +=n
#        n+=1
#    n -= 1
#    if t <= len(string):
#        return string[pos-1]
#    else:
#        tmp = t-n
#        diff = pos - tmp
#        npos = n + n - diff
#        return f(npos)

   
