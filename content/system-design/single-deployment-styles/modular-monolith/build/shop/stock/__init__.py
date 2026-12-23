"""The slot of the stock. Whoever wants something from this room asks here."""
from shop.stock import inside


def build(db):
    inside.build(db)

def take(db, item, pieces=1):
    """True if the pieces are yours, False if there aren't enough."""
    return inside.lower(db, item, pieces)

def left(db, item):
    return inside.count(db, item)
