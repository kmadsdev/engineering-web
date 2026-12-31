# What Redis Cluster sends when a slot moves key by key: the bytes. Computed, no server is asked. Run: python3 wire.py
from binascii import crc_hqx

def crc64(data):                                            # CRC-64/Redis: polynomial of Jones, mirrored
    c = 0
    for b in data:
        c ^= b
        for _ in range(8): c = c >> 1 ^ (0x95AC9329AC4BC9B5 if c & 1 else 0)
    return c
assert crc64(b"123456789") == 0xE9C6D914C4B8D9CA            # the test value in Redis' own source

def resp(*words):                                           # a command as it goes over the wire
    out = b"*%d\r\n" % len(words)
    for w in words:
        w = w if isinstance(w, bytes) else str(w).encode(); out += b"$%d\r\n%s\r\n" % (len(w), w)
    return out

KEY = "account:7"
crc = crc_hqx(KEY.encode(), 0); slot = crc % 16384
value = b"400.00"
body = bytes([0, len(value)]) + value + (VERSION := 12).to_bytes(2, "little")
dump = body + crc64(body).to_bytes(8, "little")             # type, length, value, version of the format, check sum

if __name__ == "__main__":
    print(f"{KEY}: CRC16 {crc}, slot {slot}")
    print("DUMP payload:", dump.hex(" "), f"({len(dump)} bytes)")
    show = [("source -> target", resp("RESTORE-ASKING", KEY, 0, dump)), ("target -> source", b"+OK\r\n"),
            ("client -> source", resp("GET", KEY)), ("source -> client", f"-ASK {slot} 10.20.19.1:6379\r\n".encode()),
            ("client -> target", resp("ASKING") + resp("GET", KEY)), ("target -> client", b"+OK\r\n" + b"$6\r\n400.00\r\n"),
            ("later, any client", resp("GET", KEY)), ("source -> client", f"-MOVED {slot} 10.20.19.1:6379\r\n".encode())]
    for who, data in show: print(f"{who:18} {len(data):3} bytes  {data!r}")
