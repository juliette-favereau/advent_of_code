print(*[x for res in [sorted((l.count(i), int(i)) for l in [open(__import__("sys").argv[1]).read().strip().split("\n")] for i in set(l))] for x in (res[-1][1]*res[-2][1]*res[-3][1], res[0][1]*res[1][1]*res[2][1])])

