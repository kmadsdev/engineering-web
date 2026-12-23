"""Step 4: a third context. Books first reads Buying's class directly, then through a translator with a test."""
from collections import namedtuple
from step2 import SHOE, Order, placed

Entry = namedtuple("Entry", "number net_cents vat_cents")


def split(number, gross):                      # 19 % tax is inside the price
    net = round(gross / 1.19)
    return Entry(number, net, gross - net)


def entry_shortcut(order):                     # no border: Books trusts a word of Buying
    return split(order.number, order.total_cents)


def entry_from(note):                          # the translator, and it belongs to Books
    return split(note["order"], note["total_cents"])


def books_test(make_note):
    want, got = Entry(8412907, 6639, 1261), entry_from(make_note(SHOE))
    return "green" if got == want else f"RED: wanted {want.vat_cents} cents of tax, got {got.vat_cents}"


NewOrder = namedtuple("NewOrder", Order._fields + ("gross_cents",))      # Buying keeps the price that Ana agreed to


def placed_kept(order):                        # new inside, but the note says what it always said
    return {**placed(order), "total_cents": order.gross_cents, "net_cents": order.total_cents}


if __name__ == "__main__":
    print("before:            ", entry_shortcut(SHOE))
    SHOE = NewOrder(*SHOE._replace(total_cents=6639), 7900)     # from today total_cents is without tax
    print("after, shortcut:   ", entry_shortcut(SHOE), "<- wrong, and no error")
    print("after, old note:   ", books_test(placed))
    print("after, honest note:", books_test(placed_kept))
