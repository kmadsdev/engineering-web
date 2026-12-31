"""One afternoon in nanoseconds: the same eight moments, once with the tag hung up too late. Run: python3 timeline.py"""
import sys
LOCK, LOOK, STROLL, ARRIVES, PUT = 10, 5, 400, 100, 10     # ns: lock and unlock together, a look, a log line before the sleep, Grandpa, the egg

def afternoon(late):                           # (time, who, what, eggs, tags on the board, Minh is ...)
    t = LOCK // 2;       yield t, "Minh", "takes the lock", 0, 0, "inside"
    t += LOOK;           yield t, "Minh", "looks: no egg", 0, 0, "inside"
    if not late:         yield t, "Minh", "hangs up his tag", 0, 1, "inside"
    t += LOCK // 2;      yield t, "Minh", "gives the lock back", 0, 0 if late else 1, "on his way"
    g = ARRIVES + LOCK // 2; yield g, "Grandpa", "takes the lock", 0, 0 if late else 1, "on his way"
    g += PUT;            yield g, "Grandpa", "puts the egg in", 1, 0 if late else 1, "on his way"
    g += LOOK;           yield g, "Grandpa", "reads the board: " + ("empty, wakes nobody" if late else "opens Minh's tag"), 1, 0, "on his way"
    g += LOCK // 2;      yield g, "Grandpa", "gives the lock back", 1, 0, "on his way"
    t += STROLL
    if late:
        yield t, "Minh", "hangs up his tag and sleeps", 1, 1, "asleep"
        yield 1_000_000_000, "Minh", "still sleeps, a second later", 1, 1, "asleep"
    else:
        yield t, "Minh", "finds his tag open, doesn't sleep", 1, 0, "on his way"
        t += LOCK // 2;  yield t, "Minh", "takes the lock", 1, 0, "inside"
        t += LOOK;       yield t, "Minh", "looks: an egg. Takes it", 0, 0, "inside"
        t += LOCK // 2;  yield t, "Minh", "gives the lock back", 0, 0, "done"

if __name__ == "__main__":
    for late in (True, False):
        print("the tag is hung up", "after the lock is given back" if late else "before the lock is given back")
        print("           ns  who      eggs  tags  what")
        for t, who, what, eggs, tags, _ in afternoon(late):
            print(f"{t:13,}  {who:8} {eggs:3}  {tags:4}  {what}")
    assert [t for t, *_ in afternoon(False)][-1] == 5 + 5 + 5 + 400 + 5 + 5 + 5 == 430
