# Opens the sample packet of RFC 9001, appendix A.2, with nothing but Python's standard library.
# Run: python3 initial.py        python3 initial.py steps        python3 initial.py flip
# It needs rfc9001-a2.txt next to it. AES is written for reading: too slow and too leaky for real secrets.
import hashlib, hmac, os, sys

def aes(key, block):                                   # AES-128: one block of 16 bytes
    def twice(b): return (b << 1) ^ (0x11b if b & 0x80 else 0)
    global SBOX
    if not SBOX:
        p = q = 1
        while True:                                    # p runs through all values, q is always its inverse
            p ^= twice(p)
            q ^= q << 1; q ^= q << 2; q ^= q << 4; q &= 0xff
            if q & 0x80: q ^= 0x09
            r = q * 0x101
            SBOX[p] = (q ^ r >> 7 ^ r >> 6 ^ r >> 5 ^ r >> 4) & 0xff ^ 0x63
            if p == 1: break
        SBOX[0] = 0x63
    words, rcon = [list(key[i:i + 4]) for i in range(0, 16, 4)], 1
    for i in range(4, 44):
        w = words[i - 1]
        if i % 4 == 0:
            w = [SBOX[b] for b in w[1:] + w[:1]]
            w[0] ^= rcon; rcon = twice(rcon)
        words.append([a ^ b for a, b in zip(words[i - 4], w)])
    keys = [sum(words[i:i + 4], []) for i in range(0, 44, 4)]
    s = [a ^ b for a, b in zip(block, keys[0])]
    for r in range(1, 11):
        s = [SBOX[s[(i + 4 * (i % 4)) % 16]] for i in range(16)]
        if r < 10:
            s = [twice(s[c + i]) ^ twice(s[c + (i + 1) % 4]) ^ s[c + (i + 1) % 4] ^ s[c + (i + 2) % 4] ^ s[c + (i + 3) % 4]
                 for c in range(0, 16, 4) for i in range(4)]
        s = [a ^ b for a, b in zip(s, keys[r])]
    return bytes(s)
SBOX = {}

