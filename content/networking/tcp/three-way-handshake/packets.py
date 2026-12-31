# Builds the three packets of the running example, with real checksums.
# Run: python3 packets.py
import socket
import struct

CLIENT, SERVER = ("192.0.2.10", 51000), ("198.51.100.80", 443)
ISN_C, ISN_S = 0x3A7F10C4, 0xC1E60B52      # chosen
TS_C, TS_S = 0x0A3C5E10, 0x7B20F4A8        # timestamp clocks in ms, chosen


def ones_sum(data):
    """16-bit one's complement sum of the internet checksum."""
    data += b"\0" * (len(data) % 2)
    total = sum(struct.unpack(f"!{len(data) // 2}H", data))
    while total >> 16:
        total = (total & 0xFFFF) + (total >> 16)
    return total


def packet(src, dst, ident, ttl, seq, ack, flags, window, options):
    length = 20 + len(options)
    offset = (length // 4) << 4
    addresses = socket.inet_aton(src[0]) + socket.inet_aton(dst[0])
    pseudo = addresses + struct.pack("!BBH", 0, 6, length)

    def tcp(checksum):
        return struct.pack("!HHIIBBHHH", src[1], dst[1], seq, ack, offset, flags,
                           window, checksum, 0) + options

    def ip(checksum):
        return struct.pack("!BBHHHBBH", 0x45, 0, 20 + length, ident, 0x4000, ttl,
                           6, checksum) + addresses

    segment = tcp(ones_sum(pseudo + tcp(0)) ^ 0xFFFF)
    header = ip(ones_sum(ip(0)) ^ 0xFFFF)
    # A receiver sums everything, checksum included, and must get 0xFFFF.
    assert ones_sum(header) == 0xFFFF and ones_sum(pseudo + segment) == 0xFFFF
    return header + segment


def timestamps(value, echo):
    return struct.pack("!BBII", 8, 10, value, echo)


def syn_options(value, echo):               # MSS, SACK permitted, TS, NOP, WS
    return (struct.pack("!BBHBB", 2, 4, 1460, 4, 2) + timestamps(value, echo)
            + bytes([1, 3, 3, 7]))


packets = [
    ("SYN      0.0 ms, client sends",
     packet(CLIENT, SERVER, 0x5B21, 64, ISN_C, 0, 0x02, 64240, syn_options(TS_C, 0))),
    ("SYN-ACK  200.0 ms, client receives",
     packet(SERVER, CLIENT, 0, 50, ISN_S, ISN_C + 1, 0x12, 65160,
            syn_options(TS_S, TS_C))),
    ("ACK      200.1 ms, client sends",
     packet(CLIENT, SERVER, 0x5B22, 64, ISN_C + 1, ISN_S + 1, 0x10, 502,
            b"\1\1" + timestamps(TS_C + 200, TS_S))),
]
for name, data in packets:
    print(f"{name}, {len(data)} bytes, IP checksum {data[10:12].hex()}, "
          f"TCP checksum {data[36:38].hex()}")
    for start in range(0, len(data), 20):
        row = data[start:start + 20].hex(" ", 2)
        print(f"  {start:02d}  {row}")
