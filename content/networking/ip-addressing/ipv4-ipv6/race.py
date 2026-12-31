# The race on paper: what a customer waits, for each speed of IPv6 and each way to try.
# Run: python3 race.py
DNS, V4, HEAD = 20, 200, 250          # ms: resolver, there and back to Frankfurt, head start
NEVER = float("inf")

def together(v6, v4=V4, head=HEAD):   # Happy Eyeballs: the first try goes on while the second runs
    return min(v6, min(v6, head) + v4) if v6 > head else v6

def cut(v6, limit, v4=V4):            # the first try is ended after the limit, then comes the second
    return v6 if v6 < limit else limit + v4

def story(v6):                        # from the question to the first byte of the answer
    connected = DNS + together(v6)
    events = [(0, "two questions to the resolver"), (DNS, "both answers, SYN over IPv6")]
    if v6 > HEAD:
        events.append((DNS + HEAD, "SYN over IPv4 too"))
    way = "IPv6" if v6 <= HEAD + V4 else "IPv4"
    return events + [(connected, "connected over " + way), (connected + V4, "encryption agreed (TLS 1.3)"),
                     (connected + 2 * V4, "first byte of the page")]

assert story(200)[-1][0] == 20 + 200 + 200 + 200 == 620
assert story(NEVER)[-1][0] == 20 + 250 + 200 + 200 + 200 == 870

if __name__ == "__main__":
    for name, v6 in (("IPv6 healthy", 200), ("IPv6 broken", NEVER)):
        print(name)
        for t, what in story(v6):
            print("%5d ms  %s" % (t, what))
    print("\nIPv6 needs   together   cut after 250   cut after 500   one after the other")
    for v6 in (100, 200, 300, 400, 600, 1000, NEVER):
        last = v6 if v6 < NEVER else 131000 + V4
        print("%10s   %8d   %13d   %13d   %19d" % ("never" if v6 == NEVER else "%d ms" % v6, together(v6), cut(v6, 250), cut(v6, 500), last))
    print("\nhead start   healthy IPv6: asked twice   broken IPv6: connected after")
    for head in (100, 200, 250, 300, 2000):
        print("%7d ms   %-25s   %d ms" % (head, "yes" if 200 > head else "no", together(NEVER, head=head)))
