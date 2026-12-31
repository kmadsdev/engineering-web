"""Two threads in transfer() of Java 7's HashMap, replayed in a fixed order. python3 ring.py"""
class Node:
    def __init__(self, name, next=None): self.name, self.next = name, next

def chain(node, most=6):
    names = []
    while node and len(names) < most: names.append(node.name); node = node.next
    return " -> ".join(names + (["..."] if node else ["null"]))

def transfer(old, new, who):                 # both nodes go to the same new bucket, new[0]
    e = old[0]
    while e:
        next = e.next
        yield f"{who} reads       e = {e.name}, next = {next.name if next else 'null'}"
        e.next = new[0]
        new[0] = e
        yield f"{who} puts {e.name} first:  {chain(new[0])}"
        e = next

old = [Node("A", Node("B"))]
print("old bucket:             ", chain(old[0]))
table1, table2 = [None], [None]
one, two = transfer(old, table1, "thread 1"), transfer(old, table2, "thread 2")
print(next(one), "  ... and is paused")
for line in two: print(line)
for line in one: print(line)
node, steps = table1[0], 0
while node and node.name != "C" and steps < 1_000_000: node, steps = node.next, steps + 1
print(f"get(C) after {steps:,} steps: still searching")
