# Step 1: a broker is a file. One line per event, and no line is ever taken out.
import json, os, tempfile

FOLDER = tempfile.mkdtemp(prefix="airport-")
TAPE = os.path.join(FOLDER, "tape.jsonl")

def publish(kind, order, **more):
    name = more.pop("id", f"{kind}-{order}")         # the same event always has the same id
    event = {"id": name, "type": kind, "data": {"order": order, **more}}
    with open(TAPE, "a") as tape:
        tape.write(json.dumps(event) + "\n")
        tape.flush()
        os.fsync(tape.fileno())                # ask for it to be on the disk before we say "done"

def read(start):
    """Every event from number `start` on, each with its number."""
    with open(TAPE) as tape:
        return [(n, json.loads(line)) for n, line in enumerate(tape) if n >= start]

if __name__ == "__main__":
    publish("OrderPlaced", 8412907, customer=88213, cents=7900)
    publish("OrderPlaced", 8412908, customer=4711, cents=2500)
    for n, event in read(0):
        print(n, event)
    print("from number 1 on:", len(read(1)), "event")
