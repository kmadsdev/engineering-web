# When did the free blocks of IPv4 run out? Reads IANA's list of the 256 blocks, ipv4-blocks.tsv.
# Run: python3 pool.py
import os, collections

HERE = os.path.dirname(os.path.abspath(__file__))
rows = [line.rstrip("\n").split("\t") for line in open(os.path.join(HERE, "ipv4-blocks.tsv")) if line[0] != "#"]
usable = [r for r in rows if r[2] != "RESERVED"]
given = collections.Counter(int(r[1][:4]) for r in usable)
free, table = len(usable), {}
for year in range(1981, 2012):
    free -= given[year]
    table[year] = free
assert len(rows) == 256 and free == 0

if __name__ == "__main__":
    print("%d blocks, %d reserved, %d to give away" % (len(rows), len(rows) - len(usable), len(usable)))
    print("year  given away  left at the end")
    for year in [1981, 1995, 2000, 2005, 2007, 2009, 2010, 2011]:
        since = [y for y in table if y <= year and (year == 1981 or y > last)]
        print("%d  %10d  %4d" % (year, sum(given[y] for y in since), table[year]))
        last = year
    print("last five:", ", ".join("%s to %s" % (r[0], r[3]) for r in rows if r[1] == "2011-02"))
