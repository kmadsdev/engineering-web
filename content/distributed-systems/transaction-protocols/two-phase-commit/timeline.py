# The times of T1, step by step: good, and with a crash of C. All values set: 0.3 ms one way, 0.9 ms for a
# normal flush. Run: python3 timeline.py
WAY, FLUSH, RESTART = 0.3, 0.9, 30_000.0

def good(way=WAY, flush=FLUSH):
    asked = way                                    # question and work arrive, rows locked
    promised = asked + flush
    votes = promised + way
    line = votes + flush                           # the commit point
    told = line + way
    done = told + flush                            # written, applied, unlocked
    return asked, promised, votes, line, told, done, done + way

if __name__ == "__main__":
    asked, promised, votes, line, told, done, end = good()
    for t, what in ((0, "C sends question and work to both"), (asked, "both lock the row and begin to write"), (promised, "both promises are on disk"),
                    (votes, "C has both votes and begins to write"), (line, "C's line is on disk: T1 is committed"), (told, "both have the word and begin to write"),
                    (done, "both have written it, the rows are free"), (end, "C knows that both are done")):
        print(f"{t:4.1f} ms = 10:{round(t * 10):02}  {what}")
    assert abs(end - (4 * WAY + 3 * FLUSH)) < 1e-9 and abs(end - 3.9) < 1e-9
    print(f"row locked {done - asked:.1f} ms, in doubt {told - promised:.1f} ms, client told after {line:.1f} ms")
    assert abs((done - asked) - 3.3) < 1e-9 and abs((told - promised) - 1.5) < 1e-9
    back = 2.0 + RESTART
    free = back + 2 * WAY + 100 / 2                # each shard asks every 100 ms, so half of that on average
    print(f"C dies at 2.0 ms, is back at {back:,.0f} ms: rows free after about {free + FLUSH:,.0f} ms, {(free + FLUSH - asked) / (done - asked):,.0f} times as long")
