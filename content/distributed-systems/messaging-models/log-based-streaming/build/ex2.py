# Exercise 2: how long does a new clerk need for old books, while the ship goes on writing?
def hours(old, reads, writes):                     # lines, lines an hour, lines an hour
    return None if reads <= writes else old / (reads - writes)

if __name__ == "__main__":
    old, writes = 100_000, 100
    for reads in (100, 110, 200, 1100):
        t = hours(old, reads, writes)
        print("%5d lines an hour:" % reads, "never" if t is None else "%6.0f hours, and %d lines were read" % (t, reads * t))
        if t:                                      # everything written until then has been read
            assert abs(reads * t - (old + writes * t)) < 1e-6
