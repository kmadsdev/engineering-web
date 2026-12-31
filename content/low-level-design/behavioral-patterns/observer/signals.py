# Signals in 40 lines: reading a value subscribes to it.
# Run: python3 signals.py
reader = []                                  # who is calculating at the moment

class State:
    def __init__(self, value): self.value, self.users = value, set()
    def get(self):
        if reader:                           # somebody reads me while calculating: I write that down
            self.users.add(reader[-1]); reader[-1].uses.add(self)
        return self.value
    def set(self, value):
        if value != self.value:
            self.value = value
            for user in list(self.users): user.mark()

class Computed(State):
    def __init__(self, rule):
        super().__init__(None)
        self.rule, self.uses, self.stale, self.runs = rule, set(), True, 0
    def mark(self):                          # pushed at once: only the word "stale", no value
        if not self.stale:
            self.stale = True
            for user in list(self.users): user.mark()
    def get(self):                           # pulled later: the value, when somebody wants it
        if self.stale:
            for source in self.uses: source.users.discard(self)
            self.uses = set()                # the subscriptions of last time end here
            reader.append(self)
            try: self.value, self.runs, self.stale = self.rule(), self.runs + 1, False
            finally: reader.pop()
        return super().get()

if __name__ == "__main__":
    cm, van = State(15), State("on the shore")
    people = Computed(lambda: cm.get() >= 10)
    stop = Computed(lambda: cm.get() < 10)
    sign = Computed(lambda: "CLOSED" if stop.get() else "WELCOME" if people.get() else "??")
    imre = Computed(lambda: f"van {van.get()}" if people.get() else "stays at home")
    print(sign.get(), "|", imre.get(), "| van has", len(van.users), "listener")
    cm.set(8)
    print("after cm.set(8), before anybody reads:", sign.runs, "calculation of the sign")
    print(sign.get(), "|", imre.get(), "| van has", len(van.users), "listeners |", sign.runs, "calculations of the sign")
