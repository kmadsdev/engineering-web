"""An object from a database gets its number only when it's saved. What does a set say afterwards?"""
import uuid


class Row:
    def __init__(self):
        self.id = None                     # the database gives it, later

    def __eq__(self, other):
        return self is other or isinstance(other, type(self)) and self.id is not None and self.id == other.id


class ByNumber(Row):                       # the usual first try
    def __hash__(self):
        return hash(self.id or 0)          # no number yet counts as 0


class SameForAll(Row):                     # legal: equal objects do have equal hashes
    def __hash__(self):
        return 7


class OnlyTheNumber(SameForAll):           # the same without "or self is other" and without the test for None
    def __eq__(self, other):
        return isinstance(other, type(self)) and self.id == other.id

    __hash__ = SameForAll.__hash__


class OwnNumber(Row):                      # the program gives the number itself, at the start
    def __init__(self):
        self.id = uuid.uuid4()

    def __hash__(self):
        return hash(self.id)


print(f"{'':<14}{'before saving':>14}{'after saving':>14}{'another copy':>14}{'walking':>9}{'two new orders':>16}")
for kind in (ByNumber, SameForAll, OnlyTheNumber, OwnNumber):
    order = kind()
    basket = {order}
    before = order in basket
    if order.id is None:
        order.id = 5018                    # INSERT ... RETURNING id
    copy = kind()                          # the same row, loaded once more
    copy.id = order.id
    print(f"{kind.__name__:<14}{before!s:>14}{(order in basket)!s:>14}{(copy in basket)!s:>14}{(order in list(basket))!s:>9}{len({kind(), kind()}):>16}")
