# step1.py, step 1: the questions, how often each comes, and one sum per key. Run: python3 step1.py
SHARDS = 16
QUESTIONS = {                          # times a second, and the columns that the question knows
    "open one order":          (9000, {"order_id", "shop_id"}),
    "newest orders of a shop": (6000, {"shop_id", "created_at"}),
    "my orders, for a buyer":  (2500, {"buyer_id"}),
    "status, link in a mail":  (2000, {"order_id"}),
    "today's sales of a shop": (400,  {"shop_id", "created_at"}),
    "place an order":          (100,  {"order_id", "shop_id", "buyer_id", "created_at"}),
}
KEYS = ["order_id", "buyer_id", "shop_id", "created_at"]


def shards_asked(question, key):
    """How many shards have to work for one question, at most."""
    if question == "place an order":                   # writes the order, and the stock of the shop
        return 1 if key == "shop_id" else 2
    if question == "newest orders of a shop" and key == "created_at":
        return 2                                       # this month, and for a small shop the month before
    return 1 if key in QUESTIONS[question][1] else SHARDS


def total(key, questions=QUESTIONS):
    return sum(rate * shards_asked(q, key) for q, (rate, _) in questions.items())


if __name__ == "__main__":
    print(f"{'shards asked per question':26}{'a second':>9}" + "".join(f"{k:>12}" for k in KEYS))
    for q, (rate, _) in QUESTIONS.items():
        print(f"{q:26}{rate:9,}" + "".join(f"{shards_asked(q, k):12}" for k in KEYS))
    print(f"{'shard queries a second':26}{sum(r for r, _ in QUESTIONS.values()):9,}"
          + "".join(f"{total(k):12,}" for k in KEYS))
    assert total("shop_id") == 9000 + 6000 + 2500 * 16 + 2000 * 16 + 400 + 100 == 87500      # by hand
    assert total("buyer_id") == (9000 + 6000 + 2000 + 400) * 16 + 2500 + 100 * 2 == 281100
