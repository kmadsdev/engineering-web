# A model of Ruby's bug 20098: /a(b+?c*){4,5}z/ with a notebook of dead ends. python3 regexmemo.py
import re
from itertools import product

def match(text, mode, low=4, high=5, log=None): # mode: "right", "stale count" (the bug) or "no count" (key forgets it)
    dead, rounds, hits = set(), 0, []
    log = [] if log is None else log

    def round_done(at):                     # one more round of (b+?c*) ends at this place of the text
        nonlocal rounds
        rounds += 1
        key = at if mode == "no count" else (rounds, at)
        log.append((rounds, at, key in dead))   # which round is finished, where, and does the notebook say "failed"?
        if key in dead:                     # we failed from here before
            hits.append(key)
            if mode != "stale count":
                rounds -= 1                 # the line that was missing
            return False
        good = (rounds < high and one_round(at)) or (rounds >= low and text[at:at + 1] == "z")
        rounds -= 1
        if not good:
            dead.add(key)
        return good

    def one_round(at):                      # b+? takes as few b as possible, c* as many c as possible
        while text[at:at + 1] == "b":
            at += 1
            end = at
            while text[end:end + 1] == "c":
                end += 1
            if any(round_done(e) for e in range(end, at - 1, -1)):
                return True
        return False

    return text[:1] == "a" and one_round(1), len(hits), rounds

if __name__ == "__main__":
    text = "abbbccbbbccbcbcz"
    print("Python's re:", bool(re.match(r"a(b+?c*){4,5}z", text)))
    for mode in ("right", "stale count", "no count"):
        good, hits, left = match(text, mode)
        print(f"{mode:11}: match {str(good):5}  notebook used {hits:2} times, count at the end {left}")
    wrong = {"right": 0, "stale count": 0, "no count": 0}
    texts = ["a" + "".join(t) + "z" for n in range(13) for t in product("bc", repeat=n)]
    for text in texts:
        truth = bool(re.match(r"a(b+?c*){4,5}z", text))
        for mode in wrong:
            wrong[mode] += match(text, mode)[0] != truth
    assert wrong["right"] == 0
    print(f"wrong for {len(texts):,} texts:", wrong)
