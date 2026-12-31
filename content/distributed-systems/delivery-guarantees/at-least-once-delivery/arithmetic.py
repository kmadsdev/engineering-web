"""The sums of the page At-Least-Once Delivery. Run: python3 arithmetic.py"""
EVENTS, MEMBERS, WORK, COMMIT, CRASHES, DEPLOYS, POLL = 4_000_000, 4, 0.020, 0.005, 2, 1, 500
STOPS = CRASHES + DEPLOYS * MEMBERS
rate = EVENTS / 86400
member = rate / MEMBERS
print(f"{rate:.1f} events/s, {member:.2f}/s per member, busy {member * WORK:.0%} with work, {member * (WORK + COMMIT):.0%} with a commit after each")
assert STOPS == 6 and round(500 / member, 1) == 43.2
print("\nrule                 open at most   on average   done twice a day   per million")
rules = {"A after each poll": (1, member * COMMIT), "B every 5 s": (member * 5, member * 5 / 2), "C every 500 records": (500, 250),
         "D each, in a backlog": (1, COMMIT / (WORK + COMMIT))}
for name, (most, mean) in rules.items():
    print(f"{name:20} {most:12.0f} {mean:12.2f} {mean * STOPS:18.2f} {mean * STOPS / EVENTS * 1e6:13.2f}")
print(f"{'A, B, C in a backlog':20} {POLL:12} {'':12} {POLL * STOPS:18} {POLL * STOPS / EVENTS * 1e6:13.0f}")
assert 250 * 6 == 1500 and 1500 / 4 == 375 and 375 * 365 == 136_875
print(f"\nrule C: {250 * STOPS} events, one in four takes a kettle: {250 * STOPS // 4} a day, {250 * STOPS // 4 * 365:,} a year; only the crashes: {250 * CRASHES} events")
print("\nrecords per commit   work 20 ms   work 0.1 ms   (records/s of one member)")
for n in (1, 10, 100, 500, 10_000):
    print(f"{n:18,} {n / (n * WORK + COMMIT):12.0f} {n / (n * 0.0001 + COMMIT):13,.0f}")
assert round(500 / (500 * 0.0001 + 0.005)) == 9091
assert 7 + 7 < 15                                          # days: retention, a file that is still open, and what the flags get
print(f"\nflags for 15 days: {EVENTS // 4 * 15 / 1e6:.0f} million rows of 100 bytes = {EVENTS // 4 * 15 * 100 / 1e9:.1f} GB")
