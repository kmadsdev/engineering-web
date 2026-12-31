# Every order of four steps, with one memory for all. Run: python3 step1.py
GINNY = [("write", "jars", 42), ("write", "flag", 1)]
FERNANDA = [("read", "flag"), ("read", "jars")]

def every_order(ginny, fernanda, memory, seen):
    if not ginny and not fernanda:
        yield dict(seen)
    for left, right, step in ((ginny[1:], fernanda, ginny[:1]), (ginny, fernanda[1:], fernanda[:1])):
        for kind, place, *value in step:         # the next step of one of the two, if there is one
            if kind == "write":
                yield from every_order(left, right, {**memory, place: value[0]}, seen)
            else:
                yield from every_order(left, right, memory, {**seen, place: memory[place]})

if __name__ == "__main__":
    ends = list(every_order(GINNY, FERNANDA, {"jars": 0, "flag": 0}, {}))
    print(len(ends), "orders")
    for flag, jars in ((0, 0), (0, 42), (1, 42), (1, 0)):
        print(f"she sees flag {flag}, jars {jars:2}:  {ends.count({'flag': flag, 'jars': jars})} of them")
