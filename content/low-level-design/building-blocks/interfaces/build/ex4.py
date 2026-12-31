# Exercise 4: the server does the work, and every third answer gets lost on the way back.
import time
from step3 import Handler, Server
from step1 import BlobStore
from step4 import CHECKS, report
from step5 import HttpStore, MemoryStore

class Forgetful(Handler):
    def answer(self, status, body=b""):
        self.server.count = getattr(self.server, "count", 0) + 1
        if self.server.count % 3 == 0: self.close_connection = True      # hangs up without a word
        else: super().answer(status, body)

class Silent(Handler):                           # does the first job, then says nothing for a while
    def answer(self, status, body=b""):
        self.server.count = getattr(self.server, "count", 0) + 1
        if self.server.count > 1: return super().answer(status, body)
        time.sleep(0.5); self.close_connection = True

class RetryStore(BlobStore):                     # again a store: the caller doesn't notice it
    def __init__(self, inner, tries=3): self.inner, self.tries = inner, tries
    def again(self, work, *values):
        for left in reversed(range(self.tries)):
            try: return work(*values)
            except ConnectionError:
                if not left: raise
    def put(self, key, data): self.again(self.inner.put, key, data)
    def get(self, key): return self.again(self.inner.get, key)
    def delete(self, key): self.again(self.inner.delete, key)
    def list(self): return self.again(self.inner.list)

def lossy(wrap):
    def make(check):
        with Server(MemoryStore(), Forgetful) as port: check(wrap(HttpStore(port)))
    return make

report(CHECKS, HttpStore=lossy(lambda store: store), RetryStore=lossy(RetryStore))
server = Server(MemoryStore(), Silent)
with server as port:
    store = HttpStore(port)
    store.line.timeout = 0.1                     # wait for an answer this long, in seconds
    RetryStore(store).put("avatar/42", b"Jo"); tries = server.http.count
    print("silent server:", store.get("avatar/42"), "after", tries, "tries")
