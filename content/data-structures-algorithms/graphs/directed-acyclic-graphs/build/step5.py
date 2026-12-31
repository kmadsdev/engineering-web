"""Step 5: a build tool. It makes files and remembers what they were made from. Run: python3 step5.py"""
import hashlib
import pathlib
import tempfile
from step3 import order
from step4 import cook

RULES = {                                 # target: (what it needs, minutes)
    "batter": (["milk.txt", "flour.txt"], 4), "pancakes": (["batter"], 6), "table": (["cups.txt"], 5),
    "cocoa": (["milk.txt", "cups.txt"], 4), "serve": (["pancakes", "table", "cocoa"], 2)}

def mark(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def build(folder, rules, memory, cooks=2):
    """Makes only what is missing or was made from something else than what lies there now."""
    arrows = [(n, t) for t, (needs, _) in rules.items() for n in needs if n in rules]
    made = []
    good = order(rules, arrows)
    if len(good) < len(rules):
        raise ValueError("a circle holds up: " + ", ".join(t for t in rules if t not in good))
    for target in good:
        needs, path = rules[target][0], folder / target
        for lost in (n for n in needs if not (folder / n).exists()):
            raise ValueError(f"{target} needs {lost}, and nobody makes it")
        now = [mark(folder / n) for n in needs]
        if path.exists() and memory.get(target) == now:
            continue
        path.write_text(target + "(" + ", ".join((folder / n).read_text() for n in needs) + ")")
        memory[target] = now
        made.append(target)
    minutes = {t: rules[t][1] if t in made else 0 for t in rules}
    return made, cook(minutes, arrows, cooks)[0]

if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as name:
        folder, memory = pathlib.Path(name), {}
        for source in ("milk", "flour", "cups"):
            (folder / (source + ".txt")).write_text(source)
        def show(what):
            made, minutes = build(folder, RULES, memory)
            print(f"{what}: {', '.join(made) or 'nothing to do'} ({minutes} minutes)")
        show("first run")
        show("second run")
        (folder / "milk.txt").write_text("fresh milk")
        show("new milk")
        (folder / "cups.txt").write_text("blue cups")
        show("other cups")
        print((folder / "serve").read_text())
