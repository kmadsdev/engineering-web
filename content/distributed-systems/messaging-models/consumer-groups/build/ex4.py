# Exercise 4: a health check that asks "did the notebook move since I last looked?", with and without the mistake.
def moved(p, seen, committed):
    """seen[p] = (commit, end) at the last look. No news then, or a new commit since: that's healthy."""
    return p not in seen or committed[p] != seen[p][0] or seen[p][0] == seen[p][1]

def healthy(seen, committed, end, mine):
    return all(moved(p, seen, committed) for p in mine), {p: (committed[p], end[p]) for p in mine}

def careless(seen, committed, end, mine):                     # never forgets a partition that it gave away
    seen = {**seen, **{p: seen.get(p, (None, 0)) for p in mine}}
    ok = all(moved(p, seen, committed) for p in seen)
    return ok, {p: (committed[p], end[p]) for p in seen}

LOOKS = [((6, 7, 8), (10, 10, 10), (99, 99, 10)),             # Lorcan's three streets. In street 8 all is done
         ((6, 7, 8), (20, 20, 10), (99, 99, 11)),             # one house has just come up in street 8. That's no fault
         ((6, 7, 8), (30, 30, 20), (99, 99, 99)),
         ((6, 7),    (40, 40, 20), (99, 99, 99)),             # street 8 went to Nadia, who has just begun
         ((6, 7),    (40, 50, 40), (99, 99, 99))]             # street 6 is stuck. This alarm is right
for check in (careless, healthy):
    seen, answers = {}, []
    for mine, committed, end in LOOKS:
        ok, seen = check(seen, dict(zip((6, 7, 8), committed)), dict(zip((6, 7, 8), end)), mine)
        answers.append("ok" if ok else "RESTART")
    print(f"{check.__name__:<9}", *answers)
assert answers == ["ok", "ok", "ok", "ok", "RESTART"]
