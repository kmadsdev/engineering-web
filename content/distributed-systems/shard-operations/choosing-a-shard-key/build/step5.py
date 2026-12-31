# step5.py, step 5: the slot travels inside the order number, and buyers get a copy of their own. Run: python3 step5.py
from step1 import QUESTIONS, SHARDS, total
from step2 import SLOTS, slot
from step3 import OneKey, make_orders, make_questions, replay
from step4 import slot_of_order, slots_of


def make_id(shop, n):
    return n * SLOTS + slot_of_order(shop, n)          # the last 10 bits are the slot


def shard_of_id(order_id):
    return order_id % SLOTS % SHARDS                   # no shop needed


class Orchard(OneKey):
    def __init__(self):
        self.key = "shop_id"

    def home(self, n, shop, buyer, day):
        return shard_of_id(make_id(shop, n))

    def stock(self, shop, n):                          # a large shop's stock is split by product, here product n // 4
        return slot_of_order(shop, n // 4) % SHARDS

    def route(self, question, order):
        if question in ("open one order", "status, link in a mail"):
            return [shard_of_id(make_id(order[1], order[0]))]
        return [s % SHARDS for s in slots_of(order[1])]


def replay_with_copy(orders, questions):
    """The buyers' copy is a second set of 16 shards by buyer_id. It costs one more write per order."""
    ours = [q for q in questions if q[0] != "my orders, for a buyer"]
    buyers = [q for q in questions if q[0] == "my orders, for a buyer"]
    asked, answers = replay(Orchard(), orders, ours)
    copy, copy_answers = replay(OneKey("buyer_id"), orders, buyers)
    for q, order in ours:
        if q == "place an order":
            copy[slot(f"buyer:{order[2]}") % SHARDS] += 10
    at = len([q for q in questions[:[q[0] for q in questions].index("my orders, for a buyer")]])
    return [a + b for a, b in zip(asked, copy)], answers[:at] + copy_answers + answers[at:]


if __name__ == "__main__":
    orders = make_orders()
    questions = make_questions(orders)
    before, answers = replay(OneKey("shop_id"), orders, questions)
    after, same = replay_with_copy(orders, questions)
    assert answers == same
    assert all(shard_of_id(make_id(s, n)) == Orchard().home(n, s, b, d) for n, s, b, d in orders)
    print(f"shop_id alone            {sum(before):7,} shard queries/s, busiest shard {max(before):6,}")
    print(f"split, slot in ID, copy  {sum(after):7,} shard queries/s, busiest shard {max(after):6,}")
    # the toy's lists come from the 20 largest shops only. With the shares of all 500,000 shops:
    lists = (6000 + 400) * (1 - 0.04 + 0.04 * 4)
    place = 100 * (1 + 0.04 * 3 / 4) + 100                             # order and stock, then the copy
    print(f"the same for Orchard     {9000 + 2000 + 2500 + lists + place:7,.0f} shard queries/s")
    print(f"questions asked          {sum(r for r, _ in QUESTIONS.values()):7,}")
    print(f"order 5000 of shop 1 has the number {make_id(1, 5000)}: "
          f"{make_id(1, 5000)} % 1024 = {make_id(1, 5000) % SLOTS}, % 16 = shard {shard_of_id(make_id(1, 5000))}")
