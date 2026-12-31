# Step 1: can this afternoon have happened with one single sign? Try every order.
from itertools import permutations

#        who      from  to   what     value        minutes after 14:00
STORY = [("Reto",   0, 20, "write", "closed"),
         ("Carla",  4,  5, "read",  "closed"),
         ("Yann",  11, 12, "read",  "open")]
EARLY = [("Reto",   0, 20, "write", "closed"),
         ("Yann",   1,  2, "read",  "open"),
         ("Carla",  4,  5, "read",  "closed")]


def one_sign(order, sign="open"):
    """Does every look see what the last change before it wrote?"""
    for who, start, end, what, value in order:
        if what == "write":
            sign = value
        elif value != sign:
            return False
    return True


def real_time(order):
    """Whoever was finished before somebody else began stands before them."""
    return all(later[2] >= earlier[1]
               for i, earlier in enumerate(order) for later in order[i + 1:])


def check(history):
    for order in permutations(history):
        if real_time(order) and one_sign(order):
            return " -> ".join(op[0] for op in order)
    return "NO ORDER FITS"


if __name__ == "__main__":
    print("Yann looks after Carla's call: ", check(STORY))
    print("Yann looks before Reto is done:", check(EARLY))
