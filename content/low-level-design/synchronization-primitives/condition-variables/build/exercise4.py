# Exercise 4: a gate around the yard. Minh keeps it shut while he sleeps, or he doesn't.
from explorer import Lock, explore, load

def through_the_gate(gate, visit, keeps_it):
    yield "takes the gate"
    yield from gate.acquire()
    if not keeps_it:
        gate.release()                            # only to get through
    yield from visit
    if keeps_it:
        yield "gives the gate back"
        gate.release()

def scene(keeps_it):
    def build():
        nest, gate = load(("condition.py", "nest.py"))["Nest"](), Lock()
        return [nest, gate], {"Minh": through_the_gate(gate, nest.take(), keeps_it),
                              "Grandpa": through_the_gate(gate, nest.put("egg"), keeps_it)}
    return build

for words, keeps_it in (("keep the gate during the visit", True), ("let the gate go first", False)):
    states, wrong, story = explore(scene(keeps_it))
    print(f"{words}: {wrong or 'nothing goes wrong'} ({states} states)")
