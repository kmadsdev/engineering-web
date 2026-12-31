# Which yeses are broken? 10,000 random moments for each setting and each accident. Run: python3 loss.py
import random

RATE = 5                      # records per ms (5,000/s)
WAY, APPEND = 0.3, 0.05       # ms
CYCLE = 2 * WAY + APPEND      # a healthy follower comes back with its next question after 0.65 ms
RUNS = 10_000
BUFFER = 16_000               # records of 2 KB that a producer holds back in its 32 MB while it waits

def healthy(rng, acks, minimum):
    """The leader's machine is destroyed while both followers are well. One of them takes over."""
    crash = rng.uniform(100, 200)
    records = lambda t: int(t * RATE)                              # how many the leader has at time t
    last = [crash - rng.uniform(0, CYCLE) for _ in range(2)]       # when each follower asked last
    new_leader = records(last[0])                                  # that answer is still delivered
    watermark = min(records(t - CYCLE) for t in last)              # what the last questions told the leader
    said_yes = {"0": records(crash + WAY), "1": records(crash), "all": watermark}[acks]
    return max(0, said_yes - new_leader)

def stuck(rng, acks, minimum):
    """Both followers have been stuck for 60 s when the leader's machine is destroyed. A stuck one becomes the leader."""
    alone = 60 - rng.uniform(30, 45)                               # seconds in which the list is B1 alone
    if acks != "all":
        return 60_000 * RATE                                       # B1 never waited for anybody
    if minimum == 2:
        return 0                                                   # refused while the list is too short
    return int(BUFFER + alone * 1000 * RATE)                       # what was held back gets its yes, and all that follows

def power(rng, acks, minimum):
    """All three lose power together. Each has the newest 0 to 35 s only in memory. Whoever leads next lacks them."""
    return int(rng.uniform(0, 35) * 1000 * RATE)

if __name__ == "__main__":
    print(f"{'':<16}{'leader destroyed,':>22}{'both followers stuck':>24}{'power gone in':>20}")
    print(f"{'':<16}{'followers well':>22}{'for 60 s, then that':>24}{'all three zones':>20}")
    for acks, minimum in (("0", "any"), ("1", "any"), ("all", 1), ("all", 2)):
        rng, cells = random.Random(97), []
        for accident in (healthy, stuck, power):
            lost = [accident(rng, acks, minimum) for _ in range(RUNS)]
            cells.append(f"{100 * sum(n > 0 for n in lost) / RUNS:.0f} %, {sum(lost) / RUNS:,.1f}")
            if acks == "all" and accident is healthy or minimum == 2 and accident is stuck:
                assert max(lost) == 0                              # the promise
        print(f"acks={acks:<4} min {minimum:<4}{cells[0]:>21}{cells[1]:>24}{cells[2]:>20}")
    print("each cell: share of the runs that broke a yes, and records lost on average")
    print("middle column: one producer that holds back at most 32 MB while it waits")
