"""Bytes of each layout, by formula. Run: python3 sizes.py"""
def matrix(n, m): return n * ((n + 7) // 8)              # one bit per pair of vertices, rows rounded up to bytes
def pairs(n, m): return 8 * m                            # two ids of 4 bytes
def linked(n, m): return 8 * n + 16 * m                  # a pointer per vertex, 16 bytes per edge
def strip(n, m): return 4 * (n + 1) + 4 * m              # offsets and targets

GRAPHS = [("house", 8, 12), ("cooperative", 4_000, 10_000), ("large", 1_000_000, 16_000_000)]
if __name__ == "__main__":
    print(f"{'graph':<13}{'bit matrix':>17}{'edge list':>13}{'linked lists':>14}{'strip':>12}")
    for name, n, m in GRAPHS:
        print(f"{name:<13}{matrix(n, m):>17,}{pairs(n, m):>13,}{linked(n, m):>14,}{strip(n, m):>12,}")
    assert strip(1_000_000, 16_000_000) == 4_000_004 + 64_000_000
    n = 4_000
    even = next(m for m in range(n * n) if strip(n, m) >= matrix(n, m))
    assert even == n * n // 32 - n - 1 == 495_999        # by hand: 4 (n + 1) + 4 m = n n / 8
    print(f"cooperative: the matrix is smaller above {even:,} keys, {even / n:.1f} per flat, {100 * even / n / n:.2f} % of all squares")
