print(sum((1 if sum(abi[2][i]*int(abi[1][i]) for i in range(6)) <= int(abi[0][0])*int(abi[0][1]) else 0) if (abi := (list(map(int, t[0].split("x"))), t[1].split(" "), [7, 5, 7, 7, 6, 7]) if (t := line.split(": ")) else None) else None for line in open(__import__("sys").argv[1]).read().strip().split("\n\n")[-1].split("\n")))

    
