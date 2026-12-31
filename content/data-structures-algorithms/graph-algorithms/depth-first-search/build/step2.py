# The import that closes a circle, found with three colors and printed. python3 step2.py
SHOP = {
    "app":      ["basket", "catalog", "email"],
    "basket":   ["catalog"],
    "catalog":  ["discount"],
    "discount": ["basket"],
    "email":    ["format", "greeting"],
    "format":   [],
    "greeting": ["format"],
}
WHITE, GRAY, BLACK = 0, 1, 2            # no stroke, one stroke, two strokes

def find_cycle(graph):
    color = dict.fromkeys(graph, WHITE)
    rope = []                           # the gray vertices, from the start to here
    def visit(u):
        color[u] = GRAY
        rope.append(u)
        for v in graph[u]:
            if color[v] == GRAY:        # our own rope lies there
                return rope[rope.index(v):] + [v]
            if color[v] == WHITE:
                cycle = visit(v)
                if cycle:
                    return cycle
        rope.pop()
        color[u] = BLACK
        return None
    for u in graph:                     # a walk from one start may miss some vertices
        if color[u] == WHITE:
            cycle = visit(u)
            if cycle:
                return cycle
    return None

if __name__ == "__main__":
    print("as it is:           ", " -> ".join(find_cycle(SHOP) or ["no circle"]))
    repaired = {**SHOP, "discount": []}
    print("without that import:", " -> ".join(find_cycle(repaired) or ["no circle"]))
