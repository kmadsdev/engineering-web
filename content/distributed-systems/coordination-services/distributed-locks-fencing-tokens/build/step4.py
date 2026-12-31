# Step 4: a job that reads the file, adds a line and writes it back. A wakes up between B's read and B's write.
# Run: python3 step4.py          the number comes only with the write
#      python3 step4.py show     B shows its number before it reads
import sys
from step3 import CheckingStore


def play(show_first):
    store = CheckingStore()
    store.write("file-42", ["118"], 32)             # yesterday's owner

    def begin(me, number):
        if show_first:
            print(f"{me} shows {number}: {store.show('file-42', number)}")
        lines = store.read("file-42")
        print(f"{me} reads {lines}")
        return lines

    def finish(me, number, lines, new):
        print(f"{me} writes {lines + [new]} with {number}: {store.write('file-42', lines + [new], number)}")

    seen_by_a = begin("A", 33)                      # A reads and falls asleep. Its time runs out
    seen_by_b = begin("B", 34)                      # B is the owner now, and reads
    finish("A", 33, seen_by_a, "A's line")          # A wakes up
    finish("B", 34, seen_by_b, "B's line")
    return store.read("file-42")


if __name__ == "__main__":
    print("file 42:", play(show_first="show" in sys.argv[1:]))
