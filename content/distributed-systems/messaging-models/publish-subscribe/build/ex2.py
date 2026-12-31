# Exercise 2: one reading copy of each issue on the counter, and a bookmark for each reader.
from step3 import fits
from step2 import show

class Counter:
    def __init__(self, keep):
        self.keep, self.first, self.issues, self.marks = keep, 0, [], {}

    def publish(self, subject, issue):
        self.issues.append((subject, issue))
        if len(self.issues) > self.keep:                 # the shelf is short: the oldest goes, read or not
            self.issues.pop(0)
            self.first += 1

    def read(self, name, pattern, start=None):
        mark = self.marks.get(name, self.first if start is None else start)
        missed = max(0, self.first - mark)
        new = self.issues[max(0, mark - self.first):]
        self.marks[name] = self.first + len(self.issues)
        return [i for i in new if fits(pattern, i[0])], missed

counter = Counter(keep=5)
counter.read("June", "crime.night-train")
counter.read("Halloran", "crime.*")
for week, subject, issue in ((0, "crime.inspector-fig", 5), (1, "crime.night-train", 17), (2, "sea.captain-moss", 40),
                             (3, "crime.inspector-fig", 6), (5, "crime.night-train", 18), (6, "sea.captain-moss", 41)):
    counter.publish(subject, issue)
    counter.read("June", "crime.night-train")
print("on the counter:", show(counter.issues))
for name, pattern in (("Halloran", "crime.*"), ("Tove", "crime.night-train")):
    found, missed = counter.read(name, pattern)
    print(f"{name} reads {show(found)}. Gone before their bookmark got there: {missed}")
