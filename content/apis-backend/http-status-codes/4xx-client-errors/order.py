# One good request on its way through eleven checks, and who went home at each. Run: python3 order.py
# The durations are set for the reference API, their sum is its 5 ms.
CHECKS = [("size of the head and the body", 0.02, "413, 414, 431", "-"), ("who is asking", 0.10, "401", "the man without paper"),
          ("how often", 0.20, "429", "Timo"), ("on to the order service", 0.50, "", ""), ("path and method", 0.01, "404, 405", "-"),
          ("exists for this shop", 0.60, "404, 410", "Lotte, the curious neighbor, Ida"), ("rights of the key", 0.01, "403", "Ruben"),
          ("format of the body", 0.01, "415", "-"), ("version", 0.01, "428, 412", "Nele"), ("syntax of the body", 0.03, "400", "Paul"),
          ("meaning of the body", 0.02, "422", "Greta"), ("state, and write", 2.99, "409", "Omar"), ("back to the gateway", 0.50, "", "")]

def times():
    t, rows = 0.0, []
    for name, ms, codes, people in CHECKS:
        t += ms; rows.append((t, name, codes, people))
    return rows

if __name__ == "__main__":
    print("caller's clock  check                          its codes      who went home here")
    print("    0.00 ms     the request leaves, 40 ms of way")
    for t, name, codes, people in times(): print(f"{40 + t:8.2f} ms     {name:30} {codes:14} {people}".rstrip())
    print(f"{45 + 40:8.2f} ms     the answer is there")
    assert abs(times()[-1][0] - 5.0) < 1e-9
    flood, db = 10_000, 0.60                                # requests a second with a wrong key, and ms for one question to the database
    print(f"\n{flood:,} requests/s with a wrong key: identity first = 0 lookups, order first = {flood:,} lookups/s, {flood * db / 1000:.0f} of them open at every moment")
    ids, orders = 32 ** 8, 2_000_000 * 3650
    print(f"guessing ids: {orders:,} of {ids:,} exist = {orders / ids:.2%}, at 100 guesses/s that's {100 * 86400 * orders / ids:,.0f} hits a day")
