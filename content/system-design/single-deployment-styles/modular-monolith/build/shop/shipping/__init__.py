"""The slot of shipping."""
from shop.shipping import inside


def build(db):
    inside.build(db)

def prepare(db, order, address):
    """Packs one parcel for this order. Asking twice is allowed and packs one."""
    inside.pack(db, order, address)

def parcels(db):
    return inside.count(db)
