# Step 1: three books and a board. Whoever asks for line 105 has written everything before it.
class Clerk:
    def __init__(self, name):
        self.name, self.book = name, ["doors open"]   # that's line 0, so lot 1 is line 1
        self.hand = []                                # lines that were received and aren't written yet
        self.board = 1                                # the last number heard from the leader
    def end(self):
        return len(self.book)                         # the next free line

class Partition:
    def __init__(self, leader, followers):
        self.leader, self.followers = leader, followers
        self.in_sync = [leader] + followers
        self.asked = {f: 1 for f in followers}        # all that the leader knows about them
        self.waiting = set()                          # who has asked and got nothing yet
    def sell(self, text):
        self.leader.book.append(text)
        for f in list(self.waiting):
            self.answer(f)
        self.move_board()
    def fetch(self, f):
        f.book += f.hand                              # write down what the last answer brought
        self.asked[f] = f.end()                       # "105, please" = "I have up to 104"
        self.answer(f)
        self.move_board()
    def answer(self, f):
        f.hand = self.leader.book[f.end():]
        if f.hand:                                    # an answer carries the board along
            f.board = self.leader.board
            self.waiting.discard(f)
        else:                                         # nothing new: the question waits
            self.waiting.add(f)
    def move_board(self):
        ends = [self.leader.end() if c is self.leader else self.asked[c] for c in self.in_sync]
        self.leader.board = max(self.leader.board, min(ends))

def evening(lots, make=Partition):
    ragnar, thora, isidor = Clerk("Ragnar"), Clerk("Thora"), Clerk("Isidor")
    p = make(ragnar, [thora, isidor])
    for f in p.followers:
        p.fetch(f)
    for n in range(1, lots + 1):
        p.sell(f"lot {n}")
        for f in p.followers:
            p.fetch(f)
    return p, ragnar, thora, isidor

if __name__ == "__main__":
    p, ragnar, thora, isidor = evening(103)
    print("what happens                  Ragnar  Thora  Isidor  board says")
    def show(what):
        print(f"{what:<30}{ragnar.end() - 1:>6}{thora.end() - 1:>7}{isidor.end() - 1:>8}  sold up to {ragnar.board - 1}")
    show("the evening so far")
    p.sell("lot 104, herring, Basil")
    show("Ragnar writes lot 104")
    p.fetch(thora)
    show('Thora: "105, please"')
    p.fetch(isidor)
    show('Isidor: "105, please"')
    print(f"Thora has {thora.end() - 1} and still believes that the board says {thora.board - 1}.")
