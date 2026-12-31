"""Exercise 1: 300 pupils, each names 40 friends."""
n, m = 300, 300 * 40
print("matrix", n * ((n + 7) // 8), "bytes, strip", 4 * (n + 1) + 4 * m, "bytes")
print("the matrix wins above", (n * ((n + 7) // 8) - 4 * (n + 1)) // 4, "edges, here are", m)
