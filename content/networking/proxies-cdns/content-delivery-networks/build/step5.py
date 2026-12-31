# Step 5: a depot between the shops and the origin, a shop that burns down, and a new version.
# Run: python3 step5.py fire, or python3 step5.py purge
import sys
from step1 import NOW, ask
from step4 import Edge, Origin


def world(depot):
    """Vienna, perhaps a depot two streets from it, and two shops in South America."""
    vienna = Origin()
    inside = vienna.port
    store = None
    if depot:
        store = Edge("shield", vienna.port)
        store.places, store.second_time, inside = 1000, False, store.port
    return vienna, store, Edge("GRU1", inside), Edge("EZE1", inside)


def fire():
    for depot in (False, True):
        vienna, store, sao_paulo, buenos_aires = world(depot)
        sao_paulo.places, sao_paulo.second_time = 1000, False
        buenos_aires.places, buenos_aires.second_time = 1000, False
        for shop in (sao_paulo, buenos_aires):         # GRU1 burns down, its visitors go to EZE1
            before = vienna.letters
            for i in range(50):
                ask(shop.port, f"/photo-{i}.jpg")
            print(f"{'with' if depot else 'without':7} a shield: 50 photos through {shop.name}, letters to the origin: {vienna.letters - before}")


def purge():
    for order in ("edge, shield", "shield, edge"):
        vienna, store, shop, _ = world(True)
        shop.second_time = False
        NOW[0] = 0
        ask(shop.port, "/price")
        vienna.version = 2
        NOW[0] = 10
        for name in order.split(", "):
            (shop if name == "edge" else store).drawer.clear()
            ask(shop.port, "/price")                   # somebody asks between the two steps, and after them
        seen = []
        for NOW[0] in (11, 59, 60):
            seen.append(ask(shop.port, "/price").body.decode().split()[-1])
        print(f"purged {order}: version at second 11, 59, 60: {' '.join(seen)}")
        assert seen == (["1", "1", "2"] if order == "edge, shield" else ["2", "2", "2"])


if __name__ == "__main__":
    if sys.argv[1:] not in (["fire"], ["purge"]):
        sys.exit("say: fire, or: purge")
    {"fire": fire, "purge": purge}[sys.argv[1]]()
