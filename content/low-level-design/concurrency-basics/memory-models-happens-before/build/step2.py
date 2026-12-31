# The same with a pocket (write buffer) for each core. Run: python3 step2.py
import re

def parse(text):                                 # "jars = 42; flag = 1 | r1 = flag; r2 = jars"
    programs = []
    for part in text.split("|"):
        steps = []
        for line in filter(None, (s.strip() for s in part.split(";"))):
            m = re.fullmatch(r"(fence)|([a-z]\w*) = (\w+)( acquire| release| seq_cst)?", line)
            if not m: raise ValueError(f"can't read the step '{line}'")
            fence, left, right, order = m.groups()
            note = lambda word: re.fullmatch(r"r[0-9]+", word)   # r1, r2 ... are private notes, other names are memory
            if fence: steps.append(("fence", "", "", ""))
            elif note(left) and not note(right) and not right[0].isdigit(): steps.append(("read", right, left, (order or "").strip()))
            elif not note(left) and (note(right) or re.fullmatch(r"[0-9]+", right)): steps.append(("write", left, right, (order or "").strip()))
            else: raise ValueError(f"'{line}' is neither a read into a note nor a write into memory")
            if (steps[-1][0], steps[-1][3]) in (("read", "release"), ("write", "acquire")):
                raise ValueError(f"'{line}': acquire belongs to reads, release to writes")
        programs.append(tuple(steps))
    if not 1 <= sum(map(len, programs)) <= 12: raise ValueError("a test has 1 to 12 steps")
    return tuple(programs)

def value(word, notes): return int(word) if word.isdigit() else dict(notes).get(word, 0)
def put(pairs, key, new): return tuple(sorted({**dict(pairs), key: new}.items()))

def one_memory(state):                           # each write lands at once
    programs, pockets, memory, notes = state
    for me, steps in enumerate(programs):
        if not steps: continue
        (kind, place, x, _), rest = steps[0], programs[:me] + (steps[1:],) + programs[me + 1:]
        if kind == "fence": yield rest, pockets, memory, notes
        if kind == "write": yield rest, pockets, put(memory, place, value(x, notes)), notes
        if kind == "read": yield rest, pockets, memory, put(notes, x, dict(memory).get(place, 0))

def pocket(state):                               # a write goes into the pocket first, and lands some time later
    programs, pockets, memory, notes = state
    swap = lambda all, me, new: all[:me] + (new,) + all[me + 1:]
    for me, steps in enumerate(programs):
        mine = pockets[me]
        if mine: yield programs, swap(pockets, me, mine[1:]), put(memory, *mine[0]), notes       # the oldest one lands
        if not steps: continue
        (kind, place, x, order), rest = steps[0], swap(programs, me, steps[1:])
        if kind == "fence" and not mine: yield rest, pockets, memory, notes                     # waits for an empty pocket
        if kind == "write" and (order != "seq_cst" or not mine):
            new = (place, value(x, notes))
            if order == "seq_cst": yield rest, pockets, put(memory, *new), notes
            else: yield rest, swap(pockets, me, mine + (new,)), memory, notes
        if kind == "read":                       # the own pocket first, then the memory
            yield rest, pockets, memory, put(notes, x, dict(memory + mine).get(place, 0))

def results(text, model):
    programs = parse(text)
    todo, met, ends = [(programs, ((),) * len(programs), (), ())], set(), set()
    while todo:
        state = todo.pop()
        if state in met: continue
        met.add(state)
        after = list(model(state))
        todo += after
        if not after: ends.add(tuple(sorted({**dict(state[2]), **dict(state[3])}.items())))
    return ends

def possible(text, wanted, model):               # wanted: {"r1": 1, "r2": 0}
    return any(wanted.items() <= dict(end).items() for end in results(text, model))

BOX = "jars = 42; flag = 1 | r1 = flag; r2 = jars"
LADDER = "a = 1; r1 = b | b = 1; r2 = a"
if __name__ == "__main__":
    for model in (one_memory, pocket):
        print(f"{model.__name__:11} flag up, no jars: {possible(BOX, {'r1': 1, 'r2': 0}, model)!s:6}"
              f" both boxes empty: {possible(LADDER, {'r1': 0, 'r2': 0}, model)}")
