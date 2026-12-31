# Parnas's index program of 1972, cut in two ways. Both print the same index. Who has to know what?
# Run: python3 kwic.py
import sys
TEXT = "boxes for tea\ntea and cords\n"

class Shared:                                    # the tables, and a list of who touched which one
    def __init__(self):
        self.data, self.users = {}, {}
    def __call__(self, module, table, value=None):
        self.users.setdefault(table, set()).add(module)
        if value is not None:
            self.data[table] = value
        return self.data[table]

# First cut: one module per step of the work. The tables lie in the open. Four characters are packed into one number.
def read(t, text):
    t("input", "text", text)
    line = [ord(c) for c in text] + [0] * (-len(text) % 4)
    t("input", "words", [sum(c << 8 * k for k, c in enumerate(line[i:i + 4])) for i in range(0, len(line), 4)])
    t("input", "lines", [0] + [i + 1 for i, c in enumerate(text) if c == "\n"])

def shift(t):
    words, lines, table = t("shift", "words"), t("shift", "lines"), []
    char = lambda i: chr(words[i // 4] >> 8 * (i % 4) & 255)
    for n in range(len(lines) - 1):
        table += [(n, i) for i in range(lines[n], lines[n + 1]) if i == lines[n] or char(i - 1) == " "]
    t("shift", "shifts", table)

def turned(words, lines, n, i):                  # the line n, beginning at character i
    char = lambda i: chr(words[i // 4] >> 8 * (i % 4) & 255)
    first, end = lines[n], lines[n + 1] - 1
    return "".join(map(char, range(i, end))) + ("" if i == first else " " + "".join(map(char, range(first, i - 1))))

def alphabetize(t):
    words, lines, table = (t("sort", x) for x in ("words", "lines", "shifts"))
    t("sort", "sorted", sorted(table, key=lambda s: turned(words, lines, *s)))

def write(t):
    words, lines, table = (t("output", x) for x in ("words", "lines", "sorted"))
    return [turned(words, lines, *s) for s in table]

def first_cut(text):
    t = Shared()
    read(t, text), shift(t), alphabetize(t)
    return write(t), t.users

# Second cut: one module per decision. Each keeps its table to itself and answers questions.
class Lines:
    def __init__(self, t): self.t = t; t("storage", "lines", []), t("storage", "words", [])
    def add(self, line):                         # packed as in the first cut, but nobody else knows it
        code = [ord(c) for c in line] + [0] * (-len(line) % 4)
        words, lines = self.t("storage", "words"), self.t("storage", "lines")
        lines.append((len(words), len(line)))
        words += [sum(c << 8 * k for k, c in enumerate(code[i:i + 4])) for i in range(0, len(code), 4)]
    def count(self): return len(self.t("storage", "lines"))
    def words(self, n):
        words, (start, length) = self.t("storage", "words"), self.t("storage", "lines")[n]
        return "".join(chr(words[start + i // 4] >> 8 * (i % 4) & 255) for i in range(length)).split()

class Shifts:
    def __init__(self, t, lines):
        self.t, self.lines = t, lines
        t("shifter", "shifts", [(n, w) for n in range(lines.count()) for w in range(len(lines.words(n)))])
    def count(self): return len(self.t("shifter", "shifts"))
    def line(self, s):
        n, w = self.t("shifter", "shifts")[s]
        words = self.lines.words(n)
        return " ".join(words[w:] + words[:w])

class Sorter:
    def __init__(self, t, shifts):
        self.t = t; t("sorter", "sorted", sorted(range(shifts.count()), key=shifts.line))
    def ith(self, i): return self.t("sorter", "sorted")[i]

def second_cut(text):
    t = Shared()
    lines = Lines(t)
    t("input", "text", text)
    for line in text.splitlines():               # the input module: it only knows what the text looks like
        lines.add(line)
    shifts = Shifts(t, lines)
    order = Sorter(t, shifts)
    return [shifts.line(order.ith(i)) for i in range(shifts.count())], t.users

if __name__ == "__main__":
    (one, users1), (two, users2) = first_cut(TEXT), second_cut(TEXT)
    print("\n".join(one))
    assert one == two == ["and cords tea", "boxes for tea", "cords tea and", "for tea boxes", "tea and cords", "tea boxes for"]
    print("\ndecision                     who has to know it, first cut   second cut")
    count = []
    for decision, tables in (("1 format of the input", ["text"]), ("2 all lines in memory", ["words", "lines"]), ("3 four characters a number", ["words", "lines"]),
                             ("4 an index of the shifts", ["shifts", "sorted"]), ("5 sorted once, beforehand", ["sorted"])):
        know = [sorted(set().union(*(users.get(t, set()) for t in tables))) for users in (users1, users2)]
        if decision[0] == "4":
            know[1].remove("sorter")             # its table holds the numbers of shifts, and no places in a line
        count.append(tuple(map(len, know)))
        print(f"{decision:27}  {len(know[0])}: {', '.join(know[0]):27}  {len(know[1])}: {', '.join(know[1])}")
    assert count == [(1, 1), (4, 1), (4, 1), (3, 1), (2, 1)]
