# Builds the frames of "Bring a cake" and counts what they cost on the wire. Run: python3 frame.py
import struct
text = b"Bring a cake"
pad = 16 - len(text) % 16                                    # AES-CBC pads to 16 bytes
cipher = 1 + 32 + 4 + 4 + (len(text) + pad) + 8              # version, ratchet key, 2 counters, text, checksum
client_id = bytes.fromhex("3eb0c431c26a19d8f0a27b5c4e11d2a7")
rui0, rui1, ana1, ana0 = 0x5C10_0000_0007_0100, 0x5C10_0000_0007_0101, 0x3A51_0000_0002_0101, 0x3A51_0000_0002_0100
CONV, CLOCK, STORED = 0x7A31, 1_790_000_123_456, 1_790_000_123_605
def frame(kind, body): return struct.pack(">BBH", kind, 0, len(body)) + body
def dump(name, f, upto=None):
    print(f"{name}, {len(f)} bytes")
    for off in range(0, min(len(f), upto or len(f)), 16): print(f"  {off:04x}  {f[off:off+16].hex(' ')}")
send = client_id + struct.pack(">QQB", CONV, CLOCK, 3)
for d in (rui0, rui1, ana1): send += struct.pack(">QH", d, cipher) + bytes(cipher)
send = frame(0x01, send)
sent = frame(0x02, client_id + struct.pack(">QQ", 4712, STORED))
deliver = frame(0x03, struct.pack(">QQQQ", 882, CONV, 4712, ana0) + client_id + struct.pack(">QH", CLOCK, cipher) + bytes(cipher))
ack = frame(0x04, struct.pack(">Q", 882))
hello = frame(0x00, struct.pack(">QQ", rui0, 881) + bytes(32))
dump("SEND, the first 48 of", send, 48); dump("SENT", sent); dump("DELIVER, the first 62 of", deliver, 62); dump("ACK", ack)
assert (len(send), len(sent), len(deliver), len(ack), len(hello)) == (262, 36, 127, 12, 52)
tls, tcpip = 22, 52                                          # TLS 1.3 record, IPv4 + TCP with timestamps
print(f"text {len(text)} B, ciphertext per device {cipher} B, HELLO {len(hello)} B")
print(f"on the wire: SEND {len(send)} + 8 WebSocket + {tls} + {tcpip} = {len(send) + 8 + tls + tcpip} B, DELIVER {len(deliver)} + 4 + {tls} + {tcpip} = {len(deliver) + 4 + tls + tcpip} B")
