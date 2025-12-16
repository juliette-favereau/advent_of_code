import sys
from functools import reduce

lines = open(sys.argv[1]).read().strip().split("\n")

res1, res2 = map(sum, zip(*(
    (
        max(int(l[j])*10 + int(l[i]) for i in range(len(l)) for j in range(i)),
        int("".join(
                reduce(
                    lambda acc, c:
                        (
                            acc[0][:-1] + [c],
                            acc[1] - 1
                        )
                        if acc[1] and acc[0] and acc[0][-1] < c
                        else (
                            acc[0] + [c],
                            acc[1]
                        ),
                    l,
                    ([], len(l) - 12)
                )[0][:12]
            ))
    )
    for l in lines if l
)))

print(res1, res2)
