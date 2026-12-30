"""The times and sums of this page, each with its check by hand. Run: python3 times.py [lost|reload|sums]"""
import sys
WAY, WORK, READ, LIMIT = 40, 300, 5, 10_000                              # ms: one way, checking and storing, reading an order, limit of the phone

def lost():
    again = LIMIT + 4_000                                                # Joana reads the message for 4 s
    rows = [(0, "phone", "sends the order"), (WAY, "server", "has it whole, begins"), (WAY + WORK, "server", "order 58391 stored, sends 201"),
            (WAY + WORK + 20, "network", "the 201 gets lost"), (LIMIT, "phone", "gives up: no connection"), (again, "Joana", "presses Send again"),
            (again + WAY, "server", "has it whole, begins"), (again + WAY + WORK, "server", "order 58392 stored, sends 201"), (again + 2 * WAY + WORK, "phone", "shows order 58392")]
    assert rows[-1][0] == 14_380 and rows[2][0] == 340
    return rows

def reload(redirect):
    t = 2 * WAY + WORK                                                   # the answer to the POST is back
    rows = [(0, "browser", "POST /orders"), (WAY + WORK, "server", "order 58391 stored")]
    if redirect:
        rows += [(t, "browser", "303, Location: /orders/58391"), (t, "browser", "GET /orders/58391"), (t + 2 * WAY + READ, "browser", "shows the order"),
                 (5_000, "Joana", "presses reload"), (5_000, "browser", "GET /orders/58391"), (5_000 + 2 * WAY + READ, "browser", "shows the order. 1 stored")]
        assert rows[4][0] == 465 and rows[-1][0] == 5_085
    else:
        rows += [(t, "browser", "200, shows the answer to the POST"), (5_000, "Joana", "presses reload"), (5_000, "browser", "asks: send the data again?"),
                 (8_000, "Joana", "presses Continue"), (8_000, "browser", "POST /orders"), (8_000 + WAY + WORK, "server", "order 58392 stored"), (8_000 + t, "browser", "shows order 58392. 2 stored")]
        assert rows[2][0] == 380 and rows[-1][0] == 8_380
    return rows

def sums():
    orders, bag, out = 1_000, 12.00, .02
    double = orders * out / (1 - out)
    print(f"double orders a day: {orders} x {out} / (1 - {out}) = {double:.1f}, at {bag:.0f} dollars = {double * bag:.0f} dollars")
    assert round(double, 1) == 20.4 and round(double * bag) == 245
    big = 2_000_000
    print(f"2,000,000 orders a day, 1 in 1,000 without an answer: {big // 1000:,}")
    print(f"the redirect costs {2 * WAY + READ} ms once; Location without a body costs {2 * WAY + READ} ms for the next question")
    print(f"a real no: {LIMIT // 1000} s (last start) + {LIMIT // 1000} s (longest work) = {2 * LIMIT // 1000} s")
    print(f"2 presses 200 ms apart, answer after {2 * WAY + WORK} ms: the second is sent {2 * WAY + WORK - 200} ms before the first answer")

if __name__ == "__main__":
    what = sys.argv[1] if len(sys.argv) > 1 else "sums"
    if what == "sums":
        sums()
    for title, rows in {"lost": [("", lost())], "reload": [("page as the answer", reload(False)), ("redirect", reload(True))]}.get(what, []):
        print(*([f"--- {title}"] if title else []), *(f"{t:7,} ms  {who:8} {event}" for t, who, event in rows), sep="\n")
