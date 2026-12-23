"""Exercise 4: who needs whom in order to start? Run: python3 ex_circle.py"""

needs = {"proxies": ["control program"], "control program": ["store", "login"], "store": ["network"],
         "login": ["names (DNS)"], "names (DNS)": ["network"], "network": [], "remote access": ["login", "network"]}


def order(needs):
    """The order in which everything can start, or the circle that prevents it."""
    done, way = [], []
    def visit(x):
        if x in done:
            return None
        if x in way:
            return way[way.index(x):] + [x]
        way.append(x)
        for y in needs[x]:
            if circle := visit(y):
                return circle
        way.pop(); done.append(x)
    for x in needs:
        if circle := visit(x):
            return "circle: " + " needs ".join(circle)
    return "order: " + ", ".join(done)


print(order(needs))
needs["names (DNS)"] = ["proxies"]                       # somebody puts the name servers behind the proxies
print(order(needs))
assert order(needs).startswith("circle")
