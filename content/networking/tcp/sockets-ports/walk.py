# Three segments reach the reference server. Which table is read when? Model with set costs, no measurement.
# Run: python3 walk.py
from entry import SLOTS, ehash

HASH, MISS, TCP, WAKE, READ = 0.02, 0.10, 0.70, 4.00, 0.50        # microseconds
SLOT = ehash("198.51.100.80", 443, "192.0.2.10", 51000) % SLOTS
CASES = {
    "data from 192.0.2.10:51000": [
        ("four numbers hashed", HASH), (f"slot {SLOT:,} read", MISS), ("first socket: other hash", MISS),
        ("second socket: all four fit", MISS), ("data in its queue", TCP), ("sleeping program runs", WAKE), ("read(7) returns", READ)],
    "SYN from 192.0.2.77:40112": [
        ("four numbers hashed", HASH), ("its slot read, empty", MISS), ("listeners of 198.51.100.80:443: none", HASH + MISS),
        ("listeners of 0.0.0.0:443: found", HASH + 2 * MISS), ("request noted, SYN-ACK sent", TCP)],
    "data from 192.0.2.10:51999": [
        ("four numbers hashed", HASH), ("its slot read, empty", MISS), ("listeners of 198.51.100.80:443: none", HASH + MISS),
        ("listeners of 0.0.0.0:443: found", HASH + 2 * MISS), ("no SYN: reset sent", TCP)],
}
if __name__ == "__main__":
    print(f"model with set costs in us, nothing measured: hash {HASH}, memory {MISS}, TCP {TCP}, wake {WAKE}, read {READ}")
    for name, steps in CASES.items():
        t = 0
        print(name)
        for what, cost in steps:
            t += cost
            print(f"  {t:5.2f} us  {what}")
    data = CASES["data from 192.0.2.10:51000"]
    assert abs(sum(c for _, c in data[:4]) - (0.02 + 3 * 0.10)) < 1e-9
