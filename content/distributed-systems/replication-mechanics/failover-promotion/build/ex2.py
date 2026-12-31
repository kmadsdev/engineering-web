# Exercise 2: how many takeovers a year fit into 99.99 %?
budget = 0.0001 * 365 * 24 * 3600
for name, seconds in (("automatic, 15 s", 15), ("a human in the office, 5 min", 300), ("a human at night, 30 min", 1800)):
    print(f"{name:<30} {budget / seconds:>6.1f} takeovers a year")
print(f"The whole year has {budget / 60:.1f} minutes.")
