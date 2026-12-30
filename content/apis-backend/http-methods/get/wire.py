# The bytes of one look and of the second look. Run: python3 wire.py
import os, socket, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "build"))
from step1 import open_house
from step5 import Shaky
Shaky.date_time_string = lambda self, t=None: "Sat, 14 Mar 2026 09:00:00 GMT"      # so that each run prints the same
Shaky.version_string = lambda self: "auction"
port = open_house(Shaky)
def talk(*lines):
    data = ("\r\n".join(lines) + "\r\n\r\n").encode()
    with socket.create_connection(("127.0.0.1", port), timeout=5) as line:
        line.sendall(data); line.shutdown(socket.SHUT_WR); reply = b""
        while part := line.recv(4096): reply += part
    for mark, message in ((">", data), ("<", reply)):
        head, _, body = message.partition(b"\r\n\r\n")
        for text in head.decode().split("\r\n") + [""]: print(mark, text)
        if body: print(mark, body.decode())
        print(f"  ({len(message)} bytes, {len(body)} of them content)")
    return data, reply
ask = ("GET /lots/212 HTTP/1.1", "Host: auction.example", "User-Agent: Ida")
data, reply = talk(*ask)
print("first 13 bytes:", data[:13].hex(" "))
tag = next(l for l in reply.decode().split("\r\n") if l.startswith("ETag")).split(": ")[1]
talk(*ask, "If-None-Match: " + tag)
