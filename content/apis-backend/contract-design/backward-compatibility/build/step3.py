# Step 3: compare two contracts before anybody is hurt. Run: python3 step3.py
import copy
from step1 import SHOP
from step2 import CHANGES

def surprises(sent, known):                      # what can the sender send that the reader doesn't expect?
    for f in list(sent) + [f for f in known if f not in sent]:
        s, k = sent.get(f), known.get(f)
        if k is None: yield "note", f"{f} is new to the reader"
        elif s is None or (k["always"] and not s["always"]):
            if k["always"]: yield "BREAKS", f"{f} can be missing"
        elif s["type"] - k["type"]: yield "BREAKS", f"{f} can be {', '.join(sorted(s['type'] - k['type']))}"
        elif set(s.get("values", [])) - set(k.get("values", [])):
            yield "BREAKS", f"{f} can be {', '.join(sorted(set(s['values']) - set(k['values'])))}"
        elif s.get("max", 0) > k.get("max", 0): yield "BREAKS", f"{f} can have {s['max']} characters, not {k['max']}"

def answer_changed(old, new): return list(surprises(sent=new, known=old))      # the new server writes, old clients read
def request_changed(old, new): return list(surprises(sent=old, known=new))     # old clients write, the new server reads

def contract(orders):                            # the contract, as somebody would write it down from these orders
    fields = {}
    for key in {k: 0 for o in orders for k in o}:
        seen = [o[key] for o in orders if key in o]
        fields[key] = dict(always=len(seen) == len(orders), type={'null' if v is None else type(v).__name__ for v in seen})
        if key == "status": fields[key]["values"] = sorted(set(seen))
        if key == "id": fields[key]["max"] = max(map(len, seen))
    return fields

if __name__ == "__main__":
    blind = 0
    for name, change in CHANGES.items():
        orders = copy.deepcopy(SHOP)
        if change: [change(o) for o in orders]
        found = answer_changed(contract(SHOP), contract(orders))
        blind += not found
        print(f"{name:25}", "; ".join(f"{kind}: {what}" for kind, what in found) or "nothing to report")
    print("changes that the check can't see:", blind)
    text = lambda n, always: dict(type={"str"}, max=n, always=always)
    old, new = dict(note=text(200, False)), dict(note=text(100, False), region=text(2, True))
    print("\nthe same change, asked in both directions")
    print("in a request:", request_changed(old, new))
    print("in an answer:", answer_changed(old, new))
