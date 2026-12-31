# Exercise 2: a fifth name for the sheet. No store has to change, and one may do better.
from step1 import BlobStore
from step5 import MemoryStore

def exists(self, key):                           # the default: slow, but true for every store
    self.fetched = getattr(self, "fetched", 0) + 1
    try: self.get(key); return True
    except KeyError: return False
BlobStore.exists = exists                        # in the real file it would stand inside the class

class QuickStore(MemoryStore):                   # its own way: looks at the name, not at the bytes
    def exists(self, key): return key in self.blobs

for store in MemoryStore(), QuickStore():
    store.put("avatar/42", bytes(18_000))
    answers = store.exists("avatar/42"), store.exists("avatar/43")
    print(f"{type(store).__name__:12}{answers}  {getattr(store, 'fetched', 0)} fetches")
