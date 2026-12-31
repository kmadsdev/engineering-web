# How long tcpdump may pause before its buffer is full, and how far back a ring of files reaches.
# Run: python3 sizes.py
def slot(kept):                                                     # bytes in Linux's buffer for one packet of an Ethernet card
    align = lambda n, to: -(-n // to) * to
    start = align(68 + 16, 16) + 4 - 14                             # header 68, room for the link header, 4 for a VLAN tag
    return align(start + kept, 8)


def pause(megabytes, bits, kept):                                   # milliseconds until the buffer is full
    pair = slot(kept) + slot(min(kept, 66)) / 2                     # a full packet, and a receipt for every second one
    return megabytes * 2**20 / pair / (bits / (1538 * 8)) * 1000


ROWS = [("2 MiB, whole packets", 2, 1e9, 1514), ("2 MiB, first 128 bytes", 2, 1e9, 128),
        ("64 MiB, whole packets", 64, 1e9, 1514), ("64 MiB, first 128 bytes", 64, 1e9, 128),
        ("2 MiB, whole, 10 Gbit/s", 2, 1e10, 1514), ("64 MiB, whole, 10 Gbit/s", 64, 1e10, 1514)]
if __name__ == "__main__":
    print(f"one packet in the buffer: {slot(1514)} bytes whole, {slot(128)} bytes with -s 128, a receipt {slot(66)}")
    for name, size, bits, kept in ROWS:
        print(f"{name:26}{pause(size, bits, kept):8.1f} ms")
    assert abs(pause(2, 1e9, 1514) - 2097152 / 1676 / 81274 * 1000) < 0.01
    print("ring of 20 files of 100 MB = 2 GB:")
    for name, rate, kept in (("20 Mbit/s, whole", 20e6, 1514), ("20 Mbit/s, -s 128", 20e6, 128),
                             ("1 Gbit/s, whole", 1e9, 1514), ("1 Gbit/s, -s 128", 1e9, 128)):
        seconds = 2e9 / (rate / (1538 * 8) * (16 + kept + (16 + 66) / 2))
        print(f"{name:20}{seconds:8.0f} s = {seconds / 60:6.1f} min")
