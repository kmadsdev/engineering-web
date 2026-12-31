"""Step 3: the reverse graph, from the same function."""
from step1 import FLATS, KEYS
from step2 import row, strip

def reverse(graph):
    offsets = graph[0]
    n = len(offsets) - 1
    return strip(n, [(v, u) for u in range(n) for v in row(graph, u)])

if __name__ == "__main__":
    back = reverse(strip(FLATS, KEYS))
    print("offsets", *back[0])
    print("holders", *back[1])
    print("who has a key of flat 2?", row(back, 2))
    twice = reverse(back)
    print("reversed twice, every row sorted:", *twice[1])
