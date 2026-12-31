# The same photo inside TLS 1.3: what a capture still shows, and what a key log contains. Nothing leaves this computer.
# Run: python3 tls.py       (needs openssl for a certificate, and a Python with OpenSSL 1.1.1 or later)
import os
import ssl
import subprocess
import sys
import tempfile
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "build"))
from step3 import ANSWER, REQUEST

KINDS = {20: "change cipher spec", 22: "handshake, readable", 23: "sealed"}


def records(stream):                                                # every TLS record begins with 5 readable bytes: kind, version, length
    at = 0
    while at < len(stream):
        size = int.from_bytes(stream[at + 3:at + 5], "big")
        yield stream[at], size, stream[at + 5:at + 5 + size]
        at += 5 + size


def server_name(hello):                                             # walk through the ClientHello to extension 0
    at = 4 + 2 + 32
    at += 1 + hello[at]
    at += 2 + int.from_bytes(hello[at:at + 2], "big")
    at += 1 + hello[at] + 2
    while at < len(hello):
        kind, size = int.from_bytes(hello[at:at + 2], "big"), int.from_bytes(hello[at + 2:at + 4], "big")
        if kind == 0:
            return hello[at + 9:at + 4 + size].decode()
        at += 4 + size


with tempfile.TemporaryDirectory() as folder:
    key, cert, log = (os.path.join(folder, n) for n in ("key.pem", "cert.pem", "keys.log"))
    subprocess.run(["openssl", "req", "-x509", "-newkey", "rsa:2048", "-nodes", "-keyout", key, "-out", cert, "-days", "2",
                    "-set_serial", "1", "-subj", "/CN=www.photos.example", "-addext", "subjectAltName=DNS:www.photos.example"],
                   check=True, capture_output=True)
    one, two = ssl.SSLContext(ssl.PROTOCOL_TLS_CLIENT), ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
    if not hasattr(one, "keylog_filename"):
        sys.exit("this Python's TLS library can't write a key log")
    one.minimum_version = two.minimum_version = ssl.TLSVersion.TLSv1_3
    one.load_verify_locations(cert)
    two.load_cert_chain(cert, key)
    one.keylog_filename = log
    a_in, a_out, b_in, b_out = (ssl.MemoryBIO() for _ in range(4))
    a = one.wrap_bio(a_in, a_out, server_hostname="www.photos.example")
    b = two.wrap_bio(b_in, b_out, server_side=True)
    seen = []

    def carry():                                                    # the cable, with the notebook beside it
        for who, source, to in (("client", a_out, b_in), ("server", b_out, a_in)):
            data = source.read()
            seen.extend((who, *r) for r in records(data))
            to.write(data)

    done = set()
    while len(done) < 2:
        for end in (a, b):
            try:
                end.do_handshake()
                done.add(end)
            except ssl.SSLWantReadError:
                pass
        carry()
    a.write(REQUEST)
    carry()
    b.read(1000)
    before = len(seen)
    b.write(ANSWER)
    carry()
    keys = [line.split() for line in open(log) if not line.startswith("#")]

for who, kind, size, _ in seen[:before]:
    print(f"{who}  {KINDS[kind]:20} {size:6} bytes")
sizes = [size for _, _, size, _ in seen[before:]]
print("server  sealed               ", " + ".join(f"{s:,}" for s in sizes), "bytes")
print("readable name:", server_name(seen[0][3]))
print(f"size of the answer from outside: {sum(sizes) - 17 * len(sizes):,} bytes, really {len(ANSWER):,}")
stream = b"".join(body for *_, body in seen)
print("cookie in the capture:", b"session=" in stream, "    photo's address in the capture:", b"/photos/42" in stream)
print("the key log has", len(keys), "lines:")
for label, random, secret in keys:
    print(f"  {label:33} {len(random) // 2} bytes to find the connection, {len(secret) // 2} bytes of secret")
