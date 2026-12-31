# Exercise 3: one store for two shops. A store around a store is again a store, nearly.
from step1 import BlobStore
from step4 import CHECKS, need, report
from step5 import MemoryStore

class ShopStore(BlobStore):
    def __init__(self, inner, shop): self.inner, self.front = inner, shop + "/"
    def put(self, key, data): self.inner.put(self.front + key, data)
    def get(self, key): return self.inner.get(self.front + key)
    def delete(self, key): self.inner.delete(self.front + key)
    def list(self): return [k[len(self.front):] for k in self.inner.list() if k.startswith(self.front)]

def longest_name(s): s.put("n" * 1024, b"Jo"); need(s.get("n" * 1024) == b"Jo", "other bytes")
def name_of_nothing(s):
    try: s.put("", b"Jo")
    except ValueError: return
    raise AssertionError("took an empty name")

def next_to_another_shop(check):
    both = MemoryStore(); ShopStore(both, "b").put("x", b"from b")
    check(ShopStore(both, "a"))
    need(both.get("b/x") == b"from b", "touched the other shop")

report(CHECKS + [longest_name, name_of_nothing], ShopStore=next_to_another_shop)
