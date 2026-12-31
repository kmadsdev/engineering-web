# ex2.py: the longest renewal interval that survives an outage of 7 s
def survives(every):
    return (sum(1 for n in range(1, 101) if n * every < 9.996) - 1) * every


best = max(e / 10 for e in range(1, 51) if survives(e / 10) >= 7)
for every in (2.0, best, round(best + 0.1, 1), 3.0):
    print(f"every {every} s: survives {survives(every):.1f} s, {10_000 / every:,.0f} questions/s from 10,000 holders")
