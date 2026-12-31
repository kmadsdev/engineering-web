# Choosing by two objects: who may share the yard?

class Animal: pass
class Horse(Animal): pass
class Pony(Horse): pass
class Dog(Animal): pass

RULES = {(Horse, Horse): "yes", (Dog, Dog): "yes", (Dog, Horse): "only on a lead"}

def share(a, b):
    found = {}                                      # how far away a rule is -> its answers
    for i, x in enumerate(type(a).__mro__):         # a pony is also a horse: its own kind, then the wider ones
        for j, y in enumerate(type(b).__mro__):
            for pair in ((x, y), (y, x)):           # dog and horse is the same question as horse and dog
                if pair in RULES: found.setdefault(i + j, set()).add(RULES[pair])
    if not found: return "nobody has decided"
    nearest = found[min(found)]                     # the rule that fits most closely
    return nearest.pop() if len(nearest) == 1 else "two rules disagree"

for a, b in ((Horse(), Horse()), (Horse(), Dog()), (Dog(), Pony()), (Dog(), Animal())):
    print(f"{type(a).__name__:6} {type(b).__name__:6} {share(a, b)}")
