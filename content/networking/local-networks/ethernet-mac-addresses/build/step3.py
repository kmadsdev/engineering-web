# Step 3: two who start at the same moment. Run: python3 step3.py, or python3 step3.py 10
import random, sys
SLOT = 51.2                                    # microseconds: 512 bits at 10 Mbit/s
FRAME = 24                                     # slots that a frame of 1,518 bytes occupies, rounded up

def share_wire(count, seed=4, show=print):
    dice = random.Random(seed)
    ready = {n: 0 for n in range(1, count + 1)}  # the slot in which each one wants to start
    tries = dict.fromkeys(ready, 0)
    now = collisions = 0
    while ready:
        now = max(now, min(ready.values()))
        start = [n for n, slot in ready.items() if slot <= now]
        for n in start:
            tries[n] += 1
        if len(start) == 1:
            show(f"{now * SLOT / 1000:7.2f} ms  station {start[0]} has the wire, try {tries[start[0]]}")
            del ready[start[0]]
            now += FRAME
            continue
        collisions += 1
        now += 1
        for n in start:
            if tries[n] == 16:
                show(f"station {n} gives up")
                del ready[n]
            else:
                ready[n] = now + dice.randrange(2 ** min(tries[n], 10))
        waits = ", ".join(f"{n} waits {ready[n] - now}" for n in start if n in ready)
        show(f"{(now - 1) * SLOT / 1000:7.2f} ms  noise from {len(start)} stations: {waits}")
    return now * SLOT / 1000, collisions

if __name__ == "__main__":
    count = int(sys.argv[1]) if len(sys.argv) > 1 else 2
    if not 1 <= count <= 1024:
        sys.exit("1 to 1024 stations")
    end, noise = share_wire(count)
    print(f"done after {end:.2f} ms with {noise} collisions. Without any: {count * FRAME * SLOT / 1000:.2f} ms")
