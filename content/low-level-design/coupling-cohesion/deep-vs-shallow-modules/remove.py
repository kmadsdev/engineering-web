# Three ways to cross out something that may be gone already.
import os
import pathlib
import tempfile


def raises(path):
    os.remove(path)


def looks_first(path, meanwhile=lambda: None):
    if os.path.exists(path):
        meanwhile()                                 # another program runs exactly here
        os.remove(path)


def gone_afterwards(path):
    pathlib.Path(path).unlink(missing_ok=True)


def result(function, *values):
    try:
        function(*values)
        return "fine"
    except OSError as error:
        return type(error).__name__


with tempfile.TemporaryDirectory() as folder:
    wish = os.path.join(folder, "418")

    def fresh():
        open(wish, "w").close()

    print(f"{'':<17}{'is there':<10}{'is gone':<19}gone between look and act")
    for function in raises, looks_first, gone_afterwards:
        fresh()
        there = result(function, wish)
        gone = result(function, wish)
        if function is looks_first:
            fresh()
            between = result(looks_first, wish, lambda: os.remove(wish))
        else:
            between = "there's no between"
        print(f"{function.__name__:<17}{there:<10}{gone:<19}{between}")
    fresh()
    gone_afterwards(os.path.join(folder, "481"))    # a slip of the pen: 481 for 418
    print("after gone_afterwards('481'), 418 is", "still there, and nobody was told" if os.path.exists(wish) else "gone")
