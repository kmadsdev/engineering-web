# One shop sends 1,000 requests/s for 10 s. Eight gateways, five ways to keep its limit of 100/s and 200. Run: python3 gateways.py
class Bucket:                                              # whole numbers: 1 token = 1,000 parts, time in ms
    def __init__(self, rate, size): self.rate, self.size, self.parts, self.last = rate, size * 1000, size * 1000, 0
    def take(self, n, now):
        self.parts, self.last = min(self.size, self.parts + (now - self.last) * self.rate), now
        if self.parts < n * 1000: return False
        self.parts -= n * 1000
        return True

def run(design, gateways_used, portion=20, ms=10_000):
    store = Bucket(100, 200)
    local = [Bucket(*{"full": (100, 200), "eighth": (12.5, 25)}.get(design, (0, 0))) for _ in range(8)]
    pocket, empty_until = [0] * 8, [0] * 8
    passed = trips = late = 0
    for now in range(ms):                                  # one request per millisecond
        g = now % gateways_used
        if design in ("full", "eighth"):
            ok = local[g].take(1, now)
        elif design == "shared":
            trips += 1
            ok = store.take(1, now)
        else:
            if not pocket[g] and now >= empty_until[g]:
                trips += 1
                if store.take(portion, now): pocket[g] = portion
                else: empty_until[g] = now + -(-(portion * 1000 - store.parts) // 100)
            ok = pocket[g] > 0
            pocket[g] -= ok
        passed += ok
        late += ok and now >= ms - 1000
    return passed, late, trips

if __name__ == "__main__":
    print(f"{'10,000 requests in 10 s':32}{'over all 8 gateways':>28}{'over one connection':>28}")
    print(f"{'':32}{'passed':>9}{'last s':>8}{'trips':>8}{'':3}{'passed':>9}{'last s':>8}{'trips':>8}")
    for design, name in ("full", "each its own, 100/s and 200"), ("eighth", "each its own, 12.5/s and 25"), \
                        ("shared", "one shared store"), ("lease", "leases of 20 tokens"):
        a, b = run(design, 8), run(design, 1)
        print(f"{name:32}{a[0]:9}{a[1]:8}{a[2]:8}{'':3}{b[0]:9}{b[1]:8}{b[2]:8}")
    print("\nlease   trips in 10 s   tokens that can lie in 8 gateways")
    for p in 1, 5, 20, 50:
        print(f"{p:5}{run('lease', 8, p)[2]:16}{8 * (p - 1):36}")
    assert run("shared", 8)[0] == 200 + 999                # full bucket + 100/s for the 9.999 s until the last request
