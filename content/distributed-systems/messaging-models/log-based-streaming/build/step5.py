# Step 5: two ships, two books. The name of the ship decides which book, so each ship keeps its order.
import tempfile, zlib
from step2 import Book

class Topic:
    def __init__(self, folder, partitions):
        self.books = [Book("%s/%d.log" % (folder, p)) for p in range(partitions)]

    def append(self, key, text):
        p = zlib.crc32(key.encode()) % len(self.books)       # the same key always gives the same book
        return p, self.books[p].append(key + ": " + text)

if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as folder:
        topic = Topic(folder, 2)
        for key, text in [("Borealis", "our engine is broken"), ("Aurora", "we come and help"), ("Aurora", "we tow the Borealis"),
                          ("Borealis", "we are being towed"), ("Aurora", "both ships are in Bergen")]:
            print("written: book %d, line %d" % topic.append(key, text), "|", key + ":", text)
        for p, book in enumerate(topic.books):               # one reader takes one book after the other
            for number, text in book.read(0):
                print("   read: book %d, line %d |" % (p, number), text)
        for readers in (1, 2, 3):
            share = [[p for p in range(2) if p % readers == r] for r in range(readers)]
            print("readers:", readers, "their books:", share)
