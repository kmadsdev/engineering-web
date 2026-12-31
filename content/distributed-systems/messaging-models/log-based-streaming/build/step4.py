# Step 4: a table made from the book. The new clerk starts at the first line and gets the same table as everybody else.
import json, tempfile
from step1 import week
from step2 import Book

def fold(table, lines):                            # the sick list: who has what. "well" takes a name off it
    for number, text in lines:
        kind, *words = text.split()
        if kind == "crew" and "~" not in text:
            who, what = words
            if what == "well":
                table["sick"].pop(who, None)
            else:
                table["sick"][who] = what
        table["next"] = number + 1
    return table

if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as folder:
        book, evening = Book(folder + "/812.log", 812), {"sick": {}, "next": 812}
        for day in range(5):
            for text in week()[day * 8:day * 8 + 8]:
                book.append(text)
            evening = fold(evening, book.read(evening["next"]))
            print(["Mon", "Tue", "Wed", "Thu", "Fri"][day], "the sick list", evening)
            if day == 2:
                photograph = json.dumps(evening)   # list and line number together
        clerk = fold({"sick": {}, "next": 812}, book.read(812))
        print("the new clerk, from line 812:", clerk)
        rest = fold(json.loads(photograph), book.read(json.loads(photograph)["next"]))
        print("Wednesday's list and the lines after it:", rest)
        assert clerk == rest == evening
        tuesday = [line for line in book.read(820) if line[0] < 828]
        print("Tuesday's lines alone, Monday's are gone:", fold({"sick": {}, "next": 820}, tuesday))
        storms = [number for number, text in book.read(812) if text.startswith("storm")]
        print("a question nobody had asked before, the storms:", storms)
