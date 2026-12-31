# Step 2: the boards are three servers now. All times in ms. A server that's closed doesn't answer.
WAY, STORE = 0.3, 0.9                       # one way through the network, and to store something safely

class Copy:
    def __init__(self, name, number=7, words="17:00", closed=(0, 0)):
        self.name, self.closed = name, closed
        self.notes = [(-1, number, words)]                       # (stored at, number, words)

    def is_open(self, t):
        return not self.closed[0] <= t < self.closed[1]

    def put(self, t, number, words):
        """Store a note that arrives at t. Returns when it's safe, or None if nobody is there."""
        if not self.is_open(t):
            return None
        self.notes.append((t + STORE, number, words))
        return t + STORE

    def see(self, t):
        """The note with the highest number that is stored at t."""
        return max((n, w) for stored, n, w in self.notes if stored <= t) if self.is_open(t) else None

def write(copies, t, number, words, need):
    """Send to all copies at once. Done with the yes number `need`, None if there are too few."""
    stored = [c.put(t + WAY, number, words) for c in copies]
    yes = sorted(s + WAY for s in stored if s is not None)
    return yes[need - 1] if len(yes) >= need else None

def ask(copies, t):
    """Ask these copies. Returns the time of the last answer and all answers."""
    return t + 2 * WAY, [(c, c.see(t + WAY)) for c in copies]

def three():
    return Copy("A"), Copy("B"), Copy("C", closed=(0, 60_000))   # C, the bakery, is closed for a minute

if __name__ == "__main__":
    a, b, c = three()
    print(f"Ferran's note 8 is done at {write([a, b, c], 0, 8, '18:00', need=2):.1f} ms")
    for who, asked in [("Ulla", [c]), ("Dev", [b, c])]:
        t, answers = ask(asked, 60_000)                          # a minute later, C is open again
        print(f"{who:5} asks {' + '.join(x.name for x in asked):6}", *(f"{x.name} has {n}: {w}." for x, (n, w) in answers),
              f"Believes {max(answer for _, answer in answers)[1]}")
