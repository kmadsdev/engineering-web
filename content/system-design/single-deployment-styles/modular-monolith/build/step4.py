# Step 4: a note instead of a call. Run: python3 step4.py
import tempfile
from shop import open_house, orders, shipping
from step1 import show

def deliver(db, send):
    """The courier: hands over each open note, and crosses it off only after that."""
    for order, address in orders.open_notes(db):
        send(order, address)
        orders.note_done(db, order)

if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as folder:
        db = open_house(folder)
        print("order 6001:", orders.place_with_note(db, 6001, "key rack", "Mill Lane 4"))
        show(db)

        def dies(order, address):
            shipping.prepare(db, order, address)
            raise KeyboardInterrupt                # handed over, but not crossed off
        try:
            deliver(db, dies)
        except KeyboardInterrupt:
            print("the courier fell over after handing over. Notes still open:", len(orders.open_notes(db)))
        deliver(db, lambda order, address: shipping.prepare(db, order, address))
        print("the courier went again. Notes still open:", len(orders.open_notes(db)))
        show(db)
        db.close()
