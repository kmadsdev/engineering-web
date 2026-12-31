"""The slow motion: one kill between the work and the commit. Two services run side by side. Run: python3 timeline.py"""
WORK, COMMIT, SILENCE, TAKEOVER = 20, 5, 45_000, 1_500          # ms. Kafka's session timeout is 45 s, the rest is set
plain, flagged, flags, bookmark, rows = 42, 42, set(), 900, []

def note(ms, what):
    rows.append((ms, what, plain, flagged, " ".join(sorted(flags)) or "-", bookmark))

def work(order):
    global plain, flagged
    plain -= 1
    if order not in flags:
        flags.add(order)
        flagged -= 1

note(0, "member 1 reads event 900, order 7001")
work("7001"); note(WORK, "its work is saved in the database")
note(WORK + 1, "member 1 is killed, no commit was sent")
note(SILENCE, "45 s without a heartbeat: member 1 is out")
start = SILENCE + TAKEOVER
note(start, "member 2 has the partition, reads 900 again")
work("7001"); note(start + WORK, "the same work, a second time")
bookmark = 901; note(start + WORK + COMMIT, "commit: the bookmark stands at 901")
work("7002"); bookmark = 902; note(start + 2 * (WORK + COMMIT), "order 7002 is done and committed")
assert (plain, flagged) == (39, 40)
print("      ms  what happens                                   minus 1   with flag  flags       bookmark")
for ms, what, a, b, f, k in rows:
    print(f"{ms:8,}  {what:46} {a:6} {b:10}   {f:11} {k}")
