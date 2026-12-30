"""The same order in three forms, byte by byte, and a photo in three forms. Run: python3 wire.py [form|json|multipart|sizes]"""
import base64, json, random, sys
from urllib.parse import quote_from_bytes, urlencode

ORDER = {"film": 58204, "size": "10x15", "finish": "glossy", "copies": 1}
BOUNDARY = "----WebKitFormBoundaryq8Lk2VxT0ZbR7nYc"               # Chromium takes 16 random characters
PHOTO = bytes.fromhex("ffd8ffe000104a46494600 0101".replace(" ", ""))    # the first 13 bytes of a JPEG file

def multipart(fields, file=None):
    parts = [f'--{BOUNDARY}\r\nContent-Disposition: form-data; name="{k}"\r\n\r\n{v}\r\n'.encode() for k, v in fields.items()]
    if file is not None:
        parts.append(f'--{BOUNDARY}\r\nContent-Disposition: form-data; name="photo"; filename="beach.jpg"\r\nContent-Type: image/jpeg\r\n\r\n'.encode() + file + b"\r\n")
    return b"".join(parts) + f"--{BOUNDARY}--\r\n".encode()

BODIES = {"form": ("application/x-www-form-urlencoded", urlencode(ORDER).encode()),
          "json": ("application/json", json.dumps(ORDER, separators=(",", ":")).encode()),
          "multipart": (f"multipart/form-data; boundary={BOUNDARY}", multipart(ORDER, PHOTO))}

def request(kind):
    type_, body = BODIES[kind]
    return f"POST /orders HTTP/1.1\r\nHost: photos.example\r\nContent-Type: {type_}\r\nContent-Length: {len(body)}\r\n\r\n".encode(), body

def show(data):                                                          # each line with its number of bytes, line end included
    for line in data.split(b"\r\n")[:-1] if data.endswith(b"\r\n") else data.split(b"\r\n"):
        end = 2 if data.endswith(b"\r\n") or line != data.split(b"\r\n")[-1] else 0
        text = line.decode() if line.isascii() else line.hex(" ") + "   (13 bytes of the photo)"
        print(f"{len(line) + end:5}  {text}")

if __name__ == "__main__":
    what = sys.argv[1] if len(sys.argv) > 1 else "sizes"
    if what in BODIES:
        head, body = request(what)
        show(head), show(body)
        print(f"head {len(head)} B + body {len(body)} B = {len(head) + len(body)} B")
    else:
        form, js, multi = len(BODIES["form"][1]), len(BODIES["json"][1]), len(multipart(ORDER))
        print(f"the order without a photo: form {form} B, JSON {js} B, multipart {multi} B")
        n = 3_000_000
        photo = random.Random(1).randbytes(n) if hasattr(random.Random, "randbytes") else bytes(random.Random(1).getrandbits(8) for _ in range(n))
        empty = len(multipart({}, b"")) - len(multipart({}))              # boundary, two fields, line ends
        plain = sum(bytes([b]).isalnum() or b in b"*-._ " for b in range(256))
        rows = {"multipart": n + empty, "base64 in JSON": len(base64.b64encode(photo)), "form": len(quote_from_bytes(photo, safe="* ").replace("~", "%7E"))}
        print(f"a photo of {n:,} B, at 8 Mbit/s up:")
        for name, size in rows.items():
            print(f"  {name:15}{size:10,} B {size / n:6.3f} times {size * 8 / 8e6:6.1f} s")
        assert rows["base64 in JSON"] == n * 4 // 3 and abs(rows["form"] / n - (plain + (256 - plain) * 3) / 256) < .005
        print(f"  multipart adds {empty} B, however large the photo is. In a form {plain} of 256 byte values stay one byte, {256 - plain} become three.")
