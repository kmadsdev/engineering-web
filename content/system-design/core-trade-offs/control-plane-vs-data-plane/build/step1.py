"""A proxy that answers from a table in its memory. Run: python3 step1.py"""

table = {"version": 1, "routes": {"/cart": "cart-v1", "/pay": "pay-v1"}}


def answer(path):
    pool = table["routes"].get(path)          # one look into memory, nobody is asked
    if pool is None:
        return 404, "no such route"
    return 200, f"sent to {pool.lower()}"


if __name__ == "__main__":
    for path in ["/cart", "/pay", "/cart", "/hats"]:
        print(path, *answer(path))
