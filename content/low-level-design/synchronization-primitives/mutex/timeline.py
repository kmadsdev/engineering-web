"""One evening in nanoseconds: every change of the lock word when Timur comes 100 ns after Rahel. Run: python3 timeline.py"""
SWAP, SECTION, CALL, WAKE = 5, 1000, 200, 5000  # ns: one exchange, one stay, a call that has nothing to do, from the call until the sleeper runs

def evening():
    t, word = 0, 0
    yield 0, word, "Rahel", "arrives"
    t += SWAP; word = 1; yield t, word, "Rahel", "compare-and-swap 0 -> 1: she's in"
    timur = 100 + SWAP; yield timur, word, "Timur", "compare-and-swap fails, he saw 1"
    timur += SWAP; word = 2; yield timur, word, "Timur", "exchange, 2 for 1: now it's red"
    timur += CALL; yield timur, word, "porter", "the word is still 2: Timur sleeps"
    t += SECTION + SWAP; word = 0; yield t, word, "Rahel", "exchange, 0 for 2: free, and it was red"
    yield t + CALL, word, "Rahel", "has called the porter and goes on"
    t += WAKE; yield t, word, "Timur", "runs again"
    t += SWAP; word = 2; yield t, word, "Timur", "exchange, 2 for 0: he's in, red to be safe"
    t += SECTION + SWAP; word = 0; yield t, word, "Timur", "exchange, 0 for 2: free, and it was red"
    yield t + CALL, word, "porter", "nobody sleeps: a call for nothing"

if __name__ == "__main__":
    steps = list(evening())
    print("      ns  word  who     what")
    for t, word, who, what in steps: print(f"{t:8,}  {word:4}  {who:6}  {what}")
    free = [t for t, word, *_ in steps if word == 0]
    assert steps[8][0] - steps[5][0] == WAKE + SWAP == 5005
    print(f"free although somebody wants it: {WAKE + SWAP:,} ns, {(WAKE + SWAP) / SECTION:.1f} times as long as a stay")
