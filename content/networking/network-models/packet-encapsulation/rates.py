# What the wrapping costs: useful share, packets per second, tunnels. Prints the tables of the page.
# Run: python3 rates.py share, or room, or tunnels, or packets. csv prints the points of the two graphs
import sys

AROUND_IP = 14 + 4                                  # Ethernet header and CRC
OFF_FRAME = 8 + 12                                  # preamble and start mark, gap


def wire(packet):
    return max(64, packet + AROUND_IP) + OFF_FRAME


def share(data, headers=52):
    return data / wire(data + headers)


def per_second(packet, link=10e9):
    return link / (wire(packet) * 8)


assert wire(53) == 91 and wire(1500) == 1538 and wire(46) == 84
assert round(share(44) * 1000) == 328 and round(share(1448) * 1000) == 941
assert round(per_second(46) / 1e4) == 1488

if "csv" in sys.argv:
    for data in (1, 5, 10, 20, 44, 70, 100, 150, 200, 300, 400, 500, 600, 800, 1000, 1200, 1448):
        print(data, round(100 * share(data), 2))
    for packet in (46, 64, 96, 128, 200, 300, 400, 500, 600, 800, 1000, 1200, 1500):
        print(packet, round(per_second(packet) / 1e6, 3))
    raise SystemExit
if "share" in sys.argv:
    print("data  packet  frame  cable  useful")
    for data, headers in (1, 52), (44, 52), (1448, 52), (1428, 72), (8948, 52):
        packet = data + headers
        print(f"{data:4} {packet:7} {wire(packet) - 20:6} {wire(packet):6} {share(data, headers):7.1%}")
if "room" in sys.argv:
    print("full frame                  frame  packet  headers  data")
    for name, tags, mtu, headers in (("TCP without options", 0, 1500, 40), ("with two clock values", 0, 1500, 52),
                                     ("the same, one VLAN tag", 1, 1500, 52), ("the same, two VLAN tags", 2, 1500, 52),
                                     ("IPv6 with clock values", 0, 1500, 72), ("jumbo with clock values", 0, 9000, 52)):
        print(f"{name:26} {mtu + AROUND_IP + 4 * tags:6} {mtu:7} {headers:8} {mtu - headers:5}")
if "tunnels" in sys.argv:
    print("tunnel                added  inner MTU  data  useful")
    for name, added in (("none", 0), ("GRE", 24), ("VXLAN", 50), ("ESP", 54), ("WireGuard", 60),
                        ("VXLAN over IPv6", 70), ("WireGuard over IPv6", 80)):
        data = 1500 - added - 52
        print(f"{name:21} {added:5} {1500 - added:10} {data:5} {data / 1538:7.1%}")
if "packets" in sys.argv:
    print("link          smallest frames/s    each     full frames/s")
    for gbit in 1, 10, 100:
        small, full = per_second(46, gbit * 1e9), per_second(1500, gbit * 1e9)
        print(f"{gbit:3} Gbit/s {small / 1e6:10.3f} million {1e9 / small:7.2f} ns {full / 1e6:7.3f} million")
