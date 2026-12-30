# 25 changes against six readers. Run: python3 map25.py [json | cure]
# The readers are those of build/step1.py. Here each one also sends a request and looks at the status code.
import copy, json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "build"))
from step1 import READERS, SHOP, lorenz
from step2 import CHANGES, put, right
HABITS = {  # which codes count as success, follows a redirect, longest wait in s, largest list it asks for, names itself
    "abel": (None, False, None, None, False), "finn": ({200}, True, 10, None, True), "helper": ({200}, True, 10, None, True),
    "dilnoza": ({200}, True, 10, None, True), "lorenz": ({200}, True, 10, 500, True),
    "tourist": (set(range(200, 300)), True, 10, None, True)}

def every(f): return dict(edit=f)
MAP = [("Something new", [
    ("a new key at the end", every(CHANGES["a new key at the end"])),
    ("a new key in front of total", every(CHANGES["a new key in the middle"])),
    ("total and amount, both sent", every(CHANGES["total and amount"])),
    ("a new status, partially_paid", every(CHANGES["a new status"]))]),
  ("Something gone", [
    ("currency is no longer sent", every(lambda o: o.pop("currency"))),
    ("currency can be null", every(CHANGES["currency can be null"])),
    ("total is called amount", every(CHANGES["total is called amount"]))]),
  ("Another form", [
    ("total as text, \"12990\"", every(CHANGES["total as text"])),
    ("total as 12990.0", every(lambda o: o.update(total=float(o["total"])))),
    ("a total above 2^31", dict(edit=lambda o: o.update(total=3_000_000_000), total=3_000_000_000)),
    ("an id of 20 characters", every(CHANGES["an id of 20 characters"])),
    ("status in capitals, PAID", every(lambda o: o.update(status=o["status"].upper()))),
    ("dates with +00:00 for Z", every(lambda o: o.update(created_at=o["created_at"].replace("Z", "+00:00")))),
    ("everything inside data", dict(wrap=True))]),
  ("Never promised", [
    ("keys sorted by name", every(CHANGES["keys sorted by name"])),
    ("spaces and line breaks", dict(indent=2)),
    ("the newest order first", dict(newest_first=True)),
    ("12 s instead of 0.08 s", dict(seconds=12))]),
  ("Same bytes, new meaning", [
    ("total is now without tax", dict(edit=lambda o: o.update(total=10916))),
    ("paid: card checked, not charged", dict(money=False))]),
  ("Around the answer", [
    ("301, the address has moved", dict(code=301)),
    ("203 instead of 200", dict(code=203)),
    ("region is now required", dict(needs_region=True)),
    ("a list over 100 is refused", dict(max_list=100)),
    ("clients must name themselves", dict(needs_name=True))])]
OPEN = {"open": "open", "OPEN": "open", "paid": "paid", "PAID": "paid"}

def serve(reader, world, order, orders):         # what the server sends back: a code and a text
    codes, follows, wait, size, named = HABITS[reader.__name__]
    if world.get("needs_region"): return 400, '{"error":"region is missing"}'
    if world.get("needs_name") and not named: return 403, '{"error":"who are you?"}'
    if world.get("max_list") and size and size > world["max_list"]: return 400, '{"error":"at most 100"}'
    if world.get("code") == 301 and not follows: return 301, ""
    body = (orders[::-1] if world.get("newest_first") else orders) if reader is lorenz else order
    if world.get("wrap"): body = {"data": body}
    text = json.dumps(body, indent=world.get("indent"), separators=None if world.get("indent") else (",", ":"))
    return (200 if world.get("code") in (None, 301) else world["code"]), text

def outcome(world, reader):
    orders = copy.deepcopy(SHOP)
    if "edit" in world: [world["edit"](o) for o in orders]
    codes, follows, wait, size, named = HABITS[reader.__name__]
    worst = 0                                    # 0 fine, 1 stops, 2 wrong and nobody is told
    for o in orders:
        code, text = serve(reader, world, o, orders)
        try:
            if wait and world.get("seconds", 0) > wait: raise TimeoutError
            if codes and code not in codes: raise ValueError(code)
            answer = reader(text)
        except Exception: worst = max(worst, 1); continue
        paid = OPEN.get(o["status"]) == "paid" and world.get("money", True)
        truth = right(reader.__name__, o, paid, orders[-1]["id"])
        total = world.get("total", 12990)        # the true total with tax, whatever is sent
        swap = lambda x: total if x == 12990 else x
        truth = tuple(map(swap, truth)) if isinstance(truth, tuple) else swap(truth)
        if not world.get("money", True) and isinstance(truth, tuple) and o["status"] == "paid":
            truth = tuple("not paid" if x == "paid" else x for x in truth)
        if answer != truth: worst = 2
    return worst

def table(): return [(group, name, [outcome(world, r) for r in READERS]) for group, rows in MAP for name, world in rows]

if __name__ == "__main__":
    rows, words = table(), ["fine", "stops", "WRONG"]
    if sys.argv[1:] == ["cure"]:                 # an order paid in part, told to old clients in three ways
        for name, more in (("the new status", dict(status="partially_paid")), ("open", {}), ("open, and a new key", dict(payment="partial"))):
            text = json.dumps({**SHOP[0], **more}, separators=(",", ":"))
            for reader in READERS:
                if reader is lorenz: continue    # looks at no status
                try: answer = str(reader(text))
                except Exception as e: answer = f"stops: {e}"
                print(f"{name:20} {reader.__name__:8} {answer}")
        sys.exit()
    if sys.argv[1:] == ["json"]: print(json.dumps(rows)); sys.exit()
    print(f"{'':33}" + "".join(f"{r.__name__:>8}" for r in READERS))
    for i, (group, name, cells) in enumerate(rows, 1):
        print(f"{i:2} {name:30}" + "".join(f"{words[c]:>8}" for c in cells))
    for n, word in ((1, "stops"), (2, "WRONG"), (0, "fine")):
        print(f"{word:33}" + "".join(f"{sum(r[2][k] == n for r in rows):8}" for k in range(6)))
    assert len(rows) == 25
    print("changes that hurt nobody:", sum(not any(r[2]) for r in rows), "of 25")
    cells = [c for r in rows for c in r[2]]
    print("of", len(cells), "cells:", cells.count(1), "stop,", cells.count(2), "are wrong and silent")
