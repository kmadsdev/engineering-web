# The smuggled request in slow motion: which bytes lie in the server's buffer, and when.
# Run: python3 slowrun.py
# Set: proxy to server 0.25 ms one way, 5 ms of work per request, Ana comes 40 ms after Silas.
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "build"))
from step2 import Strip, by_length, read_head
from step3 import by_pieces
from step4 import ANA, SILAS

WAY, WORK, GAP = 0.25, 5, 40

def show(t, text, buffer=None):
    print(f"{t:6.2f} ms  {text}" + ("" if buffer is None else f"   [buffer: {len(buffer)} bytes]"))

def main():
    at_proxy = Strip(None)
    at_proxy.left = SILAS
    head = SILAS.index(b"\r\n\r\n") + 4
    read_head(at_proxy)
    body = by_length(at_proxy, {"content-length": "40"})
    show(0, f"Silas's request at the proxy: head {head}, body {len(body)}, whole {len(SILAS)} bytes")
    assert at_proxy.left == b"" and head + len(body) == len(SILAS)
    buffer = Strip(None)
    buffer.left = SILAS
    show(WAY, "all of it at the server", buffer.left)
    first, fields = read_head(buffer)
    show(WAY, f"head read: {first}", buffer.left)
    by_pieces(buffer, fields)
    show(WAY, "piece of size 0 read, the body is over", buffer.left)
    show(WAY + WORK, "answer 1 leaves the server")
    show(2 * WAY + WORK, "the proxy gives answer 1 to Silas", buffer.left)
    show(GAP, f"Ana's request at the proxy: {len(ANA)} bytes, no body")
    buffer.left += ANA
    show(GAP + WAY, "Ana's bytes land behind the leftover", buffer.left)
    first, fields = read_head(buffer)
    show(GAP + WAY, f"head read: {first}", buffer.left)
    for name, value in fields.items():
        print(f"{'':11}{name}: {value}")
    show(GAP + WAY + WORK, "answer 2 leaves the server: a wolf")
    show(GAP + 2 * WAY + WORK, "the proxy gives answer 2 to Ana")

main()
