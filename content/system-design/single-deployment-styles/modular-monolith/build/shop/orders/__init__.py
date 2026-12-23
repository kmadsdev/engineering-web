"""The slot of the orders. This room may ask two others: stock and shipping."""
from shop import shipping, stock
from shop.orders import inside


def build(db):
    inside.build(db)

def count(db):
    return inside.count(db)

def place(db, order, item, address):
    with db:                                    # leaves with COMMIT, or with ROLLBACK after an error
        db.execute("BEGIN")
        if not stock.take(db, item):
            return "sold out"
        inside.write(db, order, item)
        shipping.prepare(db, order, address)
    return "thank you"

# Step 4: from here on, orders no longer needs shipping
def place_with_note(db, order, item, address):
    with db:
        db.execute("BEGIN")
        if not stock.take(db, item):
            return "sold out"
        inside.write(db, order, item)
        inside.leave_note(db, order, address)   # the same transaction as the order
    return "thank you"

def open_notes(db):
    return inside.open_notes(db)

def note_done(db, order):
    inside.note_done(db, order)
