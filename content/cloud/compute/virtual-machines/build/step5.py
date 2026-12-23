import random, sys

SLOTS = 48                                          # one host of the page: 192 vCPU

def pack(rule, hosts=60, target=0.70, steps=60_000):
    rnd, free, guests = random.Random(7), [SLOTS] * hosts, []
    for _ in range(steps):
        used = 1 - sum(free) / (hosts * SLOTS)
        if used > target:                           # somebody leaves, anybody
            host, size = guests.pop(rnd.randrange(len(guests)))
            free[host] += size
        else:                                       # somebody arrives
            size = rnd.choice([1, 1, 1, 1, 2, 2, 4, 8])
            fits = [h for h in range(hosts) if free[h] >= size]
            if not fits:                            # the error of step 1
                continue
            host = rule(fits, key=lambda h: (free[h], h))
            free[host] -= size
            guests.append((host, size))
    return free

if __name__ == "__main__":
    target = float(sys.argv[1]) / 100 if len(sys.argv) > 1 else 0.70
    for name, rule in [("emptiest host first", max), ("fullest host first", min)]:
        free = pack(rule, target=target)
        big = sum(f >= 24 for f in free)
        print(f"{name:<20} free slots {sum(free):>4} | hosts with room for a 24: {big:>2} of 60")
