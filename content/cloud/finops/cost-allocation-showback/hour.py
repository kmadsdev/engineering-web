# One hour of virtual machines, seen three ways. Run: python3 hour.py cluster | commitment | types
import sys
VM, CPUS, OFF = 0.192, 4, 0.28                 # $ per hour, vCPU per machine, discount of the commitment
near = lambda a, b: abs(a - b) < 1e-9

def cluster():                                 # one machine, shared by two pods. CPU only
    cpu = VM / CPUS
    pods = {"checkout": (2, 0.5), "search": (0.5, 1.5)}                 # requested, used
    print(f"{'divide by':14}{'checkout':>10}{'search':>10}{'idle':>10}{'checkout with idle':>20}")
    for rule, f in (("request", lambda r, u: r), ("use", lambda r, u: u), ("the larger", max)):
        c = {p: f(*v) * cpu for p, v in pods.items()}; own = sum(c.values()); idle = VM - own
        assert near(sum(c.values()) + idle, VM)
        print(f"{rule:14}{c['checkout']:10.4f}{c['search']:10.4f}{idle:10.4f}{c['checkout'] * VM / own:20.4f}")
    assert near(0.096 * 0.192 / 0.168, 0.0960 / 0.875)                  # by hand, the larger

def commitment():                              # Payments bought 10 machines, uses 6. Checkout uses 8
    cheap = VM * (1 - OFF); assert near(cheap, 0.13824)
    total = 10 * cheap + 4 * VM; assert near(total, 2.1504)
    print(f"{'rule':34}{'payments':>10}{'checkout':>10}{'sum':>9}")
    for rule, p, c in (("sharing off, 4 stay unused", 10 * cheap, 8 * VM),
                       ("as the provider applies it", 6 * cheap, 4 * cheap + 4 * VM),
                       ("one price for all", 6 * total / 14, 8 * total / 14)):
        print(f"{rule:34}{p:10.4f}{c:10.4f}{p + c:9.4f}")

def types():                                   # December 2026: one machine all month under a savings plan
    h = 744; fee = VM * (1 - OFF) * h
    print(f"{'day':>4}{'unblended':>12}{'amortized':>12}")
    day1, each = fee, fee / 31                 # covered usage and its negation cancel, the fee is on day 1
    for d in (1, 2, 31): print(f"{d:4}{day1 if d == 1 else 0:12.2f}{each:12.2f}")
    print(f" sum{day1:12.2f}{each * 31:12.2f}"); assert round(fee, 2) == 102.85

globals()[sys.argv[1]]()
