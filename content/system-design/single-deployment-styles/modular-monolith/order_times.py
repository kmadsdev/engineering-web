# The order in slow motion: all in one house, then with shipping across the street. Run: python3 order_times.py
STATEMENT, DISK, STREET = 0.5, 5.0, 0.25        # ms (set): one statement with its answer, a commit on disk, one way over the network

def one_house():
    t = 0.0; yield t, "orders opens the transaction (BEGIN)"
    t += 2 * STATEMENT; yield t, "stock: 5 becomes 4, the row is locked"
    locked = t
    t += STATEMENT; yield t, "orders: order 6001 is written"
    t += STATEMENT; yield t, "shipping: the parcel is written"
    t += STATEMENT + DISK; yield t, f"COMMIT is on disk: all three count. The lock was held for {t - locked:.1f} ms"

def across_the_street():
    t = 0.0; yield t, "orders opens the transaction (BEGIN)"
    t += 2 * STATEMENT; yield t, "stock: 5 becomes 4, the row is locked"
    locked = t
    t += STATEMENT; yield t, "orders: order 6001 is written, still without COMMIT"
    t += STREET; yield t, "the call reaches shipping"
    t += 2 * STATEMENT + STATEMENT + DISK; yield t, "shipping has committed its own transaction: the parcel counts"
    t += STREET; yield t, "the answer is back"
    crash = t + 0.2; yield crash, "the shop's program dies before its COMMIT"
    yield crash + 0.3, "its database takes stock and order back. The parcel stays"
    end = t + STATEMENT + DISK; yield end, f"(without the crash: COMMIT is on disk here, the lock was held for {end - locked:.1f} ms)"

def with_a_note():
    t = 0.0; yield t, "orders opens the transaction (BEGIN)"
    t += 2 * STATEMENT; yield t, "stock: 5 becomes 4, the row is locked"
    locked = t
    t += STATEMENT; yield t, "orders: order 6001 is written"
    t += STATEMENT; yield t, "orders: the note for shipping is written"
    t += STATEMENT + DISK; yield t, f"COMMIT is on disk: order and note count. The lock was held for {t - locked:.1f} ms"
    t += 1000; yield t, "the courier looks for notes once a second, so it starts by now"
    t += STATEMENT + STREET + 3 * STATEMENT + DISK + STREET; yield t, "parcel written, answer back"
    t += STATEMENT + DISK; yield t, "the note is crossed off"

ways = {"one house": list(one_house()), "across the street, call inside the transaction": list(across_the_street()), "across the street, with a note": list(with_a_note())}
assert ways["one house"][-1][0] == 7.5 and ways["across the street, call inside the transaction"][-1][0] == 14.0
if __name__ == "__main__":
    for title, steps in ways.items():
        print(title)
        for t, what in steps:
            print(f"{t:8.2f} ms  {what}")
