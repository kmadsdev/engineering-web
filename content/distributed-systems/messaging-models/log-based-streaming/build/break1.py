# Break it: line 821 can't be read. stop: Dr. Amadi waits in front of it. sheet: she copies it onto a sheet and goes on.
import sys, tempfile
from step1 import week
from step2 import Book, Bookmark

def note(sick, seen, number, text):                          # one line about one person
    who, what = text.split()[1:]                             # raises an error if a word is missing
    if "~" in text:
        raise ValueError("line %d can't be read: %s" % (number, text))
    if number > seen.get(who, 0):                            # an older line never overwrites a newer one
        sick[who], seen[who] = what, number

def visit(book, bookmark, sick, seen, sheet, way):
    for number, text in book.read(bookmark.get()):
        try:
            if text.startswith("crew"):
                note(sick, seen, number, text)
        except ValueError as error:
            if way == "stop":
                return str(error)
            sheet.append((number, text))
        bookmark.put(number + 1)
    return "reads to the end"

if __name__ == "__main__":
    way = sys.argv[1] if len(sys.argv) > 1 else "stop"
    with tempfile.TemporaryDirectory() as folder:
        book, bookmark = Book(folder + "/812.log", 812), Bookmark(folder, "doctor", 812)
        sick, seen, sheet = {}, {}, []
        for day in range(5):
            for text in week()[day * 8:day * 8 + 8]:
                book.append(text)
            result = visit(book, bookmark, sick, seen, sheet, way)
            waiting = max(0, book.next - bookmark.get() - 1) if way == "stop" else 0
            print(["Mon", "Tue", "Wed", "Thu", "Fri"][day], result + ".", waiting, "lines wait behind it. She knows:", sick)
        for number, text in sheet:
            print("on the sheet:", number, text)
            note(sick, seen, number, "crew Maja worse")      # Osman remembers what he wrote
            print("repaired on Friday, and still:", sick)
