# The sums of the page: how many addresses, how long a search takes, what an address costs.
# Run: python3 counts.py
YEAR = 365.25 * 86400
PEOPLE = 8e9                    # the figure that Huston uses for 2025
PER_SECOND = 1e6                # tries of a fast scanner (set)
HOURLY, PRICE = 0.005, 22       # dollars: AWS per hour, mean price of a sale in January 2026

def wait(seconds):
    for size, name in ((YEAR * 1000, "thousand years"), (YEAR, "years"), (86400, "days"), (60, "minutes"), (1, "seconds")):
        if seconds >= size:
            return "%.1f %s" % (seconds / size, name)
    return "%.2f ms" % (seconds * 1000)

SCANS = [("a /24 of IPv4", 8), ("a block /8 of IPv4", 24), ("all of IPv4", 32), ("one IPv6 network, /64", 64)]
rent = HOURLY * 24 * 365
assert round(rent, 2) == 43.80 and 2**96 * 2**32 == 2**128 and len(str(2**128)) == 39

if __name__ == "__main__":
    print("addresses with 32 bits:  %s = %.2f per person" % (format(2**32, ","), 2**32 / PEOPLE))
    print("addresses with 128 bits: %.1e, a number of %d digits" % (2**128, len(str(2**128))))
    print("one /64 holds %s addresses = the old internet %s times" % (format(2**64, ","), format(2**64 // 2**32, ",")))
    print("networks /64 in 2000::/3: %.1e, or %.0f million per person" % (2**61, 2**61 / PEOPLE / 1e6))
    for name, bits in SCANS:
        print("  %-22s %26s addresses  %s" % (name, format(2**bits, ","), wait(2**bits / PER_SECOND)))
    print("AWS: %.2f dollars per address and year, bought once: %d dollars, equal after %.1f months" % (rent, PRICE, PRICE / rent * 12))
    print("IPv6 in a full packet of 1500 bytes: %d instead of %d bytes of data, %.1f %% less" % (
        1500 - 40 - 32, 1500 - 20 - 32, 100 * 20 / 1448))
