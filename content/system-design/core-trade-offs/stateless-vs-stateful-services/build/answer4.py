# Exercise 4: a book that only takes entries from the newest cook. Run: python3 answer4.py
class Book:
    def __init__(self): self.owner, self.entries = 0, []
    def take(self): self.owner += 1; return self.owner              # a higher number for each new cook
    def write(self, owner, entry):
        if owner != self.owner: return "refused"
        self.entries.append(entry); return "yes"

book = Book()
ivo = book.take()
print("Ivo, number", ivo, " turns steak 1:", book.write(ivo, "steak 1"))
dora = book.take()                              # Ivo doesn't hear of it
print("Dora, number", dora, "turns steak 2:", book.write(dora, "steak 2"))
print("Ivo, number", ivo, " turns steak 3:", book.write(ivo, "steak 3"))
