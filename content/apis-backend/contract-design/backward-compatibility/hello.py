# The first message of a TLS 1.3 client, as OpenSSL makes it, without a network. Run: python3 hello.py
import ssl, sys
if not ssl.HAS_TLSv1_3: sys.exit(f"hello.py needs a Python with TLS 1.3. This one has {ssl.OPENSSL_VERSION}")
ctx = ssl.create_default_context(); inp, out = ssl.MemoryBIO(), ssl.MemoryBIO()
conn = ctx.wrap_bio(inp, out, server_hostname="api.orchard.example")
try: conn.do_handshake()
except ssl.SSLWantReadError: pass
b = out.read()
def show(what, a, n): print(f"byte {a:4}  {b[a:a + n].hex(' '):24}{what}")
show("record: handshake", 0, 1); show("version of the record: 3.1, TLS 1.0", 1, 2)
show(f"length of the record: {int.from_bytes(b[3:5], 'big')}", 3, 2)
show("message: client hello", 5, 1); show("legacy_version: 3.3, TLS 1.2", 9, 2)
show("length of the old session id: 32", 43, 1)
p = 44 + b[43]; p += 2 + int.from_bytes(b[p:p + 2], "big"); p += 1 + b[p]; end = p + 2 + int.from_bytes(b[p:p + 2], "big"); p += 2
while p < end:
    kind, size = int.from_bytes(b[p:p + 2], "big"), int.from_bytes(b[p + 2:p + 4], "big")
    if kind == 43:
        show("extension 43: supported_versions", p, 2); show(f"its length: {size}", p + 2, 2)
        show(f"{b[p + 4]} bytes of versions", p + 4, 1)
        for i in range(p + 5, p + 4 + size, 2): show({4: "3.4, TLS 1.3", 3: "3.3, TLS 1.2"}[b[i + 1]], i, 2)
        assert b[p + 5:p + 7] == b"\x03\x04"
    p += 4 + size
assert b[9:11] == b"\x03\x03" and b[43] == 32
