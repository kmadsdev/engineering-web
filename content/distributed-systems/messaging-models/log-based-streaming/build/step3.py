# Step 3: Solveig adds up the fuel. Her telephone rings at line 814, between her sum and her bookmark.
# apart: sum and bookmark are two files. together: one file holds both.
import json, os, subprocess, sys, tempfile
from step1 import week
from step2 import Book, Bookmark, save

def load(folder):
    path = folder + "/fuel.json"                   # 60 tons were on board when this book began
    return json.load(open(path)) if os.path.exists(path) else {"fuel": 60, "next": 812}

def owner(folder, together, rings):
    book, bookmark = Book(folder + "/812.log"), Bookmark(folder, "owner", 812)
    note = load(folder)
    for number, text in book.read(note["next"] if together else bookmark.get()):
        if text.startswith("fuel"):
            note["fuel"] += int(text.split()[1])
        note["next"] = number + 1
        save(folder + "/fuel.json", json.dumps(note))
        if number == 814 and rings:
            print("  line 814 is in the sum, the telephone rings:", note["fuel"], "tons", flush=True)
            os._exit(1)                            # the program is gone, without a word
        if not together:
            bookmark.put(number + 1)

if __name__ == "__main__":
    if len(sys.argv) == 4:
        owner(sys.argv[1], sys.argv[2] == "together", sys.argv[3] == "rings")
        sys.exit()
    for way in ("apart", "together"):
        with tempfile.TemporaryDirectory() as folder:
            book = Book(folder + "/812.log", 812)
            for text in week()[:8]:                # Monday, lines 812 to 819
                book.append(text)
            print(way, flush=True)
            for telephone in ("rings", "silent"):
                subprocess.run([sys.executable, __file__, folder, way, telephone])
            print("  the second visit ends with", load(folder)["fuel"], "tons. Right is 60 + 40 - 6 = 94")
