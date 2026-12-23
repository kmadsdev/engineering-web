# Exercise 1: a coaster that's only good for a while. Run: python3 answer1.py
import json, time
from step2 import Coaster, pack, unpack

class Dated(Coaster):
    def __init__(self, secret, seconds, clock=time.time):
        super().__init__(secret); self.seconds, self.clock = seconds, clock
    def save(self, cookie, cart):
        text = pack(b'{"alg":"HS256"}') + "." + pack(json.dumps({"cart": cart, "exp": int(self.clock()) + self.seconds}).encode())
        return text + "." + self.sign(text)
    def load(self, cookie):
        cart = super().load(cookie)             # first the signature, then what it says
        if json.loads(unpack(cookie.split(".")[1]))["exp"] <= self.clock(): raise ValueError("too old")
        return cart

now = [1_000]
waiter = Dated("garden-key", 900, lambda: now[0])
cookie = waiter.save(None, {"glass": 1})
for now[0] in (1_899, 1_900):
    try: print(now[0] - 1_000, "s later:", waiter.load(cookie))
    except ValueError as error: print(now[0] - 1_000, "s later:", error)
