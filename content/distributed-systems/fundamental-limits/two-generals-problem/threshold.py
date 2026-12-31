# A plan with n lights in turn and a secret number k between 1 and n - 1, drawn by the first boat and sent
# along with each light. A boat pulls if its level of knowledge is at least k. The fog decides after which
# light everything is swallowed, but it doesn't know k. Run: python3 threshold.py 11
import sys
n = int(sys.argv[1]) if len(sys.argv) == 2 and sys.argv[1].isdecimal() else 11
if not 3 <= n <= 10_001:
    sys.exit("lights: a number from 3 to 10001")

def chances(got):
    """`got` lights arrived. The receiver of the last one has level got, the other boat got - 1."""
    both = torn = 0
    for k in range(1, n):
        pulls = (got >= k) + (got - 1 >= k)
        both += pulls == 2
        torn += pulls == 1
    return both / (n - 1), torn / (n - 1)

table = [chances(got) for got in range(n + 1)]
print(f"{n} lights, k drawn from 1 to {n - 1}")
print("arrived   both pull   torn")
for got in sorted({0, 1, 2, 3, n // 2, n - 1, n}):
    print(f"{got:7} {table[got][0]:11.1%} {table[got][1]:6.1%}")
worst = max(torn for _, torn in table)
print(f"worst fog: torn in {worst:.2%} of the evenings")
assert abs(worst - 1 / (n - 1)) < 1e-12 and table[n] == (1, 0) and table[0] == (0, 0)
chance = [0.9 ** got * (0.1 if got < n else 1) for got in range(n + 1)]
print(f"fog that swallows each light with 10 %: both {sum(c * t[0] for c, t in zip(chance, table)):.1%},",
      f"torn {sum(c * t[1] for c, t in zip(chance, table)):.1%}")
