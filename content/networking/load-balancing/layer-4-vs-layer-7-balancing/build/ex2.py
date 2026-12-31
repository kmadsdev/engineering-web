# Exercise 2: read a header of the PROXY protocol, version 2, and refuse everything else.
import socket, struct
def read(data, sender, trusted=("10.40.1.3",)):
    if sender not in trusted: return "refused: a stranger may not say who he is"
    if data[:12] != b"\r\n\r\n\0\r\nQUIT\n" or len(data) < 16: return "refused: no header"
    size = struct.unpack("!H", data[14:16])[0]
    if data[12] != 0x21 or data[13] != 0x11 or size < 12 or len(data) < 16 + size: return "refused: not IPv4 over TCP, or cut off"
    a, b, p, q = struct.unpack("!4s4sHH", data[16:28])
    return f"{socket.inet_ntoa(a)}:{p} wanted {socket.inet_ntoa(b)}:{q}, then {data[16 + size:]!r}"
head = bytes.fromhex("0d0a0d0a000d0a515549540a 2111000c c000020a c6336450 c738 01bb")
print(read(head + b"GET /", "10.40.1.3"))
print(read(head[:20], "10.40.1.3"))
print(read(b"GET / HTTP/1.1\r\n", "10.40.1.3"))
print(read(head, "203.0.113.9"))
