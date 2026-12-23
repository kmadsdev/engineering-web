"""Step 1: a wall of 600 drawers in a file, and a counter for the pages that a question opens."""
import random, tempfile

A, B, C = "al be co do fe ga li me no pa", "bri cla dox fen lan mi pro ta vi zo", "cin dol lax mab ril xan"
NAMES = [a + b + c for a in A.split() for b in B.split() for c in C.split()]    # 10 x 10 x 6 = 600 invented names
NAMES[59] = "aspirin"
makers = [f"maker{i % 20 + 1:02}" for i in range(600)]                          # 20 makers with 30 medicines each
random.Random(1).shuffle(makers)
DRAWERS = list(zip(NAMES, makers))
NAME, MAKER = 0, 1                                                              # the two columns of a row

class Wall:
    def __init__(self, rows, order, per_page=20):
        self.order, self.opened, self.file = order, 0, tempfile.TemporaryFile()
        rows = sorted(rows, key=lambda row: row[order])                         # one wall has one order
        self.ends = []                                                          # first and last key of each page, in memory
        for i in range(0, len(rows), per_page):
            page = rows[i:i + per_page]
            self.file.write("\n".join(" ".join(row) for row in page).encode().ljust(1000))
            self.ends.append((page[0][order], page[-1][order]))

    def page(self, n):
        self.opened += 1
        self.file.seek(n * 1000)
        return [tuple(line.split()) for line in self.file.read(1000).decode().split("\n")]

    def find(self, key):                                                        # only pages that can hold the key
        return [row for n, (low, high) in enumerate(self.ends) if low <= key <= high
                for row in self.page(n) if row[self.order] == key]

if __name__ == "__main__":
    wall = Wall(DRAWERS, NAME)
    print(len(DRAWERS), "drawers on", len(wall.ends), "pages, sorted by name")
    print("aspirin:", wall.find("aspirin"), "| pages opened:", wall.opened)
