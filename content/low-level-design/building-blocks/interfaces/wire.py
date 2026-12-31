# What put, get and list really send: the bytes between HttpStore and the server of build/step3.py.
# A listener stands between the two and writes down what passes. Port and date are masked.
import re, socket, sys, threading
sys.path.insert(0, "build")
from step3 import Server
from step5 import HttpStore, MemoryStore

def message(source, name):                       # one whole request or answer, or b"" at the end of the line
    raw = b""
    while b"\r\n\r\n" not in raw:
        more = source.recv(65536)
        if not more: return b""
        raw += more
    head, body = raw.split(b"\r\n\r\n", 1)
    length = re.search(rb"(?i)content-length: (\d+)", head)
    while length and len(body) < int(length[1]): body += source.recv(65536)
    for line in head.decode().split("\r\n"):
        print(name, re.sub(r"(127.0.0.1:|Date: |Server: ).*", r"\1...", line))
    print(name, f"[an empty line, then {len(body):,} bytes]" + (f" {body.decode()}" if 0 < len(body) < 99 else ""))
    return head + b"\r\n\r\n" + body

def pass_on(door, port):
    with door.accept()[0] as client, socket.create_connection(("127.0.0.1", port), timeout=5) as server:
        client.settimeout(5)
        while True:
            for source, target, name in (client, server, ">"), (server, client, "<"):
                raw = message(source, name)
                if not raw: return
                target.sendall(raw)

with Server(MemoryStore()) as port, socket.create_server(("127.0.0.1", 0)) as door:
    threading.Thread(target=pass_on, args=(door, port), daemon=True).start()
    store = HttpStore(door.getsockname()[1])
    store.put("avatar/42", bytes(18_000))
    print(); print("list gives", store.list(), "\n")
    try: store.get("avatar/43")
    except KeyError: print("get gives a KeyError")
