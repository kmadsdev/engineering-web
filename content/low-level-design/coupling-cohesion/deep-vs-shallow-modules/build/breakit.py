# Break it: the same accidents with both. Each user forgets one thing that they had to know.
import os
import subprocess
import sys
import tempfile

import step1
from step3 import WishBook

CRASH = """
import os, sys
import step1
from step3 import WishBook
if sys.argv[1] == "shallow":
    file, desk = step1.open_desk(sys.argv[2])
    desk.put("418", "birthday cake by six")        # no flush
else:
    WishBook(sys.argv[2]).put("418", "birthday cake by six")
os._exit(1)                                         # the program dies here
"""


def desk_without_load(path):
    file = step1.WishFile(path)
    log = step1.WishLog(file, step1.WishCodec("utf-8"))
    return step1.WishDesk(step1.WishService(step1.WishRepository(log, step1.WishIndex())))


def answer(function, *values):
    try:
        return repr(function(*values))
    except Exception as error:
        return type(error).__name__


def reopen(kind, path):
    return step1.open_desk(path)[1] if kind == "shallow" else WishBook(path)


with tempfile.TemporaryDirectory() as folder:
    here = os.path.dirname(os.path.abspath(__file__))
    for kind in "shallow", "deep":
        path = os.path.join(folder, kind)
        print(kind)
        subprocess.run([sys.executable, "-c", CRASH, kind, path], cwd=here)
        print("  the program dies after put:   ", answer(reopen(kind, path).get, "418"))
        if kind == "shallow":
            file, desk = step1.open_desk(path)
            desk.put("418", "birthday cake by six")
            file.close()
            print("  load forgotten:               ", answer(desk_without_load(path).get, "418"))
        else:
            print("  load forgotten:                can't happen, there's no load")
        path += "2"
        store = reopen(kind, path)
        store.put("212", "no nuts\n418 no cake")   # a wish with a line end in it
        if kind == "shallow":
            store.service.repository.log.file.close()
        print("  a line end inside a wish, 418:", answer(reopen(kind, path).get, "418"))

    path = os.path.join(folder, "torn")             # the deep one, cut at every single byte
    book = WishBook(path)
    book.put("418", "birthday cake by six")
    whole = os.path.getsize(path)
    book.put("212", "Crème brûlée, no nuts")
    with open(path, "rb") as file:
        data = file.read()
    for cut in range(len(data) + 1):
        with open(path, "wb") as file:
            file.write(data[:cut])
        book = WishBook(path)
        assert (book.get("418") is not None) == (cut >= whole), cut
        assert (book.get("212") is not None) == (cut == len(data)), cut
        book.put("305", "taxi at nine")
        assert WishBook(path).get("305") == "taxi at nine", cut
    print(f"the deep one's file cut at {len(data) + 1} places: every whole line is still there")
