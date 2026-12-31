# The novel crosses 15 links. Every link checks its own CRC, station 7 has bad memory.
# Run: python3 end_to_end.py
import hashlib
import sys
import zlib
sys.path.insert(0, "build")
from step1 import CARD, novel
from step2 import checksum


def bad_memory(data, number):
    """Every 100th packet: one flipped bit. Every 150th: two 16-bit words change places."""
    data = bytearray(data)
    if number % 100 == 50:
        data[700] ^= 0x04
    if number % 150 == 60:
        data[600:602], data[640:642] = data[640:642], data[600:602]
    return bytes(data)


text = novel()
packets = [text[i:i + CARD] for i in range(0, len(text), CARD)]
crc_errors, tcp_errors, received = 0, 0, []
for number, data in enumerate(packets, 1):
    current = data
    for link in range(1, 16):
        crc = zlib.crc32(current)                   # added when the frame goes out
        arrived = current                           # the cable itself changes nothing
        crc_errors += zlib.crc32(arrived) != crc
        current = bad_memory(arrived, number) if link == 7 else arrived     # link 7 leads to station 7
    if checksum(current) != checksum(data):         # the sender's checksum travels with the data
        tcp_errors += 1
        current = data                              # the receiver drops it, the sender repeats it
    received.append(current)
result = b"".join(received)
wrong = sum(a != b for a, b in zip(text, result))
print(f"packets {len(packets)}, link checks {15 * len(packets):,}")
print(f"errors seen by a link CRC         {crc_errors}")
print(f"errors seen by the TCP checksum   {tcp_errors}")
print(f"wrong letters in the saved novel  {wrong}")
print(f"SHA-256 equal: {hashlib.sha256(text).digest() == hashlib.sha256(result).digest()}")
assert (crc_errors, tcp_errors, wrong) == (0, 3, 8)
