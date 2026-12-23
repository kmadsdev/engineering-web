"""Step 3: where's my order? The same half second twice, on a clock that we move by hand."""
import sys
from step1 import open_book, place, ship
from step2 import BOARD, list_from_board, project, reached

def own_from_book(db, customer_id, seq):                        # this customer's orders that have changed since the board's checkpoint
    return db.execute("""SELECT order_id, customer_id, status FROM orders o WHERE customer_id = ?
        AND EXISTS (SELECT 1 FROM events e WHERE e.order_id = o.order_id AND e.seq > ?) ORDER BY order_id DESC""", (customer_id, seq)).fetchall()

def my_orders(db, customer_id, at_least=0):                     # at_least: the number that the customer's last command got
    here = reached(db)                                          # the checkpoint first, then the rows. Never the other way round
    rows = [r[:3] for r in list_from_board(db, customer_id)]
    if here >= at_least:
        return rows, "board"
    own = own_from_book(db, customer_id, here)
    return own + [r for r in rows if r[0] not in {o[0] for o in own}], "board + own order from the book"

def half_second(remember):
    db = open_book()
    db.executescript(BOARD)
    db.execute("INSERT INTO events VALUES (9000, 1, 'Older', '{}')")
    project(db)
    say = lambda ms, text: print(f"{ms:4} ms  {text}")
    seq = place(db, 7431882, 88213, 5881, [4711, 120034, 88])
    say(0, f"the order is saved as line {seq}, the board has reached {reached(db)}")
    say(21, f"the phone shows \"thank you\"" + (f" and keeps the number {seq}" if remember else ""))
    say(100, "the customer taps \"my orders\"")
    for ms in (120, 420):
        if ms == 420:
            say(300, "the projector asks for new lines")
            project(db)
            say(304, f"row and checkpoint are saved, the board has reached {reached(db)}")
            say(400, "the customer pulls the list down again")
        rows, source = my_orders(db, 88213, seq if remember else 0)
        say(ms, f"the list is read ({source}): {[r[0] for r in rows] or 'nothing'}")
        say(ms + 21, "the phone shows it: " + ("there it is" if rows else "where's my order?"))
        assert bool(rows) == (remember or ms == 420)
    seq = ship(db, 7431882, "MA-204-118")                       # the board still says "placed": one row, with the status of the book
    assert my_orders(db, 88213, seq)[0] == [(7431882, 88213, "shipped")]
    assert my_orders(db, 4, seq)[0] == []                       # somebody else's number shows nobody's orders

if __name__ == "__main__":
    half_second(remember="remember" in sys.argv)
