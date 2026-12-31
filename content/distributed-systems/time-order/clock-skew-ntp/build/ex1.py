# Exercise 1: B drifts by 5 ppm instead of 1. When does the order turn, and how late may the last answer be?
for ppm in (1, 5, 20):
    print(f"{ppm:2d} ppm: the order turns after {29.9e-3 / (ppm * 1e-6) / 3600:5.2f} h")
