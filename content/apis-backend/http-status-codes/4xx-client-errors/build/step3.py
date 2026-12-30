# Step 3: swap two checks and look through a stranger's eyes. Run: python3 step3.py
import step1
from step1 import GOOD, SHEETS, No, ask, exists, rights, start, state, syntax, version, meaning, who, pace

def exists_for_anybody(r):                                 # the tempting version: find it first ...
    r.sheet = SHEETS.get(r.path.removeprefix("/v1/orders/").removesuffix("/delivery"))
    if not r.sheet: raise No(404, "no-such-order")
    if r.sheet["state"] == "sent back": raise No(410, "sent-back-to-sender")
def owner(r):                                              # ... and ask about the owner later
    if r.sheet["shop"] != r.shop: raise No(403, "not-your-order")

ORDERS = {"right order": step1.WRITE,
          "owner one check later": [who, pace, exists_for_anybody, owner, rights, version, syntax, meaning, state],
          "owner at the very end": [who, pace, exists_for_anybody, version, syntax, meaning, state, owner, rights]}
ORDERS["the same, version guessed"] = ORDERS["owner at the very end"]
TRIED = ["ord_7Q2M9KX4", "ord_3B6R1XC2", "ord_5T8W3NH6", "ord_7Q2M9KX5"]      # waiting, collected, sent back, never existed

if __name__ == "__main__":
    port = start()
    print(f"{'the stranger tries':26}" + "".join(f"{o:>14}" for o in TRIED))
    for name, checks in ORDERS.items():
        step1.WRITE[:] = checks                            # the server reads this list for each request
        seen = {o: '"1"' if "guessed" in name or o not in SHEETS else f'"{SHEETS[o]["version"]}"' for o in TRIED}
        print(f"{name:26}" + "".join(f"{ask(port, 'PATCH', o, 'key_curious', seen[o], GOOD)[0]:>14}" for o in TRIED))
