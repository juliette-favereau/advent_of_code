#apply = lambda n, ins: (lambda nn: nn if nn <= 9999 else n)(n * int(ins[2]) if ins[1] == "*" else n // int(ins[2]) if ins[1] == "/" else int("".join(ins[4] if e == ins[1] else e for e in str(n))) if ins[2] == "-" else int(format(n, "o")) if ins[1] == "o" else n // 10 if ins[1] == "b" else 10 * n + int(ins[1]))

#res2 = set()

#explore = lambda n: ((lambda app : (None if n in res2 else (res2.add(n),[explore(app(n, i)) for i in arr])))(lambda n, ins: (lambda nn: nn if nn <= 9999 else n)(n * int(ins[2]) if ins[1] == "*" else n // int(ins[2]) if ins[1] == "/" else int("".join(ins[4] if e == ins[1] else e for e in str(n))) if ins[2] == "-" else int(format(n, "o")) if ins[1] == "o" else n // 10 if ins[1] == "b" else 10 * n + int(ins[1]))))

#explore(0)
#print(sum(d for d in res2))
#(lambda apply:(lambda res1:print(sum(res1)))({apply(apply(apply(0,i),j),k)for i in arr for j in arr for k in arr}))(lambda n,ins:(lambda nn:nn if nn<=9999 else n)(n*int(ins[2])if ins[1]=="*"else n//int(ins[2])if ins[1]=="/"else int("".join(ins[4]if e==ins[1]else e for e in str(n)))if ins[2]=="-"else int(format(n,"o"))if ins[1]=="o"else n//10 if ins[1]=="b"else 10*n+int(ins[1])))
#(lambda res2:(lambda explore:(explore(explore,0),print(sum(res2))))(lambda self,n:None if n in res2 else(res2.add(n),[self(self,(lambda nn:nn if nn<=9999 else n)(n*int(ins[2])if ins[1]=="*"else n//int(ins[2])if ins[1]=="/"else int("".join(ins[4]if e==ins[1]else e for e in str(n)))if ins[2]=="-"else int(format(n,"o"))if ins[1]=="o"else n//10 if ins[1]=="b"else 10*n+int(ins[1])))for ins in arr])))(set())


(lambda apply, arr, rec:((lambda res1:print(sum(res1)))({apply(apply(apply(0,i),j),k)for i in arr for j in arr for k in arr}),(lambda res2:(lambda explore:(explore(explore,0),print(sum(res2))))(lambda self,n:None if n in res2 else(res2.add(n),[self(self,apply(n,ins))for ins in arr])))(set())))(lambda n,ins:(lambda nn:nn if nn<=9999 else n)(n*int(ins[2])if ins[1]=="*"else n//int(ins[2])if ins[1]=="/"else int("".join(ins[4]if e==ins[1]else e for e in str(n)))if ins[2]=="-"else int(format(n,"o"))if ins[1]=="o"else n//10 if ins[1]=="b"else 10*n+int(ins[1])), open(__import__("sys").argv[1]).read().strip().split(" "), __import__("sys").setrecursionlimit(10_000))

