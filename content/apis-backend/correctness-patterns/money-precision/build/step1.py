# Two ways to lose money, in 12 lines. Run: python3 step1.py
print("1. Numbers that the computer can't hold")
print("   0.1 + 0.2        =", 0.1 + 0.2)
print("   0.1 + 0.2 == 0.3 =", 0.1 + 0.2 == 0.3)
print("   int(19.99 * 100) =", int(19.99 * 100), "cents")

print("2. A division that leaves a rest, in whole cents")
box = 1000                                  # 10.00 euros
each = box // 3                             # // cuts off what's behind the point
print("   three times", each, "=", 3 * each, "-> on the table:", box - 3 * each)
each = each + 1
print("   three times", each, "=", 3 * each, "-> missing in the box:", 3 * each - box)
