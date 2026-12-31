# Step 5: readers. Each comes when they like and says a number. If there's nothing new, they wait at the counter for a while.
import sys, tempfile, threading
from step1 import birds, sheet
from step3 import OK, Line, Station


class Patient(Station):
    def limit(self, n):                   # readers get everything below this number
        return self.folders[n].next

    def fetch(self, n, number, wait, who):
        with self.news[n]:
            self.news[n].wait_for(lambda: self.limit(n) > number, wait / 1000)
            return OK, self.limit(n), self.folders[n].read(number, self.limit(n))


class Reader:                             # a consumer: its bookmark is one number, and it keeps it itself
    def __init__(self, port, name):
        self.line, self.name, self.bookmark, self.fetches, self.seen = Line(port), name, 0, 0, []

    def fetch(self, wait=0):
        self.fetches += 1
        _, raw = self.line.ask(b"F", 17, self.bookmark, wait)
        new = [b for b in birds(raw) if b[0] >= self.bookmark]            # the first sheet can begin before the bookmark
        self.seen += new
        self.bookmark += len(new)
        return len(new)


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as home:
        jarle = Patient(home)
        post = Line(jarle.port)
        kerstin, wendell, paper = (Reader(jarle.port, n) for n in ("Kerstin", "Mr. Wendell", "the newspaper"))
        for n in range(4):
            post.ask(b"P", 17, raw=sheet([f"gull {n * 16 + i}" for i in range(16)]))
        print("Mr. Wendell gets", wendell.fetch(), "birds and is up to date")
        print("he asks again and waits 0.3 s in vain:", wendell.fetch(300), "birds")
        waiting = threading.Thread(target=wendell.fetch, args=(20000,))
        waiting.start()                                                   # he's at the counter before the birds are there
        post.ask(b"P", 17, raw=sheet([f"gull {64 + i}" for i in range(16)]))
        waiting.join()
        print(f"he waits again, a sheet comes, and he has it: {len(wendell.seen)} birds after {wendell.fetches} fetches")
        print("Kerstin comes for the first time in the evening:", kerstin.fetch(), "birds in 1 fetch")
        paper.bookmark = 70
        print("the newspaper only wants the end:", paper.fetch(), "birds, the first is", paper.seen[0])
        print("the folder was written once, 5 sheets, and nobody's visit changed it:", jarle.folders[17].next, "birds")
