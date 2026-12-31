# An event that is born inside a step: handled at once, or put in a line until the step is done.
# Run: python3 rtc.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "build"))
from step2 import ARROWS

def run(queue):
    order, line = {"state": "paying"}, []
    def handle(event):
        after = ARROWS.get((order["state"], event))
        print(f"  {event:10} in {order['state']:7}->  {after or 'no arrow, lost'}")
        if after is None: return
        if after == "paid": fire("pack")                 # the action: a full shelf needs no person, pack at once
        order["state"] = after                           # only now the step is done
    def fire(event):
        if queue: line.append(event)
        else: handle(event)
    fire("confirmed")
    while line: handle(line.pop(0))
    return order["state"]

print("at once:"); print("  the end:", run(queue=False))
print("in a line:"); print("  the end:", run(queue=True))
