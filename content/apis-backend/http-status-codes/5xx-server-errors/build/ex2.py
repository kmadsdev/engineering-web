# Exercise 2: Mr. Pham repeats too, and nobody told Lotte. Run: python3 ex2.py
import time
from step1 import SECOND, Gateway, Service, Store, depot
from step2 import blind
from step3 import CarefulStore

class EagerGateway(Gateway):                               # tries every silent call a second time by itself
    patience = 14                                          # 14 s for each of the two, so that both fit into Lotte's patience
    def forward(self, method, body=None):
        say, said = self.say, []
        self.say = lambda *answer: said.append(answer); super().forward(method, body); self.say = say
        if said: super().forward(method, body)

for store in (Store, CarefulStore):
    calls = []
    class Counted(store):
        def write(self, slip): calls.append(slip); return super().write(slip)
    book, port = depot("slow", 42, Service, EagerGateway, Counted)
    blind(port); time.sleep(45 * SECOND)
    print(f"{store.__name__:13} calls to Ole {len(calls)}, cupboards {len(book.book)}")
    assert (len(calls), len(book.book)) == ((4, 4) if store is Store else (3, 1))
