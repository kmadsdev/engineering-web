# Plants one mistake after the other in condition.py and nest.py, and lets the explorer look for it.
import sys
from explorer import FOR_EVER, explore, load

LATE = (("""        self.board.append(tag)
        self.door.release()
""", """        self.door.release()
        self.board.append(tag)
"""),)
IF = (("while not self.eggs:", "if not self.eggs:"),)
NO_LOCK = (("""        with self.door:
            while len(self.eggs) == self.room:
                self.room_there.wait()
            self.eggs.append(egg)
            self.egg_there.notify()
""", """        self.eggs.append(egg)
        self.egg_there.notify()
"""),)
ONE_BOARD = (("self.room_there = Condition(self.door)", "self.room_there = self.egg_there"),)
ALL = (("self.egg_there.notify()", "self.egg_there.notify_all()"), ("self.room_there.notify()", "self.room_there.notify_all()"))

def brings(nest, eggs):
    for egg in range(eggs):
        yield from nest.put(egg)

def eats(nest, eggs):
    for _ in range(eggs):
        yield from nest.take()

def ghost(nest):                                   # wakes somebody although there's no egg
    yield "a wake-up for nothing"
    yield from nest.door.acquire()
    yield from nest.egg_there.notify()
    nest.door.release()

FIRST = (("self.egg_there.notify()", "if len(self.eggs) == 1: self.egg_there.notify()"),)
OWN, PATIENT = ("condition.py", "nest.py"), ("condition.py", "nest.py", "patient.py")
LEAVES = (("                self.egg_there.wait(left)\n",
           "                if not self.egg_there.wait(left): return None\n"),)
FORGETS = (("        if tag in self.board:\n            self.board.remove(tag)\n", ""),)

def gives_up(nest, patience):
    yield from nest.take(patience)

def scene(edits, grandpa, files=OWN, room=1, **children):          # who takes part, and how many eggs each one wants
    def build():
        nest = load(files, edits)["PatientNest" if files == PATIENT else "Nest"](room)
        threads = {"Grandpa": brings(nest, grandpa)}
        for name, eggs in children.items():
            threads[name] = (ghost(nest) if eggs == "ghost" else gives_up(nest, eggs) if files == PATIENT
                             else eats(nest, eggs))
        return nest, threads
    return build

CASES = {
    "late":    ("tag on the board after the door is open", scene(LATE, 1, Minh=1)),
    "nolock":  ("egg put in without the door", scene(NO_LOCK, 1, Minh=1)),
    "if":      ("if instead of while, two children", scene(IF, 2, Minh=1, Linh=1)),
    "ghostif": ("if, one child, one wake-up for nothing", scene(IF, 1, Minh=1, Ghost="ghost")),
    "board":   ("one board for both kinds", scene(ONE_BOARD, 2, Minh=1, Linh=1)),
    "first":   ("notify only if the nest was empty", scene(FIRST, 2, room=2, Minh=1, Linh=1)),
    "leaves":  ("time is up, leaves without a look", scene(LEAVES, 2, PATIENT, Minh=5, Linh=9 * FOR_EVER)),
    "forgets": ("time is up, leaves the tag behind", scene(FORGETS, 2, PATIENT, Minh=5, Linh=9 * FOR_EVER)),
    "right":   ("no mistake, two children", scene((), 2, Minh=1, Linh=1)),
    "ghost":   ("no mistake, one wake-up for nothing", scene((), 1, Minh=1, Ghost="ghost")),
    "all":     ("one board, everybody is woken", scene(ONE_BOARD + ALL, 2, Minh=1, Linh=1)),
    "patient": ("no mistake, one with a limit", scene((), 2, PATIENT, Minh=5, Linh=9 * FOR_EVER)),
}
if __name__ == "__main__":
    if len(sys.argv) > 1:
        if sys.argv[1] not in CASES:
            sys.exit("Name one of these: " + ", ".join(CASES))
        states, wrong, story = explore(CASES[sys.argv[1]][1])
        for number, (who, line) in enumerate(story or (), 1):
            print(f"{number:3}  {who:8} {line}")
        print(f"{states} states, {wrong or 'nothing goes wrong'}")
        sys.exit()
    print("case     what's in the program                       states  steps  what happens")
    for name, (words, build) in CASES.items():
        states, wrong, story = explore(build)
        print(f"{name:8} {words:42} {states:7,}  {len(story) if story else '-':>5}  {wrong or 'nothing goes wrong'}")
