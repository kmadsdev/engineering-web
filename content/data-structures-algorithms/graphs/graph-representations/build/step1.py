"""Step 1: the same keys as pairs, as a grid and as cards."""
KEYS = [(3, 6), (0, 4), (7, 2), (2, 0), (6, 5), (3, 1),
        (1, 3), (4, 6), (0, 1), (2, 5), (6, 7), (3, 4)]    # (3, 6): in flat 3 hangs a key of flat 6
FLATS = 8

def grid(n, pairs):
    squares = [[0] * n for _ in range(n)]
    for u, v in pairs:
        squares[u][v] = 1
    return squares

def cards(n, pairs):
    rows = [[] for _ in range(n)]
    for u, v in pairs:
        rows[u].append(v)
    return rows

if __name__ == "__main__":
    for u, row in enumerate(grid(FLATS, KEYS)):
        print(u, "".join(".x"[square] for square in row), cards(FLATS, KEYS)[u])
    print("who has a key of flat 2?", [u for u in range(FLATS) if 2 in cards(FLATS, KEYS)[u]])
