# step3.py, step 3: 16 real databases, and a tenth of a second of Orchard's questions against each key. Run: python3 step3.py
import random
import sqlite3
from step1 import KEYS, QUESTIONS, SHARDS, total
from step2 import shop_shares, slot

ORDERS, BUYERS, DAYS = 40_000, 4_000, 496


def make_orders():
    dice = random.Random(8)
    shops = dice.choices(range(1, 500_001), weights=shop_shares(), k=ORDERS)
    return [(n, shop, dice.randrange(BUYERS), n * DAYS // ORDERS) for n, shop in enumerate(shops)]


def make_questions(orders):
    """2,000 questions in Orchard's mix, each about a real order. Lists are asked by the 20 largest shops."""
    dice = random.Random(63)
    large = [o for o in orders if o[1] <= 20]
    return [(q, dice.choice(large if "shop" in q else orders))
            for q, (rate, _) in QUESTIONS.items() for _ in range(rate // 10)]


class OneKey:
    """Every row goes where its key says. A question without the key goes to all shards."""
    def __init__(self, key):
        self.key = key

    def home(self, n, shop, buyer, day):
        if self.key == "created_at":
            return day * SHARDS // DAYS                               # 31 days on each shard
        return slot({"order_id": f"order:{n}", "buyer_id": f"buyer:{buyer}", "shop_id": f"shop:{shop}"}[self.key]) % SHARDS

    def stock(self, shop, n):
        return slot(f"shop:{shop}") % SHARDS                          # the stock lies with its shop

    def route(self, question, order):
        if question == "today's sales of a shop":
            order = order[:3] + (DAYS - 1,)
        if question == "newest orders of a shop" and self.key == "created_at":
            return list(range(SHARDS - 1, -1, -1))                    # from today backwards, until there are enough
        return [self.home(*order)] if self.key in QUESTIONS[question][1] else list(range(SHARDS))


SQL = {"open one order": ("n = ?", 0), "status, link in a mail": ("n = ?", 0), "my orders, for a buyer": ("buyer = ?", 2),
       "newest orders of a shop": ("shop = ?", 1), "today's sales of a shop": (f"day = {DAYS - 1} AND shop = ?", 1)}


def replay(layout, orders, questions):
    """Fills 16 databases, asks everything, and returns the shard queries a second and all answers."""
    shards = [sqlite3.connect(":memory:") for _ in range(SHARDS)]
    for db in shards:
        db.execute("CREATE TABLE orders (n INTEGER PRIMARY KEY, shop INT, buyer INT, day INT)")
        db.execute("CREATE TABLE stock (shop INT, sold INT)")
        db.execute("CREATE INDEX by_shop ON orders (shop, n)")
        db.execute("CREATE INDEX by_buyer ON orders (buyer, n)")
    for order in orders:
        shards[layout.home(*order)].execute("INSERT INTO orders VALUES (?, ?, ?, ?)", order)
    asked, answers, new = [0] * SHARDS, [], ORDERS
    for question, order in questions:
        if question == "place an order":
            row, new = (new, order[1], order[2], DAYS - 1), new + 1
            places = {layout.home(*row), layout.stock(order[1], row[0])}
            shards[layout.home(*row)].execute("INSERT INTO orders VALUES (?, ?, ?, ?)", row)
            shards[layout.stock(order[1], row[0])].execute("INSERT INTO stock VALUES (?, 1)", (order[1],))
            for s in places:
                asked[s] += 1
            continue
        where, column = SQL[question]
        enough = 3 if question == "newest orders of a shop" else 10 ** 9
        rows = []
        for s in layout.route(question, order):
            asked[s] += 1
            rows += shards[s].execute(f"SELECT n FROM orders WHERE {where} ORDER BY n DESC LIMIT {enough}", (order[column],))
            if getattr(layout, "key", "") == "created_at" and len(rows) >= enough:
                break
        answers.append(sorted(rows, reverse=True)[:enough])
    return [a * 10 for a in asked], answers


if __name__ == "__main__":
    orders = make_orders()
    questions = make_questions(orders)
    first = None
    print(f"{len(orders):,} orders, {len(questions):,} questions = 0.1 s of Orchard")
    print("key           measured   step 1 says   busiest shard")
    for key in KEYS:
        asked, answers = replay(OneKey(key), orders, questions)
        first = first or answers
        assert answers == first, "every key has to give the same answers"
        assert sum(asked) <= total(key)
        print(f"{key:12}{sum(asked):10,}{total(key):14,}{max(asked):16,}")
