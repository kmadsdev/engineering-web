# Step 2: three people read one book, each with a bookmark of their own. An index finds the place of a line.
import bisect, os, tempfile
from step1 import Log, week

def save(path, text):                              # a small file is replaced as a whole, or not at all
    with open(path + ".new", "w") as f:
        f.write(text)
    os.replace(path + ".new", path)

class Book(Log):
    EVERY = 8                                      # one entry in the index for every eighth line

    def __init__(self, path, first=0):
        super().__init__(path, first)
        self.index, position = [], 0
        for number, text, behind in self.scan():
            self.note(number, position)
            position = behind

    def note(self, number, position):
        if number % self.EVERY == 0:
            self.index.append((number, position))

    def append(self, text):
        self.note(self.next, os.path.getsize(self.path))
        return super().append(text)

    def read(self, start, limit=500):
        place = bisect.bisect_right(self.index, (start, float("inf"))) - 1
        position = self.index[place][1] if place >= 0 else 0
        lines, self.passed = [], 0
        for number, text, _ in self.scan(position):
            if number < start:
                self.passed += 1                   # between the entry of the index and the line we want
            elif len(lines) < limit:
                lines.append((number, text))
            else:
                break
        return lines

class Bookmark:                                    # one number in one file: the next line this reader wants
    def __init__(self, folder, name, first):
        self.path, self.first = folder + "/" + name + ".bookmark", first

    def get(self):
        return int(open(self.path).read()) if os.path.exists(self.path) else self.first

    def put(self, number):
        save(self.path, str(number))

if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as folder:
        book, lines = Book(folder + "/812.log", 812), week()
        doctor, insurance = Bookmark(folder, "doctor", 812), Bookmark(folder, "insurance", 812)
        for day in range(5):
            for text in lines[day * 8:day * 8 + 8]:
                book.append(text)
            new = book.read(doctor.get())          # Dr. Amadi comes every evening
            print(["Mon", "Tue", "Wed", "Thu", "Fri"][day], "Dr. Amadi reads", new[0][0], "to", new[-1][0], end="")
            doctor.put(new[-1][0] + 1)
            print(", the insurance's bookmark is at", insurance.get())
        size = os.path.getsize(book.path)
        new = book.read(insurance.get())           # Mr. Pereira comes on Friday
        insurance.put(new[-1][0] + 1)
        print("Fri Mr. Pereira reads", new[0][0], "to", new[-1][0], "and finds", [line for line in new if "storm" in line[1]])
        print("bytes of the book before and after his visit:", size, os.path.getsize(book.path))
        print("line 845:", book.read(845, 1), "with", book.passed, "lines passed instead of", 845 - 812)
