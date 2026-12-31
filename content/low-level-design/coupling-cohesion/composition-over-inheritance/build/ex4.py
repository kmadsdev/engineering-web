# Exercise 4: a toy hook. State is found by the order of the calls, as in React.
class Component:
    def __init__(self, render): self.render, self.slots = render, []
    def use_state(self, first):
        if self.at == len(self.slots): self.slots.append(first)
        self.at += 1
        return self.slots[self.at - 1]
    def draw(self, **props):
        self.at = 0
        return self.render(self, **props)

def good(me, named):
    name, score = me.use_state("duck"), me.use_state(7)
    return f"{name}: {score}" if named else f"score {score}"

def bad(me, named):
    if named: name = me.use_state("duck")       # a hook inside an if
    score = me.use_state(7)
    return f"{name}: {score}" if named else f"score {score}"

for render in (good, bad):
    component = Component(render)
    print(f"{render.__name__:5}", component.draw(named=True), "->", component.draw(named=False))
