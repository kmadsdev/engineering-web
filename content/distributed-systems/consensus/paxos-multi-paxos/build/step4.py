# Step 4: not some orders but all of them. Three acceptors, numbers 1 to 3, every call that is possible. Run: python3 step4.py
WISH = {1: "T1", 2: "T2", 3: "T1", 4: "T2"}
RIGHT = {"pick": "highest", "check": True, "numbers": 2, "restart": None}


def two(who):                                    # a majority of three. Bit i stands for acceptor i
    return bin(who).count("1") >= 2


def calls(state, last, rules):
    """Every state that is one call away. voter = (promised, ballot, value), caller = (who promised, best ballot, value, fixed)."""
    voters, callers, votes = state
    for i, (promised, ballot, value) in enumerate(voters):
        for n in range(1, last + 1):
            who, best, found, fixed = callers[n - 1]
            if n > promised and not fixed:                                   # first call
                after = voters[:i] + ((n, ballot, value),) + voters[i + 1:]
                told = promised if rules["numbers"] == 1 and value else ballot
                better = value and (told > best if rules["pick"] == "highest" else not found)
                heard = (who | 1 << i, told, value, False) if better else (who | 1 << i, best, found, False)
                yield ("ask", n, i, told, value), (after, callers[:n - 1] + (heard,) + callers[n:], votes)
                yield ("lost", n, i, told, value), (after, callers, votes)
            if two(who) and (n >= promised or not rules["check"]):         # second call
                what = fixed or (WISH[n] if rules["pick"] == "own" else found or WISH[n])
                after = voters[:i] + ((max(n, promised), n, what),) + voters[i + 1:]
                fix = callers[:n - 1] + ((who, best, found, what),) + callers[n:]
                yield ("tell", n, i, n, what), (after, fix, votes[:n - 1] + (votes[n - 1] | 1 << i,) + votes[n:])
        if rules["restart"] == "no flush" and promised > ballot:
            yield ("restart", 0, i, 0, 0), (voters[:i] + ((ballot, ballot, value),) + voters[i + 1:], callers, votes)
        if rules["restart"] == "empty disk" and promised:
            yield ("empty", 0, i, 0, 0), (voters[:i] + ((0, 0, None),) + voters[i + 1:], callers, votes)


def chosen(state):
    return {state[1][n][3] for n, who in enumerate(state[2]) if two(who)}


def search(last=3, **changed):
    """Breadth first: the first broken state that turns up is one with the fewest calls."""
    rules = {**RIGHT, **changed}
    first = (((0, 0, None),) * 3, ((0, 0, None, False),) * last, (0,) * last)
    came_from, level = {first: None}, [first]
    while level:
        following = []
        for state in level:
            for call, after in calls(state, last, rules):
                if after not in came_from:
                    came_from[after] = (state, call)
                    if len(chosen(after)) > 1:
                        return came_from, after
                    following.append(after)
        level = following
    return came_from, None


if __name__ == "__main__":
    states, broken = search()
    decided = sum(len(chosen(s)) == 1 for s in states)
    print(f"{len(states):,} different states, {decided:,} of them decided, two values in none: {broken is None}")
    assert broken is None
