# The 160 points of one server as libketama makes them: 40 MD5 digests, four numbers of 32 bits from each.
# python3 ketama.py
import hashlib
import struct

SERVER = "10.0.1.5:11211"

digest = hashlib.md5(f"{SERVER}-0".encode()).digest()
print(f'MD5("{SERVER}-0") =', digest.hex(" "))
for n in range(4):
    raw = digest[4 * n:4 * n + 4]
    print(f"  bytes {4 * n:2} to {4 * n + 3:2}: {raw.hex(' ')}  ->  0x{struct.unpack('<I', raw)[0]:08x} = {struct.unpack('<I', raw)[0]:,}")
points = [p for k in range(40) for p in struct.unpack("<4I", hashlib.md5(f"{SERVER}-{k}".encode()).digest())]
key = struct.unpack("<I", hashlib.md5(b"farm:7").digest()[:4])[0]
print(f"points of this server: {len(points)}, the key farm:7 is at 0x{key:08x}")
for servers in (5, 100, 1000):
    entries = servers * 160
    print(f"{servers:5} servers: {entries:7,} points x 8 bytes = {entries * 8 / 1000:8,.1f} KB, {len(bin(entries - 1)) - 2} steps of the search")
