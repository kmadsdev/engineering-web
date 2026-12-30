# Step 2: ten changes, six readers, and who fails how. Run: python3 step2.py
import copy, json
from step1 import READERS, SHOP, lorenz

def put(o, before, key, value):                  # a new key in front of another one
    old = dict(o); o.clear()
    for k, v in old.items():
        if k == before: o[key] = value
        o[k] = v

def sort_keys(o):
    for k in sorted(o): o[k] = o.pop(k)          # taken out and put back at the end, one after the other

def rename(o, a, b):
    old = dict(o); o.clear()
    for k, v in old.items(): o[b if k == a else k] = v

CHANGES = {                                      # each one edits one order, or returns another text
    "a new key at the end":     lambda o: o.update(channel="app"),
    "a new key in the middle":  lambda o: put(o, "total", "tax", 2074),
    "a new status":             lambda o: o.update(status="partially_paid") if o["status"] == "paid" else None,
    "total is called amount":   lambda o: rename(o, "total", "amount"),
    "total and amount":         lambda o: o.update(amount=o["total"]),
    "currency can be null":     lambda o: o.update(currency=None),
    "total as text":            lambda o: o.update(total=str(o["total"])),
    "an id of 20 characters":   lambda o: o.update(id=o["id"] + "W3N8P5HD"),
    "keys sorted by name":      sort_keys,
    "the newest order first":   None,            # only the list changes
}

def right(name, o, paid, newest):                # what each reader should answer, typed by hand and not taken from it
    status = o["status"]
    return {"abel": 12990, "finn": "SHIP" if paid else "wait", "helper": (o["id"], status, 12990),
            "dilnoza": (o["id"], status, 12990), "lorenz": newest,
            "tourist": (12990, status if status in ("open", "paid") else "see the shop")}[name]

def try_out(change, reader):
    orders = copy.deepcopy(SHOP)
    if change: [change(o) for o in orders]
    newest, worst = orders[-1]["id"], "fine"
    if not change: orders.reverse()
    for o in orders:
        paid = o["status"] == "paid"
        text = json.dumps(orders if reader is lorenz else o, separators=(",", ":"))
        try: answer = reader(text)
        except Exception: worst = "stops" if worst == "fine" else worst; continue
        if answer != right(reader.__name__, o, paid, newest): worst = "WRONG"      # and nobody is told
    return worst

if __name__ == "__main__":
    print(f"{'':25}" + "".join(f"{r.__name__:>9}" for r in READERS))
    for name, change in CHANGES.items():
        print(f"{name:25}" + "".join(f"{try_out(change, r):>9}" for r in READERS))
