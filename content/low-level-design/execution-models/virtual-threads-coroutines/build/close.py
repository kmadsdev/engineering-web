# Answer 3: a reader goes home while the box is on the shelf. Run: python3 close.py
def reader(keys, tidy):
    keys.append("map cabinet")
    try:
        yield 20                                # the box is on the shelf
        print("never printed")
    finally:
        if tidy:
            keys.remove("map cabinet")


for tidy in (False, True):
    keys = []
    task = reader(keys, tidy)
    next(task)
    task.close()                                # the box is thrown away, but its "finally" still runs
    print("with a finally that returns the key:" if tidy else "without it:", "keys missing", keys)
