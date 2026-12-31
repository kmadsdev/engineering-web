"""The finished queue in every order of steps: numbered plates, closing, a time limit. Then the same with one line broken.
Run: python3 proof.py            all designs in all settings
     python3 proof.py late       one of them, with the shortest way into the mistake"""
import sys

DESIGNS = {
    "right":    "nothing is broken",
    "onebell":  "one bell for cooks and guests",
    "if":       "whoever is woken doesn't look again",
    "ringone":  "closing rings each bell once",
    "nosign":   "a cook who is woken doesn't look at the sign",
    "leave":    "guests go home at the sign, plates or not",
    "late":     "whoever is out of time leaves without a look",
    "thrifty":  "a cook rings only if the belt was empty"}
LATE = ("late", "leaving")                                 # late: the time is up, but still on the list of sleepers. leaving: a ring took them off it
AWAKE = ("ready", "woken") + LATE                          # ready: comes by itself. woken: by a bell

def rung(phase, room, broken):
    """One ring. It wakes one of the people in the room, no matter which. A late one who hasn't left yet can use up one ring."""
    kinds = "cg" if broken == "onebell" and room else room
    hears = [who for who, p in phase.items() if who[0] in kinds and p in ("asleep", "late")]
    if not hears: yield "", phase
    for who in hears: yield f", rings for {who}", {**phase, who: "woken" if phase[who] == "asleep" else "leaving"}

def turns(who, state, places, work, broken, once):
    """What one person does while they have the belt for themselves. Yields (words, next state)."""
    belt, closed, put, taken, phase = state
    phase, was, now = dict(phase), dict(phase)[who], lambda p: {**dict(state[4]), who: p}
    looks = not (broken == "if" and was == "woken")
    if who == "sign":
        if broken != "ringone": rings = [("", {w: "woken" if p == "asleep" else p for w, p in now("done").items()})]
        else: rings = [(a + b, last) for a, first in rung(now("done"), "g", "") for b, last in rung(first, "c", "")]
        return [("the sign goes up" + words, (belt, True, put, taken, p)) for words, p in rings]
    if who[0] == "c":
        cook = int(who[1]) - 1
        if closed and not (broken == "nosign" and was == "woken"): return [(f"{who} sees the sign and goes home", (belt, closed, put, taken, now("done")))]
        if was in LATE and (broken == "late" or len(belt) >= places): return [(f"{who} leaves, the time is up", (belt, closed, put, taken, now("done")))]
        if len(belt) >= places and looks: return [(f"{who} finds the belt full and sleeps", (belt, closed, put, taken, now("asleep")))]
        assert len(belt) < places, f"{who} puts a plate on a full belt"
        put = tuple(n + (i == cook) for i, n in enumerate(put))
        return [(f"{who} puts on its plate number {put[cook]}" + words, (belt + ((cook, put[cook]),), closed, put, taken, p))
                for words, p in rung(now("ready" if put[cook] < work else "done"), "" if broken == "thrifty" and belt else "g", broken)]
    if was in LATE and (broken == "late" or not belt): return [(f"{who} leaves, the time is up", (belt, closed, put, taken, now("done")))]
    if closed and (not belt or broken == "leave"): return [(f"{who} sees the sign and goes home", (belt, closed, put, taken, now("done")))]
    if not belt and looks: return [(f"{who} finds the belt empty and sleeps", (belt, closed, put, taken, now("asleep")))]
    assert belt, f"{who} takes a plate from an empty belt"
    cook, number = belt[0]
    assert number == taken[cook] + 1, "a plate comes out twice or in the wrong order"
    taken = tuple(n + (i == cook) for i, n in enumerate(taken))
    return [(f"{who} takes plate {number} of c{cook + 1}" + words, (belt[1:], closed, put, taken, p)) for words, p in rung(now("done" if once else "ready"), "c", broken)]

def judge(state, places, limited, once):
    """Nobody is awake any more. Is that a good end?"""
    belt, closed, put, taken, phase = state
    for who, p in phase:
        if p == "asleep" and (closed or (len(belt) < places if who[0] == "c" else belt)): return f"{who} sleeps for ever, and {len(belt)} on the belt"
    if closed and belt and not once and any(who[0] == "g" and who not in limited for who, _ in phase): return f"{len(belt)} accepted and never taken"

def explore(broken, cooks, guests, places, closes, limited, once, work=2):
    names = [f"c{n + 1}" for n in range(cooks)] + [f"g{n + 1}" for n in range(guests)] + ["sign"] * closes
    start = ((), False, (0,) * cooks, (0,) * cooks, tuple((who, "ready") for who in names))
    came, line = {start: None}, [start]
    for state in line:
        following, wrong = [], None
        for who, p in state[4]:
            if p == "asleep" and who in limited: following.append((f"{who}'s time is up", (*state[:4], {**dict(state[4]), who: "late"})))
            try: following += turns(who, state, places, work, broken, once) if p in AWAKE else []
            except AssertionError as mistake: wrong = str(mistake)
        if not following: wrong = wrong or judge(state, places, limited, once)
        if wrong:
            way = [wrong]
            while came[state]: state, words = came[state]; way.append(words)
            return wrong, way[::-1], len(line)
        for words, (*rest, phase) in following:
            after = (*rest, tuple(phase.items()))
            if after not in came: came[after] = (state, words); line.append(after)
    return None, [], len(line)

SETTINGS = [(c, g, n, closes, limited, once) for once in (False, True) for c in (1, 2) for g in (1, 2, 3) for n in (1, 2) for closes in (False, True) for limited in ((), ("g1",), ("c1",))]
if __name__ == "__main__":
    for name in sys.argv[1:] or DESIGNS:
        results = [(*explore(name, *setting), setting) for setting in SETTINGS]
        bad = sorted((r for r in results if r[0]), key=lambda r: len(r[1]))
        verdict = f"wrong in {len(bad)} of {len(SETTINGS)}, first after {len(bad[0][1]) - 1} steps" if bad else f"right in all {len(SETTINGS)}, {sum(r[2] for r in results):,} states"
        assert bool(bad) == (name != "right")
        print(f"{name:8} {DESIGNS[name]:47} {verdict}")
        if len(sys.argv) > 1 and bad:
            cooks, guests, places, closes, limited, once = bad[0][3]
            print(f"cooks {cooks}, guests {guests}, places {places}, sign {'yes' if closes else 'no'}, time limit for {' '.join(limited) or 'nobody'}, guests {'take one plate and go' if once else 'come back for more'}")
            for number, words in enumerate(bad[0][1], 1): print(f"{number:3}  {words}")
