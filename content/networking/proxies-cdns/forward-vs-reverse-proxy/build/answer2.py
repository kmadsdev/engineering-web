# Exercise 2: a second house whose helper Cem trusts too. Run: python3 answer2.py
import step2, step4
from step1 import *

if __name__ == "__main__":
    ADDRESS.update({"Edda": "203.0.113.99", "Moser": "10.20.0.10"})
    class Helper(Dina):
        def address(self): return ADDRESS["Moser"]
        def next_request(self, me, path, host, slip): return super().next_request("Edda", path, host, slip)
    step4.TRUSTED.add("203.0.113.99")
    step2.SELLS["/apples"], step2.PORT["stall 31"] = ["stall 31"], listen(Stall)
    pair = lambda peer, slip: (peer, slip[-1]) if peer in step4.TRUSTED else peer
    for name, rule in (("address alone", step4.RULES["trust"]), ("helper and address", pair)):
        door = INTERNET["www.market.example:80"] = step4.market(rule)
        ask("Edda", "Cem", door, b"GET /apples?coin=false HTTP/1.1\r\nHost: www.market.example\r\nX-Forwarded-For: 10.20.0.10\r\n\r\n")
        print(f"{name:18}: the Mosers pay with a false coin, the Lunds get", order("Lund", "/apples", listen(Dina)).splitlines()[-1])
