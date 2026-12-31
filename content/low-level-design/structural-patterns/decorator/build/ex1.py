"""Exercise 1: a ticket is taken back. Which order notices it?"""
import step3
from shared import SWAPPED, cache_by_ticket
from step2 import World, play
from step3 import LAYERS, ORDER, stack


def after_the_ticket_ends(order):
    families = dict(step3.FAMILIES)
    try:
        world = World()
        call = stack(order, world, dict(LAYERS, cache=cache_by_ticket))
        before, _ = play(call, world)
        del step3.FAMILIES["gaspar"]                  # from now on his ticket is worth nothing
        return before, play(call, world)[0]
    finally:
        step3.FAMILIES.update(families)


if __name__ == "__main__":
    for order in (ORDER, SWAPPED):
        before, after = after_the_ticket_ends(order)
        print(f"{' > '.join(order)}: {before}, then {after}")
    assert after_the_ticket_ends(ORDER)[1] == "please log in"
    assert after_the_ticket_ends(SWAPPED)[1] == "page of /fatou/today"
