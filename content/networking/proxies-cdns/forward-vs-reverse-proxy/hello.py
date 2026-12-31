# What a proxy can read in a sealed letter: the real first message of TLS. Run: python3 hello.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "build"))
from step3 import client_hello

def server_name(b):                                 # walks from length to length, as a proxy does
    assert b[0] == 0x16 and b[5] == 1
    at = 5 + 4 + 2 + 32                             # record head, message head, version, random
    at += 1 + b[at]                                 # session id
    at += 2 + int.from_bytes(b[at:at + 2], "big")   # ciphers
    at += 1 + b[at]                                 # compression
    end = at + 2 + int.from_bytes(b[at:at + 2], "big")
    at += 2
    while at < end:
        kind, size = int.from_bytes(b[at:at + 2], "big"), int.from_bytes(b[at + 2:at + 4], "big")
        if kind == 0:
            return at, size
        at += 4 + size

if __name__ == "__main__":
    b = client_hello("www.jeweler.example")
    at, size = server_name(b)
    print(b[:5].hex(" "), "  record: handshake, then its length")
    print(b[5:9].hex(" "), "     message: ClientHello, then its length")
    print("...")
    for part, text in ((b[at:at + 4], "extension 0, server name, 24 bytes"), (b[at + 4:at + 9], "a list of 22 bytes, a host name, 19 bytes"),
                       (b[at + 9:at + 4 + size], None)):
        print(part.hex(" "), " ", text or part.decode())
    assert size == 24 and b[at + 9:at + 28] == b"www.jeweler.example"
