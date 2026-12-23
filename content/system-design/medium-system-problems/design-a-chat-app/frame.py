# Builds the SEND frame of "On my way" and counts what it costs on the wire. Run: python3 frame.py
import struct
text = b"On my way"
pad = 16 - len(text) % 16                                    # AES-CBC pads to 16 bytes
cipher = 1 + 32 + 4 + 4 + (len(text) + pad) + 8              # version, ratchet key, 2 counters, body, MAC
client_id = bytes.fromhex("3eb0c431c26a19d8f0a27b5c4e11d2a7")
devices = [0x5C10_0000_0007_0100, 0x5C10_0000_0007_0101, 0x3A51_0000_0002_0101]   # rui.0, rui.1, ana.1
body = client_id + struct.pack(">QQB", 0x7A31, 1_790_000_123_456, len(devices))
for d in devices: body += struct.pack(">QH", d, cipher) + bytes(cipher)
frame = struct.pack(">BBH", 0x01, 0, len(body)) + body
for off in (0, 16, 32): print(f"{off:04x}  {frame[off:off+16].hex(' ')}")
ws, tls, tcpip = 8, 22, 52                                   # masked WebSocket, TLS 1.3 record, IPv4 + TCP
deliver = 4 + 8 + 8 + 8 + 8 + 16 + 8 + 2 + cipher                # header, mailbox, conv, seq, sender, id, clock, len
print(f"text {len(text)} B, ciphertext per device {cipher} B, SEND frame {len(frame)} B, on the wire {len(frame)+ws+tls+tcpip} B")
print(f"DELIVER frame {deliver} B, on the wire {deliver+4+tls+tcpip} B; one TCP ack 52 B")
