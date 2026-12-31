# Exercise 5: six copies, two in each of three zones. Writes must survive a zone, reads a zone and one more.
N = 6
for w in range(1, N + 1):
    for r in range(1, N + 1):
        meets = r + w > N and 2 * w > N
        survives = N - 2 >= w and N - 3 >= r
        if meets and survives:
            print(f"W = {w}, R = {r}")
