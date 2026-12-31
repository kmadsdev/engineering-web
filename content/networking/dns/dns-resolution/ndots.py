# What a pod in Kubernetes asks for one outside name. Run: python3 ndots.py
SEARCH = ["shop.svc.cluster.local", "svc.cluster.local", "cluster.local"]       # /etc/resolv.conf of a pod in "shop"

def questions(name, search=SEARCH, ndots=5):
    first = name.endswith(".") or name.count(".") >= ndots
    longer = [] if name.endswith(".") else [f"{name}.{s}." for s in search]
    order = [name.rstrip(".") + "."] + longer if first else longer + [name + "."]
    asked = []
    for full in order:
        asked += [(full, "A"), (full, "AAAA")]
        if full == name.rstrip(".") + ".":
            break                                # this one exists
    return asked

if __name__ == "__main__":
    for i, (name, kind) in enumerate(questions("www.photos.example"), 1):
        print(f"{i}  {kind:4} {name}")
    print("with a fourth search domain of the machine:", len(questions("www.photos.example", SEARCH + ["corp.example"])))
    print("ndots:2 or a dot at the end:", len(questions("www.photos.example", ndots=2)), len(questions("www.photos.example.")))
    every = 2000 * 4
    print(f"2,000 outside lookups a second without a cache in the program: {every:,} x 2 = {every * 2:,} questions/s instead of 4,000")
