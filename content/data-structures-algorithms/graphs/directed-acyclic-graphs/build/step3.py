"""Step 3: the longest chain, and everything behind one step. Run: python3 step3.py"""
from step1 import ARROWS, MINUTES, before

def followers(arrows):
    """For each step: the steps that wait for it."""
    after = {}
    for first, then in arrows:
        after.setdefault(first, []).append(then)
    return after

def order(steps, arrows):
    """The order of step 1, but each step and each arrow is touched once: count what is missing."""
    missing, after = {s: 0 for s in steps}, followers(arrows)
    for _, then in arrows:
        missing[then] += 1
    done = [s for s in steps if missing[s] == 0]
    for step in done:                     # the list grows while we walk along it
        for then in after.get(step, []):
            missing[then] -= 1
            if missing[then] == 0:
                done.append(then)
    return done

def longest(minutes, arrows):
    """One walk in a good order: when is each step finished, if hands are never missing?"""
    needs, good, finish, last = before(minutes, arrows), order(minutes, arrows), {}, {}
    if len(good) < len(minutes):
        raise ValueError("a circle has no longest chain")
    if not good:
        return 0, []
    for step in good:
        last[step] = max(needs[step], key=finish.get, default=None)
        finish[step] = minutes[step] + (0 if last[step] is None else finish[last[step]])
    step = max(finish, key=finish.get)
    chain = [step]
    while last[step] is not None:
        step = last[step]
        chain.append(step)
    return max(finish.values()), chain[::-1]

def behind(start, arrows):
    """Every step that can be reached from start, along the arrows."""
    after = followers(arrows)
    found = dict.fromkeys(after.get(start, []))
    open_ = list(found)
    for here in open_:
        for then in after.get(here, []):
            if then not in found:
                found[then] = None
                open_.append(then)
    return open_

if __name__ == "__main__":
    print("longest chain: %d minutes, %s" % (longest(MINUTES, ARROWS)[0], " -> ".join(longest(MINUTES, ARROWS)[1])))
    evening = {**MINUTES, "batter": 0}
    print("batter made the evening before: %d minutes, %s" % (longest(evening, ARROWS)[0], " -> ".join(longest(evening, ARROWS)[1])))
    print("sour milk spoils:", ", ".join(behind("milk", ARROWS)))
