# Exercise 1: from 6 to 8 nodes, one after the other or at once. How many slots move?
from step1 import SIX, node_of
from step2 import add_node, short_rule
seven = add_node(SIX)
eight = add_node(seven)
at_once = sum(short_rule(s, 6) != short_rule(s, 8) for s in range(16384))
where = lambda the_list: {s: n for n, slots in the_list.items() for s in slots}
a, b, c = where(SIX), where(seven), where(eight)
print("list, 6 to 7 to 8: moves", sum(a[s] != b[s] for s in a) + sum(b[s] != c[s] for s in a),
      "- slots that moved twice:", sum(a[s] != b[s] and b[s] != c[s] for s in a))
print("list, 6 to 8 at once would need", round(16384 * 2 / 8))
print("short rule, 6 to 8:", at_once)
