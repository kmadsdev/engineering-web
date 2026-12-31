"""Exercise 4: the tool notices a new recipe too. Run: python3 ex4.py"""
import pathlib
import tempfile
from step3 import order
from step5 import mark

def build(folder, rules, memory):
    made, good = [], order(rules, [(n, t) for t, (needs, _) in rules.items() for n in needs if n in rules])
    if len(good) < len(rules):
        raise ValueError("a circle")
    for target in good:
        needs, recipe = rules[target]
        now = [recipe] + [mark(folder / n) for n in needs]      # the recipe is remembered with the files
        if (folder / target).exists() and memory.get(target) == now:
            continue
        (folder / target).write_text(recipe.format(*[(folder / n).read_text() for n in needs]))
        memory[target] = now
        made.append(target)
    return made

if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as name:
        folder, memory = pathlib.Path(name), {}
        (folder / "milk.txt").write_text("milk")
        rules = {"batter": (["milk.txt"], "stir {}"), "pancakes": (["batter"], "fry {}")}
        print("first run:", build(folder, rules, memory))
        rules["pancakes"] = (["batter"], "bake {}")
        print("new recipe for the pancakes:", build(folder, rules, memory))
        rules["batter"] = (["milk.txt"], "stir {0}")
        print("batter written differently, same result:", build(folder, rules, memory))
