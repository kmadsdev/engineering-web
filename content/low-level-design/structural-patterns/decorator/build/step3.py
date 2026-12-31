"""Step 3: the login check and the cache. Now the order decides what a layer gets to see."""
import sys

from step2 import ERROR, SILENCE, FINE, Failed, World, limit, play, retry

FAMILIES = {"gaspar": "/fatou", "ines": "/leo"}


class Refused(Exception):
    """No valid ticket. Another try won't help."""


def login(inner, world):
    def layer(ticket, path):
        world.asked += 1                 # one question to the login service, 20 ms
        world.wait(20)
        if ticket not in FAMILIES:
            raise Refused("please log in")
        return inner(ticket, FAMILIES[ticket] + path)      # "/today" becomes "/fatou/today"
    return layer


def cache(inner, world):
    kept = {}

    def layer(ticket, path):
        if path not in kept:             # its key is the path, as it arrives here
            kept[path] = inner(ticket, path)
        return kept[path]
    return layer


def count(inner, world):
    def layer(ticket, path):
        start, works = world.now, False
        try:
            result = inner(ticket, path)
            works = True
            return result
        finally:                         # also when it fails or is cut off
            world.notes.append((works, world.now - start))
    return layer


LAYERS = {"count": count, "login": login, "cache": cache, "retry": retry, "limit": limit}
ORDER = ("count", "login", "cache", "retry", "limit")      # from the outside to the inside


def stack(order, world, layers=LAYERS):
    call = world.server
    for name in reversed(order):         # the innermost is put on first
        call = layers[name](call, world)
    return call


VISITS = [("gaspar", "/today", [ERROR, SILENCE, FINE]),    # fails twice, works the third time
          ("gaspar", "/today", []),                        # the same page once more
          ("ines", "/today", []),                          # another family
          ("nobody", "/today", []),                        # not logged in
          ("gaspar", "/photos", [SILENCE] * 3)]            # the server stays silent


def run(order, layers=LAYERS, visits=VISITS):
    world = World()
    call, rows = stack(order, world, layers), []
    for ticket, path, plan in visits:
        world.plan, world.calls, world.asked = list(plan), 0, 0
        result, ms = play(call, world, ticket, path)
        rows.append((ticket, path, result, ms, world.asked, world.calls))
    return rows, world.notes


if __name__ == "__main__":
    order = tuple(sys.argv[1:]) or ORDER
    if sorted(order) != sorted(LAYERS):
        sys.exit(f"Name each layer once, from the outside to the inside: {' '.join(ORDER)}")
    print(" > ".join(order), "> server")
    rows, notes = run(order)
    for ticket, path, result, ms, asked, calls in rows:
        print(f"  {ticket:6} {path:7} {ms:5} ms  login {asked}  server {calls}  {result}")
    print("the counter noted:", ", ".join(f"{'ok' if works else 'no'} {ms}" for works, ms in notes))
