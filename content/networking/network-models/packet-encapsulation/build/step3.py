# Step 3: the receiver. Each header says what comes next and how long it is.
# Run: python3 step3.py, or python3 step3.py bit, or python3 step3.py long
import sys
from step2 import *


def flip(data, at, mask=0x01):
    return data[:at] + bytes([data[at] ^ mask]) + data[at + 1:]


def unwrap(frame):
    seen = []
    seen.append("CRC " + ("ok" if crc(frame[:-4]) == frame else "WRONG"))
    kind, packet = frame[12:14].hex(), frame[14:-4]
    if kind != "0800":
        return seen + [f"EtherType {kind}: not for me"], b""
    head = (packet[0] & 15) * 4                            # length of the IP header
    total = int.from_bytes(packet[2:4], "big")             # a claim of the sender
    if not 20 <= head <= total - 20 <= len(packet) - 20:
        return seen + [f"IP says {total} bytes, {len(packet)} arrived: thrown away"], b""
    packet = packet[:total]                                # cut off padding
    seen.append("IP checksum " + ("ok" if ones_sum(packet[:head]) == 0xFFFF else "WRONG"))
    if packet[9] != 6:
        return seen + [f"protocol {packet[9]}: not TCP"], b""
    segment = packet[head:]
    seen.append("TCP checksum " + ("ok" if ones_sum(pseudo(packet) + segment) == 0xFFFF else "WRONG"))
    start = (segment[12] >> 4) * 4                         # length of the TCP header
    if not 20 <= start <= len(segment):
        return seen + [f"TCP header of {start} bytes: thrown away"], b""
    return seen + [f"port {int.from_bytes(segment[2:4], 'big')}"], segment[start:]


if __name__ == "__main__":
    frame = flip(FRAME, 70) if "bit" in sys.argv else FRAME
    if "long" in sys.argv:                                 # a sender that claims 1,500 bytes, with a right checksum
        frame = crc(ethernet(fill(put(REQUEST, 2, 1500))))
    seen, data = unwrap(frame)
    print(", ".join(seen))
    print(data)
