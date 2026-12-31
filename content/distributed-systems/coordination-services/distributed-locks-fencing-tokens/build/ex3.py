# Exercise 3: no lock at all. A write names the version that it was made from.
import sys


class VersionStore:
    def __init__(self):
        self.body, self.version = [], 7

    def read(self):
        return list(self.body), self.version

    def write(self, body, made_from):
        if made_from != self.version:
            return False
        self.body, self.version = body, self.version + 1
        return True


def play(workers):
    store, runs, todo = VersionStore(), 0, [f"line {n}" for n in range(1, workers + 1)]
    while todo:
        begun = [(line, *store.read()) for line in todo]        # all of them start together again
        runs += len(begun)
        todo = [line for line, body, version in begun if not store.write(body + [line], version)]
    assert len(store.body) == workers                           # nothing is lost
    return runs


workers = int(sys.argv[1]) if len(sys.argv) > 1 else 10
runs = play(workers)
assert runs == workers * (workers + 1) // 2
print(f"{workers} workers, {runs} runs, {runs - workers} of them for nothing")
