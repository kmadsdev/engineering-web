# Ten clients with one connection each in front of forty servers. Run: python3 balance.py
import random

CLIENTS, SERVERS, LOAD = 10, 40, 100_000                   # LOAD: requests a second in all
fair = LOAD / SERVERS
random.seed(52)


def lines(per_client, choose):
    load, turn = [0.0] * SERVERS, 0
    for _ in range(CLIENTS * per_client):
        i = random.randrange(SERVERS) if choose == "random" else turn % SERVERS
        turn += 1
        load[i] += LOAD / CLIENTS / per_client
    return load


print("what is dealt out                         servers at work   busiest server   times the fair share")
rows = [("10 connections, in turn", lambda: lines(1, "turn")), ("10 connections, by chance", lambda: lines(1, "random")),
        ("100 connections (10 each), in turn", lambda: lines(10, "turn")), ("100 connections (10 each), by chance", lambda: lines(10, "random")),
        ("single requests, in turn", lambda: [fair] * SERVERS)]
for name, play in rows:
    runs = [play() for _ in range(4000 if "chance" in name else 1)]
    work = sum(sum(x > 0 for x in run) for run in runs) / len(runs)
    top = sum(max(run) for run in runs) / len(runs)
    print(f"{name:40} {work:16.1f} {top:14,.0f}/s {top / fair:14.1f}")
print(f"by hand, 10 by chance: 40 x (1 - (39/40)^10) = {40 * (1 - (39 / 40) ** 10):.1f} servers at work")
