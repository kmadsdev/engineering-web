# Break it: two stores with all four names. One breaks the promise and is caught, the other breaks it where no check looks.
from step4 import CHECKS, in_memory, report
from step5 import MemoryStore

class LazyStore(MemoryStore):                    # says thanks at once and writes when three are waiting
    def __init__(self): super().__init__(); self.waiting = []
    def put(self, key, data):
        self.waiting.append((key, bytes(data)))
        if len(self.waiting) == 3:
            for one in self.waiting: super().put(*one)
            self.waiting = []

class PageStore(MemoryStore):                    # its list ends after 1,000 names, without a word
    def list(self): return super().list()[:1000]

if __name__ == "__main__":
    report(CHECKS, LazyStore=in_memory(LazyStore), PageStore=in_memory(PageStore))
    store = PageStore()
    for i in range(1200): store.put(f"avatar/{i:04}", b"Jo")
    print(f"1200 names put, {len(store.list())} listed")
