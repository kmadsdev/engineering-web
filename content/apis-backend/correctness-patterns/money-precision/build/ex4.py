# Exercise 4: a price of 0.0004 euros per call, 12,345,678 calls in a month
calls, micro = 12_345_678, 400                         # 400 millionths of a euro per call
exact = calls * micro                                  # millionths of a euro
once = (2 * exact + 10_000) // 20_000                  # to cents, once, half goes up
each = calls * ((2 * micro + 10_000) // 20_000)        # to cents, for every call
print("rounded once:", once, "cents, rest", exact - once * 10_000, "millionths")
print("rounded per call:", each, "cents")
