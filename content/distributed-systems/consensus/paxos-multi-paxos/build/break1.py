# Break it: take out one rule at a time, and look for the shortest way to two values. Run: python3 break1.py [short]
import sys
from step1 import Acceptor, pick
from step3 import Group, test
from step4 import search


class NoPromise(Acceptor):                       # does whatever it's told, however low the number
    def accept(self, n, value):
        self.promised, self.ballot, self.value = max(n, self.promised), n, value
        return ("accepted", n)


class OneNumber(Acceptor):                       # reports the last number it saw, not the one it accepted under
    def prepare(self, n):
        seen = self.promised if self.value else 0
        reply = super().prepare(n)
        return reply if reply[0] == "no" else ("promise", seen, self.value)


class NoFlush(Group):                            # after a restart only the accepted value is there
    def restart(self, i):
        self.voters[i].promised = self.voters[i].ballot


class EmptyDisk(Group):                          # a new notebook under the old name
    def restart(self, i):
        self.voters[i] = Acceptor(self.voters[i].name)


def group(voter=Acceptor, pick=pick):
    return type("Broken", (Group,), {"Voter": voter, "pick": staticmethod(pick)})


RULES = [
    ("caller keeps its own wish", {"pick": "own"}, group(pick=lambda promises, wish: wish)),
    ("caller takes the first value it hears", {"pick": "first"},
     group(pick=lambda promises, wish: next((p[2] for p in promises if p[2]), wish))),
    ("acceptor ignores its promise", {"check": False}, group(NoPromise)),
    ("one number instead of two", {"numbers": 1}, group(OneNumber)),
    ("promise not flushed", {"restart": "no flush"}, NoFlush),
    ("disk lost, name kept", {"restart": "empty disk"}, EmptyDisk),
]


def words(call):
    kind, n, i, told, value = call
    return {"ask": f"{n} asks S{i + 1} ({f'{value} under {told}' if value else 'nothing'})",
            "lost": f"{n} asks S{i + 1} (answer lost)", "tell": f"{n} tells S{i + 1} {value}",
            "restart": f"S{i + 1} restarts", "empty": f"S{i + 1} gets an empty disk"}[kind]


if __name__ == "__main__":
    for name, change, kind in RULES:
        came_from, state = search(**change)
        story = []
        while came_from[state]:
            state, call = came_from[state]
            story.insert(0, words(call))
        hits = test(kind, 3_000)[1]
        print(f"{name}: {len(story)} calls are enough. Random test: {hits} of 3,000 runs")
        for k in range(0, 0 if "short" in sys.argv[1:] else len(story), 4):
            print("    " + ", ".join(story[k:k + 4]))
        assert len(story) > 5
