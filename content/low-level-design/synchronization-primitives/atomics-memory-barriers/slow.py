# The last two leave the buffer: the same steps with two words. Run: python3 slow.py
WAY = 100       # ns until Kerem's last write lies in the buffer: his text is in the queue before it (set)
ADD = 2.5       # ns for one step on a number that this core already holds (measured: 2.45)
FETCH = 46      # ns until a number has come over from the other core (set, close to what cost.py sign measures)

def run(word):
    lands = 0 + WAY
    marks = (1 if word == "relaxed" else lands) + ADD                   # release waits until the write has landed
    zero = marks + 0.5 + FETCH + ADD
    look = zero + (0.5 if word == "relaxed" else FETCH)                  # an old copy is at hand, a new one is fetched
    given = look + 3
    steps = [(0, "Kerem", "writes dirty = 1 behind his text, and the write is on its way"),
             (marks, "Kerem", "his mark is on the board: 2 becomes 1"),
             (lands, "Kerem", "his write lands in the buffer"),
             (zero, "Dorota", "her mark is on the board: 1 becomes 0, she's the last"),
             (look, "Dorota", "reads dirty: still 0, so there's nothing to save" if look < lands else "her fence makes her read dirty again: 1, there's text to save"),
             (given, "Dorota", "gives the buffer away, and the next owner writes into it")]
    return sorted(steps, key=lambda s: s[0]), lands < given

if __name__ == "__main__":
    for word, title in (("relaxed", "relaxed marks, and no fence"), ("release", "marks with release, and a fence for the last one")):
        steps, good = run(word)
        assert good == (word == "release")
        print(title)
        for t, who, what in steps: print(f"{t:6.1f} ns  {who:7} {what}")
        print("           " + ("the write is in the buffer before it's given away" if good else "WRONG: the write lands in a buffer that belongs to somebody else"))
