"""Exercise 4: a strip in which every edge stands once, also if it was written down twice."""
from array import array
from step1 import FLATS, KEYS
from step2 import row, strip
from step3 import reverse

def once(graph):
    offsets, targets = reverse(reverse(graph))             # sorted, so equal ones lie side by side
    new_offsets, new_targets = array("i", [0]), array("i")
    for u in range(len(offsets) - 1):
        for at in range(offsets[u], offsets[u + 1]):
            if at == offsets[u] or targets[at] != targets[at - 1]:
                new_targets.append(targets[at])
        new_offsets.append(len(new_targets))
    return new_offsets, new_targets

messy = strip(FLATS, KEYS + [(7, 2), (3, 4), (3, 4)])
clean = once(messy)
print(len(messy[1]), "edges become", len(clean[1]), "| flat 3:", row(messy, 3), "->", row(clean, 3))
assert clean == reverse(reverse(strip(FLATS, KEYS)))
