# Exercise 1: the island throws a coin. It says "new" with probability p, otherwise "old".
print("p     wrong if nobody bought  wrong if somebody did  the worse of both")
worst = []
for tenth in (0, 1, 3, 5, 7, 9, 10):
    p = tenth / 10
    worst.append(max(p, 1 - p))
    print(f"{p:.1f}   {p:21.0%}  {1 - p:21.0%}  {worst[-1]:17.0%}")
assert min(worst) == 0.5
