# The vote as etcd 3.7 writes it into its log: length, type, checksum, six bytes of promise.
# Run: python3 wal.py               Builds a small log in memory, tears it, and reads it back.
import struct

TABLE = []
for n in range(256):
    for _ in range(8):
        n = n >> 1 ^ (0x82F63B78 if n & 1 else 0)          # CRC-32C, the polynomial of Castagnoli
    TABLE.append(n)

def crc32c(data, crc=0):
    crc ^= 0xFFFFFFFF
    for byte in data:
        crc = TABLE[(crc ^ byte) & 255] ^ crc >> 8
    return crc ^ 0xFFFFFFFF
assert crc32c(b"123456789") == 0xE3069283                   # the known check value

def varint(n):
    out = b""
    while n > 127:
        out, n = out + bytes([n & 127 | 128]), n >> 7
    return out + bytes([n])

def hard_state(term, vote, commit):
    return b"\x08" + varint(term) + b"\x10" + varint(vote) + b"\x18" + varint(commit)

class Log:
    def __init__(self):
        self.data, self.crc = b"", 0
        self.append(4, None)                                # every file begins with the checksum so far
    def append(self, kind, data):
        self.crc = crc32c(data or b"", self.crc)            # runs on over all records
        body = b"\x08" + varint(kind) + b"\x10" + varint(self.crc)
        if data is not None:
            body += b"\x1a" + varint(len(data)) + data
        pad = -len(body) % 8
        length = len(body) | ((0x80 | pad) << 56 if pad else 0)
        self.data += struct.pack("<Q", length) + body + bytes(pad)

def fields(body):
    def number():
        nonlocal at
        n = shift = 0
        while True:
            n, shift, at = n | (body[at] & 127) << shift, shift + 7, at + 1
            if body[at - 1] < 128:
                return n
    at, out = 0, {}
    while at < len(body):
        key = number()
        value = number()
        if key & 7 == 2:
            value, at = body[at:at + value], at + value
        out[key >> 3] = value
    return out

def read(data):
    "the last hard state, and how the log ends: 'end', 'torn' or 'damaged'"
    at, crc, state = 0, 0, None
    while at + 8 <= len(data):
        length = struct.unpack_from("<Q", data, at)[0]
        if length == 0:
            return state, "end"                             # the file was filled with zeros in advance
        size, pad = length & (1 << 56) - 1, length >> 56 & 7
        body = data[at + 8:at + 8 + size + pad]
        try:
            record = fields(body[:size])
            crc = crc32c(record.get(3, b""), crc)
            good = record[2] == crc
        except (IndexError, KeyError):
            good = False
        if not good:
            start = at + 8                                  # is one 512-byte piece of it nothing but zeros?
            edges = [start, *range(start // 512 * 512 + 512, start + len(body), 512), start + len(body)]
            torn = any(not any(data[a:b]) for a, b in zip(edges, edges[1:]))
            return state, "torn" if torn else "damaged"
        if record[1] == 3:
            state = tuple(fields(record[3]).get(k) for k in (1, 2, 3))
        at += 8 + size + pad
    return state, "end"

log = Log()
for index in range(71, 82):                                 # entries 71 to 81 of term 7
    log.append(2, b"\x10\x07\x18" + varint(index) + b"\x22\x0e" + b"deposit   1.00")
log.append(3, hard_state(7, 1, 80))
log.append(3, hard_state(7, 1, 81))
before = len(log.data)
log.append(3, hard_state(8, 2, 81))                         # S3 votes for S2 in term 8
vote = log.data[before:]
print(f"the vote: {len(vote)} bytes, from byte {before} of the file on")
print("  length  ", vote[:8].hex(" "))
print("  type    ", vote[8:10].hex(" "))
print("  checksum", vote[10:16].hex(" "))
print("  data    ", vote[16:18].hex(" "), "|", vote[18:].hex(" "))
print("the first record, with 4 bytes of padding:")
print("          ", log.data[:16].hex(" "))

whole = log.data + bytes(1024 - len(log.data))
first, second = whole[:512], whole[512:]
flipped = bytearray(whole)
flipped[300] ^= 1
print("what a restart reads (term, vote, commit):")
for name, data in (("both sectors written", whole), ("only the first", first + bytes(512)),
                   ("only the second", first[:before] + bytes(8) + second), ("one bit wrong in byte 300", bytes(flipped))):
    state, end = read(data)
    print(f"  {name:27}{str(state):13} {end}")
assert before % 512 == 504 and read(whole) == ((8, 2, 81), "end") and read(first + bytes(512)) == ((7, 1, 81), "torn")
