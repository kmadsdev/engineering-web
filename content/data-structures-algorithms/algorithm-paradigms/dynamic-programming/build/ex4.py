# The longest stroll that enters no village twice. State: where I am, and where I've been. python3 ex4.py
from functools import lru_cache

def stroll(roads, start, end):          # roads: {village: villages next to it}; returns the villages, or None
    @lru_cache(maxsize=None)
    def longest(here, been):
        if here == end:
            return (end,)
        ways = [longest(there, been | {there}) for there in roads[here] if there not in been]
        ways = [way for way in ways if way]
        return (here,) + max(ways, key=len) if ways else None
    return longest(start, frozenset([start]))

if __name__ == "__main__":
    triangle = {"Harbor": ["Mill", "Chapel"], "Mill": ["Harbor", "Chapel"], "Chapel": ["Harbor", "Mill"]}
    print("Harbor to Chapel:", stroll(triangle, "Harbor", "Chapel"))
    print("Harbor to Mill:  ", stroll(triangle, "Harbor", "Mill"))
