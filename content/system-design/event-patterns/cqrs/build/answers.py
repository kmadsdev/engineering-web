"""Answers to the exercises. python3 answers.py season | versions | friday"""
import sys

def season():                                                   # exercise 2: the counting board remembers whom it has counted
    import sqlite3
    db = sqlite3.connect(":memory:")
    db.executescript("CREATE TABLE season (customer_id INTEGER PRIMARY KEY, orders INTEGER); CREATE TABLE counted (order_id INTEGER PRIMARY KEY);")
    def count(order_id, customer_id):
        with db:                                                # one transaction: the note and the stroke
            if db.execute("INSERT INTO counted VALUES (?) ON CONFLICT DO NOTHING", (order_id,)).rowcount:
                db.execute("INSERT INTO season VALUES (?, 1) ON CONFLICT (customer_id) DO UPDATE SET orders = orders + 1", (customer_id,))
    for order_id in (1, 2, 3, 3, 4, 2, 5): count(order_id, 88213)
    print("events seen: 7, orders counted:", db.execute("SELECT orders FROM season").fetchone()[0])
    assert db.execute("SELECT orders FROM season").fetchone()[0] == 5

def versions():                                                 # exercise 3: shipped arrives before paid
    arriving = [(1, {"status": "placed"}), (3, {"status": "shipped", "tracking": "MA-204-118"}), (2, {"status": "paid", "paid_at": "20:21"})]
    def as_it_comes(card, waiting, version, facts): card.update(facts, version=version)
    def newer_only(card, waiting, version, facts):
        if version > card.get("version", 0): card.update(facts, version=version)
    def in_order(card, waiting, version, facts):
        waiting[version] = facts                                # keep it until its turn has come
        while card.get("version", 0) + 1 in waiting:
            v = card.get("version", 0) + 1
            card.update(waiting.pop(v), version=v)
    for rule in (as_it_comes, newer_only, in_order):
        card, waiting = {}, {}
        for version, facts in arriving: rule(card, waiting, version, facts)
        print(f"{rule.__name__:12}{card}")
    assert card == {"status": "shipped", "tracking": "MA-204-118", "paid_at": "20:21", "version": 3}

def friday():                                                   # exercise 4: two projectors, each with half of the orders
    arrive, one = 1_000_000 / 86400 * 10 * 4, 400
    for n in (1, 2):
        print(f"{n} projector(s): {arrive / n:.0f} events/s for each, {arrive / n / one:.0%} busy, backlog grows by {max(0, arrive - n * one):.0f}/s")

if __name__ == "__main__":
    {"season": season, "versions": versions, "friday": friday}[sys.argv[1]]()
