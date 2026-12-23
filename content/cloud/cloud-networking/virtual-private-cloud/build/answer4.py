"""Answer 4: two companies that both use 10.40.0.0/16 talk through a translator."""
from ipaddress import ip_address, ip_network
REAL = ip_network("10.40.0.0/16")
SEEN_AS = {5140: ip_network("100.80.0.0/16"), 7300: ip_network("100.81.0.0/16")}   # how the other side sees it
def swap(address, old, new):            # keep the last 16 bits, change the first 16
    return str(new[int(ip_address(address)) - int(old[0])])
def translate(src_net, src, dst):       # a packet leaves src_net for an address in the other's range
    dst_net = next(n for n, r in SEEN_AS.items() if ip_address(dst) in r)
    return dst_net, swap(src, REAL, SEEN_AS[src_net]), swap(dst, SEEN_AS[dst_net], REAL)
there = translate(5140, "10.40.12.7", "100.81.96.15")
back = translate(7300, "10.40.96.15", there[1])
print("there:", there)
print("back: ", back)
assert there == (7300, "100.80.12.7", "10.40.96.15") and back == (5140, "100.81.96.15", "10.40.12.7")
