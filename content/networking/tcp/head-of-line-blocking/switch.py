# A switch with one queue per input, and the same switch with one queue per input and exit.
# Run: python3 switch.py full       every input always has packets waiting, as in the paper of 1987
#      python3 switch.py load       16 inputs, load from 40 to 100 percent
import random
import sys


def full(ports, slots=20000, seed=1):
    """One queue per input. Only its first packet counts. Share of the exits that are busy."""
    dice = random.Random(seed)
    first = [dice.randrange(ports) for _ in range(ports)]        # the exit that each first packet wants
    out = 0
    for slot in range(slots):
        wants = {}
        for i, exit_ in enumerate(first):
            wants.setdefault(exit_, []).append(i)
        for inputs in wants.values():                 # each exit takes one, by lot
            first[dice.choice(inputs)] = dice.randrange(ports)
            out += slot >= 1000
    return out / (slots - 1000) / ports


def load(p, separate, ports=16, slots=6000, seed=1):
    """Packets arrive with probability p at each input in each slot. Share of the exits busy, and packets left over."""
    dice, out = random.Random(seed), 0
    queues = [[] for _ in range(ports)]
    for slot in range(slots):
        for q in queues:
            if dice.random() < p:
                q.append(dice.randrange(ports))
        free = set(range(ports))
        for i in dice.sample(range(ports), ports):    # a new order in every slot
            q = queues[i]
            allowed = q if separate else q[:1]        # one queue per exit: any packet may be the next
            j = next((j for j, exit_ in enumerate(allowed) if exit_ in free), None)
            if j is not None:
                free.remove(q.pop(j))
                out += slot >= 1000
    return out / (slots - 1000) / ports, sum(map(len, queues))


if __name__ == "__main__":
    if sys.argv[1:] == ["full"]:
        paper = {2: 0.75, 4: 0.6553, 8: 0.6184}
        for ports in (2, 4, 8, 16, 64):
            print(f"{ports:3} inputs: {full(ports):.1%} of the exits busy" + (f"   (paper: {paper[ports]:.2%})" if ports in paper else ""))
        print(f"no limit:   {2 - 2 ** 0.5:.1%} = 2 - root of 2")
    elif sys.argv[1:] == ["load"]:
        print("arriving   one queue per input       one queue per input and exit")
        for p in (0.4, 0.5, 0.55, 0.6, 0.7, 0.8, 0.9, 1.0):
            (a, left), (b, rest) = load(p, False), load(p, True)
            print(f"{p:6.0%} {a:9.1%} out {left:7,} left {b:12.1%} out {rest:7,} left")
    else:
        sys.exit("full or load?")
