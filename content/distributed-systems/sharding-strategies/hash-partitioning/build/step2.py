# Step 2: a seventh node joins. The short rule divides by the number of nodes, the list gives away a few slots.
from step1 import SIX, node_of, slot

def short_rule(s, nodes):                   # the remainder, and remainder 0 is the last node
    return s % nodes or nodes

def add_node(the_list):                     # the new node takes the last slots of each old one
    slots = sum(len(s) for s in the_list.values())
    share, extra = divmod(slots, len(the_list) + 1)
    new, taken = {}, []
    order = sorted(the_list, key=lambda n: -len(the_list[n]))   # the longest lists keep the odd slot
    keep = {n: share + (i < extra) for i, n in enumerate(order)}
    for n, own in the_list.items():
        new[n], taken = own[:keep[n]], taken + own[keep[n]:]
    return {**new, len(the_list) + 1: taken}

SEVEN = add_node(SIX)
if __name__ == "__main__":
    by_rule = sum(short_rule(s, 6) != short_rule(s, 7) for s in range(16384))
    by_list = len(SEVEN[7])
    print(f"short rule: {by_rule:6} of 16384 slots change their node, {by_rule / 16384:.1%}")
    print(f"list:       {by_list:6} of 16384 slots change their node, {by_list / 16384:.1%}")
    print("slots per node with the list:", *[len(s) for s in SEVEN.values()])
    for key in "cart:42", "cart:43", "cart:44":
        s = slot(key)
        print(f"{key}: short rule {short_rule(s, 6)} -> {short_rule(s, 7)}, "
              f"list {node_of(s, SIX)} -> {node_of(s, SEVEN)}")
    assert sorted(sum(SEVEN.values(), [])) == list(range(16384))   # no slot is lost, none has two nodes
