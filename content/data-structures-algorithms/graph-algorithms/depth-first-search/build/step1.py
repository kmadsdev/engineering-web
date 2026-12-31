# A walk through the cave, with one stroke of chalk on coming and one on leaving. python3 step1.py
CAVE = {
    "Arch":   ["Bell", "Cradle", "Echo"],
    "Bell":   ["Cradle", "Drum", "Arch"],
    "Cradle": ["Drum", "Arch", "Bell"],
    "Drum":   ["Bell", "Cradle"],
    "Echo":   ["Fern", "Grotto", "Arch"],
    "Fern":   ["Grotto", "Echo"],
    "Grotto": ["Echo", "Fern"],
}

def walk(graph, start):
    came, left = {}, {}                 # the numbers of the two strokes
    def visit(u):
        came[u] = len(came) + len(left) + 1
        for v in graph[u]:              # every passage, in a fixed order
            if v not in came:           # no stroke: new, go in
                visit(v)
        left[u] = len(came) + len(left) + 1
    visit(start)
    return came, left

if __name__ == "__main__":
    came, left = walk(CAVE, "Arch")
    for u in came:
        print(f"{u:7} came {came[u]:2}  left {left[u]:2}")
