"""Exercise 2: does it help to start at 10,000 instead of 1? Run: python3 ex2.py"""
start, sold = 10_000, 1500                           # orders 10,000 to 11,499
photos = [start + n - 1 for n in (212, 388, 701, 954, 1310)]
print("estimate from the highest number:", round(max(photos) * (1 + 1 / len(photos)) - 1), "- far off")
gap = (max(photos) - min(photos)) / (len(photos) - 1)
print("estimate from the distances:     ", round(max(photos) - min(photos) + 2 * gap - 1), "- the true number is", sold)
monday, next_monday = start + 118, start + 388
print("two orders of the stranger:      ", next_monday - monday - 1, "sold in between, exact as before")
