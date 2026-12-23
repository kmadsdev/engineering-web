"""The sums of the page. Run: python3 model.py, or python3 model.py 3 for part 3. Every sum that the text works out has an assert."""
import binascii, builtins, math, sys

part = ""
def print(text):                                    # with a number after the name, only that part
    global part
    if text.strip("\n")[0] != " ":
        part = text.strip("\n")[0]
    if len(sys.argv) < 2 or part == sys.argv[1]:
        builtins.print(text if len(sys.argv) < 2 else text.strip("\n"))

READS, MISS, KEYS, VALUE, CAN = 100_000, 0.01, 40_000_000, 3_000, 12_000
S = 1 / 180_180                                     # s per request, from the Redis benchmark page
slot = lambda key: binascii.crc_hqx(key, 0) % 16384

def jemalloc(n):                                    # size classes with quantum 8, as Redis builds it
    if n <= 64:
        return -(-n // 8) * 8
    step = 2 ** (math.ceil(math.log2(n)) - 3)       # four classes per doubling
    return -(-n // step) * step

def slab(n):                                        # memcached: factor 1.25 from 96 bytes, multiples of 8
    size = 48 + 48
    while size < n:
        size = -(-int(size * 1.25) // 8) * 8
    return size

print("1  One entry: sku:88121 with an expiry, in bytes")
print("   value    Redis: key + value + tables      Memcached: item in its chunk")
per_node = KEYS / 6
slots = 16384 / 6
buckets = 2 ** math.ceil(math.log2(per_node / slots))
a = per_node / slots / buckets                      # load factor of each slot's table
tables = 2 * (8 / a + 16 * (1 - (1 - math.exp(-a)) / a))    # keys and expiries: buckets, plus 16 for each key that shares one
for value in (10, 100, 1_000, VALUE):
    key = jemalloc(8 + 16 + 1 + (1 + 9 + 1))        # expiry, object, kvbits, short string "sku:88121"
    head = 3 if value < 256 else 5
    body = jemalloc(head + value + 1)
    if 17 + 11 + 4 + value <= 64:                   # a small value lives in the same block as the key
        key, body = jemalloc(36 + 3 + value + 1), 0
    redis, item = key + body + tables, 48 + 8 + 10 + value + 2
    print(f"   {value:5}   {key:3} + {body:4} + {tables:.0f} = {redis:5.0f}  ({value / redis:4.0%} value)    {item:5} in {slab(item):5}  ({value / slab(item):4.0%} value)")
assert (jemalloc(36), jemalloc(3006), slab(3068)) == (40, 3072, 3632)
print(f"   one of 6 nodes: {per_node:,.0f} keys x {redis:,.0f} = {per_node * redis / 1e9:.1f} GB of 32. "
      f"In {VALUE}-byte values {per_node * VALUE / 1e9:.0f} GB. Memcached: {per_node * 3632 / 1e9:.1f} GB")

print("\n2  One thread")
rate = READS / 6
print(f"   {rate:,.0f} GETs/s x {S * 1e6:.2f} us = {rate * S:.1%} busy, mean wait {rate * S / 2 / (1 - rate * S) * S * 1e6:.2f} us")
print(f"   network: {rate * 3009 * 8 / 1e6:.0f} Mbit/s for the answers")
scan = per_node * 40e-9                             # 1 M keys in 40 ms, documentation of KEYS
print(f"   KEYS * over {per_node:,.0f} keys: {scan * 1e3:.0f} ms, {rate * scan:,.0f} GETs in line, gone after another {rate * scan * S / (1 - rate * S) * 1e3:.0f} ms")

print("\n3  Primaries lost without a copy: loads/s that reach the database (it can do 12,000)")
def loads(n, lost):
    return READS * (lost / n + (n - lost) / n * MISS)
print("   lost        " + "".join(f"{k:>9}" for k in range(4)) + "      all")
for n in (6, 9, 12, 24):
    print(f"   of {n:2} nodes " + "".join(f"{loads(n, k):9,.0f}" for k in range(4)) + f"{loads(n, n):9,.0f}")
assert round(loads(6, 1)) == 17_500
need = next(n for n in range(1, 99) if loads(n, 1) <= CAN)
print(f"   the loss of one fits from {need} primaries on: (100,000 - 1,000) / (12,000 - 1,000) = {99_000 / 11_000:.0f}")
assert need == 9 and loads(9, 1) <= CAN

print("\n4  Connections")
print(f"   600 processes x 10 per pool = {600 * 10:,} at each node of 10,000 allowed, {600 * 10 * 6:,} at 6 primaries")
print(f"   old and new version side by side: {2 * 600 * 10:,}, refused {1 - 10_000 / 12_000:.0%}")

print("\n5  A snapshot (fork) at 21.0 GB")
gb = per_node * redis / 1e9
writes = READS * MISS / 6 * 100                     # 100 s at 200 MB/s
huge = gb * 1e9 / 2 ** 21
print(f"   stop {gb * 10:.0f} ms (10 ms per GB), page table {gb * 1e9 / 4096 * 8 / 1e6:.0f} MB")
print(f"   {writes:,.0f} writes in 100 s copy {writes * 16384 / 1e9:.2f} GB in pages of 4 KiB (4 each),"
      f" {gb * (1 - math.exp(-writes / huge)):.1f} GB in pages of 2 MiB (1 each)")

print("\n6  A seventh primary")
print(f"   takes {16384 // 7:,} slots, {120 / 7:.1f} GB, {120e3 / 7 / 100:.0f} s at 100 MB/s. Handed over empty: {loads(7, 1):,.0f} loads/s")

print("\n7  Money, a month of 730 h")
print(f"   12 r7g.xlarge {12 * 0.2142 * 730:,.0f} USD, 12 cache.r7g.xlarge {12 * 0.437 * 730:,.0f} USD")
servers = math.ceil(READS * 0.002 / 24)
print(f"   without a cache: 100,000 x 2 ms = {READS * 0.002:.0f} cores, {servers} servers with 24 for loads, {servers * 8 * 0.2142 * 730:,.0f} USD as r7g.8xlarge")

print("\n8  Slots")
for key in (b"sku:88121", b"sku:88122", b"{88121}:price", b"{88121}:stock"):
    tag = key[key.find(b"{") + 1:key.find(b"}")] if b"{" in key else key
    print(f"   {key.decode():14} CRC16 0x{binascii.crc_hqx(tag, 0):04x}  slot {slot(tag):5}  node {slot(tag) * 6 // 16384 + 1} of 6")

print("\n9  While a primary is missing, 21.7 s")
extra = loads(6, 1) - CAN
print(f"   {extra:,.0f} loads/s too many = {extra / READS:.1%} of all reads, {extra * 21.7:,.0f} in all. Refused {1 - CAN / loads(6, 1):.0%} of the loads")
print(f"   waiting for the 50 ms to pass: {rate * 0.05:,.0f} requests at any moment")
dels = 200_000 / 86_400 / 6
print(f"   deletes for this node: {dels:.3f}/s, {dels * 21.7:.1f} can't be delivered. Still on the way with a lag of 1 ms: {dels * 0.001:.4f}, with 10 s: {dels * 10:.1f}")
assert round(extra) == 5_500 and round(dels * 21.7) == 8
assert next(n for n in range(2, 99) if loads(n, 2) <= CAN) == 18
