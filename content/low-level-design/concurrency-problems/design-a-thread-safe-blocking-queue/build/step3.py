# Step 3: no threads at all. Walk through every state that eight people can get into.
import sys

def moves(state, cooks, guests, places, bells):
    plates, asleep = state
    for who in cooks + guests:
        if who in asleep: continue
        cook = who in cooks
        if plates == (places if cook else 0):                       # nothing to do here: sleep
            yield f"{who} finds the belt {'full' if cook else 'empty'} and sleeps", (plates, asleep | {who})
            continue
        left = plates + (1 if cook else -1)
        did = f"{who} {'puts a plate on' if cook else 'takes a plate'}, {left} on the belt"
        hears = asleep if bells == 1 else asleep & set(guests if cook else cooks)
        if not hears: yield did, (left, asleep)
        for sleeper in sorted(hears):                               # one ring wakes one of them, no matter which
            yield f"{did}, wakes {sleeper}", (left, asleep - {sleeper})

def explore(cooks, guests, places, bells):
    """Returns the shortest way into the sleep of all (or None) and the number of states."""
    cooks = [f"cook {n + 1}" for n in range(cooks)]
    guests = [f"guest {n + 1}" for n in range(guests)]
    start = (0, frozenset())
    came_from, line = {start: None}, [start]
    for state in line:                                              # the line grows while we walk along it
        if len(state[1]) == len(cooks + guests):
            way = []
            while came_from[state]: state, words = came_from[state]; way.append(words)
            return way[::-1], len(line)
        for words, after in moves(state, cooks, guests, places, bells):
            if after not in came_from: came_from[after] = (state, words); line.append(after)
    return None, len(line)

if __name__ == "__main__":
    cooks, guests, places, bells = map(int, sys.argv[1:5])
    way, states = explore(cooks, guests, places, bells)
    print(f"{cooks} cooks, {guests} guests, {places} places, {bells} bell{'s' * (bells > 1)}: ", end="")
    print(f"{states} states, and in none of them is everybody asleep" if way is None else f"everybody can fall asleep in {len(way)} steps")
    for number, words in enumerate(way or [], 1): print(f"{number:3}  {words}")
