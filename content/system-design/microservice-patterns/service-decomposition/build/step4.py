# Step 4: join what changes together, and hold the result against other cuts.  Run: python3 step4.py
from step3 import SHOP, quiet, saleor

def crossing(found, services):
    """How many changes need more than one service?"""
    home = {m: i for i, s in enumerate(services) for m in s}
    return sum(len({home[m] for m in c}) > 1 for c in found)

def join(found, modules):
    """Start with a service per module. Join the two that save the most crossings, again and again."""
    services = [frozenset([m]) for m in modules]
    yield services
    while len(services) > 1:
        tries = [[s for s in services if s not in (a, b)] + [a | b]
                 for i, a in enumerate(services) for b in services[i + 1:]]
        services = min(tries, key=lambda t: (crossing(found, t), sorted(map(sorted, t))))
        yield services

CUTS = {"catalog | the rest": [{"product", "attribute"}],
        "catalog | delivery | the rest": [{"product", "attribute"}, {"warehouse", "shipping"}],
        "checkout | order | the rest": [{"checkout"}, {"order"}],
        "a service per module": [{m} for m in SHOP]}

def layer(path):                             # the same changes by kind of work: the door here, rules and tables there
    name = path.split("/")[-1]
    return ("door/" if path.startswith("graphql/") else "rules/") + name if name in SHOP else None

if __name__ == "__main__":
    kept = quiet(saleor())
    print(f"{len(kept)} changes\nservices  crossing  share  largest service has")
    for services in join(kept, SHOP):
        n, big = crossing(kept, services), max(services, key=len)
        print(f"{len(services):8} {n:9} {n / len(kept):6.1%}  {len(big):2} modules")
        if len(services) == 5:
            five = services
    print("\nThe five:", " | ".join(" + ".join(sorted(s)) for s in sorted(five, key=len, reverse=True)))
    print("\ncut                             services  crossing  share")
    for name, parts in CUTS.items():
        rest = set(SHOP) - set().union(*parts)
        services = parts + ([rest] if rest else [])
        n = crossing(kept, services)
        print(f"{name:31} {len(services):8} {n:9} {n / len(kept):6.1%}")
    split = [c for c in saleor(layer) if len({m.split('/')[1] for m in c}) <= 5]
    assert len(split) == len(kept)           # both cuts are held against the same changes
    n = sum(len({m.split("/")[0] for m in c}) > 1 for c in split)
    print(f"{'by layers: door | rules':31} {2:8} {n:9} {n / len(split):6.1%}")
