# Which module knows which: counted before and after the borders. Run: python3 pairs.py [matrix]
import sys

NAMES = ["web", "search", "orders", "shipping", "payments", "catalog", "customers", "stock", "mail"]
AFTER = {"web": "search orders catalog customers stock", "search": "catalog", "orders": "shipping payments catalog customers stock",
         "shipping": "mail", "payments": "mail", "catalog": "", "customers": "", "stock": "", "mail": ""}
BEFORE = {"web": "search orders shipping payments catalog customers stock mail", "search": "web orders catalog stock",
          "orders": "web shipping payments catalog customers stock mail", "shipping": "orders customers stock mail", "payments": "orders customers shipping mail",
          "catalog": "web search stock orders", "customers": "orders payments mail", "stock": "orders catalog shipping", "mail": "orders customers shipping web"}
AFTER, BEFORE = ({a: set(b.split()) for a, b in graph.items()} for graph in (AFTER, BEFORE))

def reach(graph, changed):
    """every module that uses `changed`, directly or through others"""
    seen, todo = set(), [changed]
    while todo:
        name = todo.pop()
        for user in NAMES:
            if name in graph[user] and user not in seen and user != changed:
                seen.add(user)
                todo.append(user)
    return seen

def in_cycle(graph):
    """modules that reach themselves"""
    return [n for n in NAMES if any(n in reach(graph, user) for user in reach(graph, n))]

def tested(graph):
    """for each module: how many of the nine have to be tested after a change in it"""
    return [1 + len(reach(graph, name)) for name in NAMES]

most = len(NAMES) * (len(NAMES) - 1)
assert most == 72
if __name__ == "__main__":
    for title, graph in (("before", BEFORE), ("after", AFTER)):
        pairs = sum(map(len, graph.values()))
        far = tested(graph)
        print(f"{title:6}  {pairs} of {most} pairs = {100 * pairs / most:.0f} %, each knows {pairs / 9:.1f} of the 8 others, {len(in_cycle(graph))} modules in cycles, "
              f"a change concerns {sum(far) / 9:.1f} of 9 modules")
        if sys.argv[1:] == ["matrix"]:
            for a in NAMES:
                print(f"   {a:9} " + " ".join("■" if b in graph[a] else ("\\" if a == b else "·") for b in NAMES) + f"   tested after a change: {far[NAMES.index(a)]}")
