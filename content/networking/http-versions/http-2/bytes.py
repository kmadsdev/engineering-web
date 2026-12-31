# The first bytes of a connection in both directions, cut into frames. Run: python3 bytes.py (or: python3 bytes.py path)
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent / "build"))
from step1 import DATA, END_HEADERS, END_STREAM, HEADERS, SETTINGS, frame  # noqa: E402
from step3 import CODES, Codebook, encode, request  # noqa: E402
from step5 import PREFACE  # noqa: E402


def dump(title, data):
    print(f"{title}: {len(data)} bytes")
    for i in range(0, len(data), 16):
        row = data[i:i + 16]
        print(f"  {i:04x}  {row.hex(' '):47}  {''.join(chr(b) if 32 <= b < 127 else '.' for b in row)}")


if sys.argv[1:] == ["path"]:                               # the Huffman code of the path, letter by letter
    bits = [CODES[ord(c)] for c in "/photos/42"]
    print("  ".join(f"{c}={b}" for c, b in zip("/photos/42", bits)))
    line = "".join(bits)
    print(f"{len(line)} bits, filled up with {-len(line) % 8} one: {int(line + '1' * (-len(line) % 8), 2).to_bytes(7, 'big').hex(' ')}")
    sys.exit()

book, back = Codebook(), Codebook()
first, second = encode(request("/photos/42"), book), encode(request("/photos/43"), book)
answer = encode([(":status", "200"), ("content-length", "5")], back)
dump("1. preface", PREFACE)
dump("2. SETTINGS, window of a stream 6 MiB", frame(SETTINGS, 0, 0, b"\0\x04" + (6 << 20).to_bytes(4, "big")))
dump("3. HEADERS, stream 1", frame(HEADERS, END_HEADERS | END_STREAM, 1, first))
dump("4. HEADERS, stream 3", frame(HEADERS, END_HEADERS | END_STREAM, 3, second))
dump("5. answer: HEADERS, stream 1", frame(HEADERS, END_HEADERS, 1, answer))
dump("6. answer: DATA, stream 1", frame(DATA, END_STREAM, 1, b"a cat"))
plain = "GET /photos/42 HTTP/1.1\r\nHost: www.photos.example\r\nUser-Agent: archive/2\r\nCookie: user=ana\r\n\r\n"
print(f"the same request in HTTP/1.1: {len(plain)} bytes, here {9 + len(first)} and from the second on {9 + len(second)}")
assert (len(first), len(second), len(plain)) == (44, 14, 94)
