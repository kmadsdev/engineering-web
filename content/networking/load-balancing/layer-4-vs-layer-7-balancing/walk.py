# One HTTPS request in slow motion through both layers. Run: python3 walk.py       through layer 4 only: python3 walk.py 4
# Set: 100 ms between client and data center, 0.25 ms from machine to machine inside, 5 ms of work. Computing time is left out.
import sys
from remap import five_tuple, maglev, NODES, PROXIES
FAR, NEAR, WORK = 100, 0.25, 5
C, VIP = "192.0.2.10:51000", "198.51.100.80:443"
f = five_tuple("192.0.2.10", 51000)
NODE = NODES[(f >> 20) % 4]; TABLE = maglev(PROXIES); PROXY = TABLE[f % len(TABLE)]

def walk(both):
    t, rows = 0.0, []
    end = f"proxy {PROXY}" if both else "backend 17"
    outer = f"10.40.2.{PROXY}" if both else "10.40.3.17"
    def there(what):
        nonlocal t
        t += FAR; rows.append((t, f"node {NODE}", f"{C} > {VIP}", what))
        t += NEAR; rows.append((t, end, f"[10.40.1.{NODE} > {outer}] {C} > {VIP}", what))
    def back(what):
        nonlocal t
        t += FAR; rows.append((t, "client", f"{VIP} > {C}", what))
    there("SYN"); back("SYN-ACK")
    there("ACK, ClientHello"); back("ServerHello to Finished")
    there("Finished, GET (sealed)")
    if both:
        t += NEAR; rows.append((t, "backend 17", f"10.40.2.{PROXY}:40112 > 10.40.3.17:8080", "GET (readable)"))
        t += WORK + NEAR; rows.append((t, end, f"10.40.3.17:8080 > 10.40.2.{PROXY}:40112", "200 OK"))
    else:
        t += WORK
    back("200 OK, first bytes (sealed)")
    return rows

if __name__ == "__main__":
    both = sys.argv[1:] != ["4"]
    print(f"{'ms':>8}  arrives at  what, and the addresses on it")
    for t, who, addr, what in walk(both):
        print(f"{t:>8.2f}  {who:<10}  {what:<31}  {addr}")
    a, b = walk(False)[-1][0], walk(True)[-1][0]
    assert (a, b) == (6 * FAR + 3 * NEAR + WORK, 6 * FAR + 5 * NEAR + WORK)
    print(f"layer 4 alone: {a:.2f} ms. The second layer costs {b - a:.2f} ms, one round trip inside, {(b - a) / b:.2%} of the wait")
