# The first message of TLS 1.3, made by this computer's own TLS library. Run: python3 hello.py
import ssl

context = ssl.create_default_context()
context.minimum_version = ssl.TLSVersion.TLSv1_2
inbox, outbox = ssl.MemoryBIO(), ssl.MemoryBIO()
client = context.wrap_bio(inbox, outbox, server_hostname="publisher.example")
try:
    client.do_handshake()
except ssl.SSLWantReadError:
    pass                                            # it waits for an answer, the message lies in the outbox
hello = outbox.read()
if not ssl.HAS_TLSv1_3:
    raise SystemExit("This Python's TLS library doesn't know TLS 1.3.")
names = {b"\x03\x01": "TLS 1.0", b"\x03\x03": "TLS 1.2", b"\x03\x04": "TLS 1.3"}
at = 43                                             # record 5, message head 4, version 2, random 32
session = hello[at]
at += 1 + session
at += 2 + int.from_bytes(hello[at:at + 2], "big")   # the list of ciphers
at += 1 + hello[at] + 2                             # compression, length of the extensions
print(f"byte 1-2    {hello[1:3].hex(' ')}         outer version:  {names[hello[1:3]]}")
print(f"byte 9-10   {hello[9:11].hex(' ')}         inner version:  {names[hello[9:11]]}")
print(f"byte 43     {hello[43:44].hex()}            session number: {session} bytes, only there because TLS 1.2 had one")
while at < len(hello):
    kind, size = int.from_bytes(hello[at:at + 2], "big"), int.from_bytes(hello[at + 2:at + 4], "big")
    if kind == 43:
        body = hello[at + 5:at + 4 + size]
        print("extension 43:", ", ".join(f"{body[i:i + 2].hex(' ')} = {names[body[i:i + 2]]}" for i in range(0, len(body), 2)))
    at += 4 + size
