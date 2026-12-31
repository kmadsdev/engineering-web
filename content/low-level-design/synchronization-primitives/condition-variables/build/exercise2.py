# Exercise 2: Grandpa brings a box with two eggs, and wakes one child or everybody.
from explorer import explore, load

BOX = (("while len(self.eggs) == self.room:", "while len(self.eggs) + len(egg) > self.room:"),
       ("self.eggs.append(egg)", "self.eggs.extend(egg)"))
EVERYBODY = (("self.egg_there.notify()", "self.egg_there.notify_all()"),)

def scene(edits):
    def build():
        Nest = load(("condition.py", "nest.py"), edits)["Nest"]
        nest = Nest(room=2)
        return nest, {"Grandpa": nest.put(["egg 1", "egg 2"]), "Minh": nest.take(), "Linh": nest.take()}
    return build

for words, edits in (("notify", BOX), ("notify_all", BOX + EVERYBODY)):
    states, wrong, story = explore(scene(edits))
    print(f"a box of two eggs, {words}: {wrong or 'nothing goes wrong'} ({states} states)")