def open_gcm(key, nonce, sealed, head):                # AES-128-GCM: check the seal, then decrypt
    def times(x, y):
        z = 0
        for i in range(127, -1, -1):
            if y >> i & 1: z ^= x
            x = x >> 1 ^ (0xe1 << 120 if x & 1 else 0)
        return z
    text, tag = sealed[:-16], sealed[-16:]
    h, sum_ = int.from_bytes(aes(key, bytes(16)), "big"), 0
    pad = lambda b: b + bytes(-len(b) % 16)
    data = pad(head) + pad(text) + (len(head) * 8).to_bytes(8, "big") + (len(text) * 8).to_bytes(8, "big")
    for i in range(0, len(data), 16):
        sum_ = times(sum_ ^ int.from_bytes(data[i:i + 16], "big"), h)
    first = int.from_bytes(aes(key, nonce + b"\0\0\0\1"), "big")
    if not hmac.compare_digest((sum_ ^ first).to_bytes(16, "big"), tag):
        raise ValueError("the seal is broken, packet thrown away")
    stream = b"".join(aes(key, nonce + (i + 2).to_bytes(4, "big")) for i in range(len(text) // 16 + 1))
    return bytes(a ^ b for a, b in zip(text, stream))

def expand(secret, label, size):                       # HKDF-Expand-Label of TLS 1.3, one round is enough here
    label = b"tls13 " + label
    info = size.to_bytes(2, "big") + bytes([len(label)]) + label + b"\0"
    return hmac.new(secret, info + b"\1", hashlib.sha256).digest()[:size]

def varint(data, at):
    if at >= len(data): raise ValueError("cut off in the middle of a number")
    size = 1 << (data[at] >> 6)
    if at + size > len(data): raise ValueError("cut off in the middle of a number")
    return int.from_bytes(data[at:at + size], "big") & (1 << 8 * size - 2) - 1, at + size

SALT = bytes.fromhex("38762cf7f55934b34d179ae6a4c80cadccbb7f0a")    # printed in RFC 9001, the same for everybody

def client_keys(cid):
    secret = hmac.new(SALT, cid, hashlib.sha256).digest()
    client = expand(secret, b"client in", 32)
    return expand(client, b"quic key", 16), expand(client, b"quic iv", 12), expand(client, b"quic hp", 16)

def open_initial(packet):
    if len(packet) < 1200: raise ValueError("shorter than 1,200 bytes: no first packet of a client")
    if packet[0] >> 4 != 0xc or packet[1:5] != b"\0\0\0\1" or packet[5] > 20: raise ValueError("not an Initial packet of version 1")
    at = 6 + packet[5]; dcid = packet[6:at]            # everything up to here is readable
    at += 1 + packet[at]                               # the sender's own connection ID, empty here
    size, at = varint(packet, at); at += size          # the token, empty here
    length, at = varint(packet, at)
    if length < 20 or at + length > len(packet): raise ValueError("the length doesn't fit")
    key, iv, hp = client_keys(dcid)
    sample = packet[at + 4:at + 20]
    mask = aes(hp, sample)[:5]
    first = packet[0] ^ mask[0] & 0x0f                 # 1. the mask gives the length of the packet number
    n = (first & 3) + 1
    number = bytes(a ^ b for a, b in zip(packet[at:at + n], mask[1:]))      # 2. and the number itself
    head = bytes([first]) + packet[1:at] + number
    nonce = (int.from_bytes(iv, "big") ^ int.from_bytes(number, "big")).to_bytes(12, "big")
    plain = open_gcm(key, nonce, packet[at + n:at + length], head)          # 3. now the seal can be checked
    return dict(dcid=dcid, length=length, at=at, key=key, iv=iv, hp=hp, sample=sample, mask=mask, first=first,
                number=number, nonce=nonce, head=head, plain=plain)

def hello(data):                                       # the ClientHello of TLS: which extensions does it carry?
    at = 4 + 2 + 32; at += 1 + data[at]; at += 2 + int.from_bytes(data[at:at + 2], "big"); at += 1 + data[at] + 2
    out = {}
    while at < len(data):
        kind, size = int.from_bytes(data[at:at + 2], "big"), int.from_bytes(data[at + 2:at + 4], "big")
        out[kind] = data[at + 4:at + 4 + size]; at += 4 + size
    return out

def load():
    name = os.path.join(os.path.dirname(os.path.abspath(__file__)), "rfc9001-a2.txt")
    return bytes.fromhex(open(name).read())

if __name__ == "__main__":
    what = sys.argv[1] if len(sys.argv) > 1 else "frames"
    if what not in ("frames", "steps", "flip"):
        sys.exit("run it as: python3 initial.py, python3 initial.py steps, or python3 initial.py flip")
    packet = bytearray(load())
    if what == "flip": packet[600] ^= 1                # one bit in the middle
    try: p = open_initial(bytes(packet))
    except ValueError as e: sys.exit(print(e))
    # Expected values, typed by hand from the RFC
    assert p["key"].hex() == "1f369613dd76d5467730efcbe3b1a22d" and p["iv"].hex() == "fa044b2f42a3fd3b46fb255c"
    assert p["hp"].hex() == "9f50449e04a0e810283a1e9933adedd2" and p["mask"].hex() == "437b9aec36"
    assert p["first"] == 0xc3 and p["number"].hex() == "00000002"
    if what == "steps":
        print("connection ID ", p["dcid"].hex(), "  readable")
        for name in ("key", "iv", "hp"): print(f"{name:14}", p[name].hex())
        print("sample        ", p["sample"].hex(), f"  bytes {p['at'] + 4} to {p['at'] + 19}")
        print("mask          ", p["mask"].hex())
        print(f"first byte     {packet[0]:02x} -> {p['first']:02x}    packet number {packet[p['at']:p['at'] + 4].hex()} -> {p['number'].hex()}")
        print("nonce         ", p["nonce"].hex(), "  iv with the packet number mixed in")
    else:
        plain = p["plain"]
        assert plain[0] == 6
        offset, at = varint(plain, 1); size, at = varint(plain, at)
        print(f"{len(packet)} bytes, {len(packet) - 16 - len(plain)} of header, {len(plain)} of content, 16 of seal")
        print(f"frame 06 CRYPTO   offset {offset}, {size} bytes: a ClientHello")
        ext = hello(plain[at:at + size])
        print("  server name    ", ext[0][5:].decode())
        print("  protocol       ", ext[16][3:].decode())
        print("  key share      ", ext[51][6:22].hex(), "...", int.from_bytes(ext[51][4:6], "big"), "bytes")
        rest = plain[at + size:]
        assert not any(rest)
        print(f"frame 00 PADDING  {len(rest)} times")
