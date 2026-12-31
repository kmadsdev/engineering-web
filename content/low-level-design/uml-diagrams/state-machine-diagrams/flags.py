# Which pictures can six flags show, and which of them can this shop's code really get into?
# Run: python3 flags.py        python3 flags.py count   (the points of the graph)
#      python3 flags.py pay confirmed / cancel pay      (two rows of events side by side)
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "build"))
from step2 import ARROWS, EVENTS

FLAGS = ["paid", "packed", "shipped", "delivered", "canceled", "paying"]

def shop(o, event):
    """The usual code: each line looks right, and no line sees the whole."""
    if event == "pay" and "paid" not in o:           o.add("paying")
    if event == "confirmed":                         o.discard("paying"); o.add("paid")
    if event in ("declined", "timeout"):             o.discard("paying")
    if event == "cancel" and "shipped" not in o:     o.add("canceled")
    if event == "pack" and "paid" in o:              o.add("packed")
    if event == "hand_over" and "packed" in o:       o.add("shipped")
    if event == "deliver" and "shipped" in o:        o.add("delivered")
    if event == "returned" and "shipped" in o:       o.add("canceled")
    return o

def search(only_arrows):
    """All flag pictures reachable from an empty order, each with its shortest row of events."""
    start = (frozenset(), "placed")
    way, todo = {start: []}, [start]
    for node in todo:                                # the list grows while we walk it: nearest first
        flags, state = node
        for event in EVENTS:
            if only_arrows and (state, event) not in ARROWS: continue
            new = (frozenset(shop(set(flags), event)), ARROWS.get((state, event), state))
            if new not in way: way[new] = way[node] + [event]; todo.append(new)
    pictures = {}
    for (flags, _), events in way.items(): pictures.setdefault(flags, events)
    return pictures

def show(flags): return " + ".join(f for f in FLAGS if f in flags) or "(none)"

if __name__ == "__main__":
    meant, real, args = search(True), search(False), sys.argv[1:]
    if args == ["count"]:
        print("flags  possible  reached  meant")
        for n in range(1, len(FLAGS) + 1):
            first = set(FLAGS[:n])
            print(f"{n:5}{2 ** n:10}{len({p & first for p in real}):9}{len({p & first for p in meant}):7}")
    elif args:                                       # one or two rows of events: what the flags say, and what the table says
        rows = [r.split() for r in " ".join(args).split("/")]
        if not {e for r in rows for e in r} <= set(EVENTS): sys.exit("events: " + ", ".join(EVENTS))
        told = []
        for row in rows:
            flags, state, lines = set(), "placed", []
            for event in row:
                shop(flags, event); state = ARROWS.get((state, event), state)
                lines.append(f"{event:10} {show(flags)}")
            told.append(lines + [f"the table: {state}"])
        for i in range(max(map(len, told))): print("  | ".join(f"{(t[i] if i < len(t) else ''):45}" for t in told).rstrip())
    else:
        for p, events in sorted(real.items(), key=lambda x: (len(x[1]), show(x[0]))):
            print(f"{'meant' if p in meant else 'WRONG'}  {show(p):46} {', '.join(events)}")
        print(f"{2 ** len(FLAGS)} pictures are possible, the code gets into {len(real)}, and {len(meant)} are meant.")
