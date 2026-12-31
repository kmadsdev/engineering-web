# Step 3: the codebook of both offices, HPACK. Run: python3 step3.py ana (or: python3 step3.py lost)
import sys

STATIC = [tuple((line + "=").split("=")[:2]) for line in (
    ":authority;:method=GET;:method=POST;:path=/;:path=/index.html;:scheme=http;:scheme=https;:status=200;:status=204"
    ";:status=206;:status=304;:status=400;:status=404;:status=500;accept-charset;accept-encoding=gzip, deflate;accept"
    "-language;accept-ranges;accept;access-control-allow-origin;age;allow;authorization;cache-control;content-disposi"
    "tion;content-encoding;content-language;content-length;content-location;content-range;content-type;cookie;date;et"
    "ag;expect;expires;from;host;if-match;if-modified-since;if-none-match;if-range;if-unmodified-since;last-modified;"
    "link;location;max-forwards;proxy-authenticate;proxy-authorization;range;referer;refresh;retry-after;server;set-c"
    "ookie;strict-transport-security;transfer-encoding;user-agent;vary;via;www-authenticate").split(";")]
LENGTHS = ("ISXXXXXXXTZXXZXXXXXXXXZXXXXXXXXXBFFHIBDGFFDGDBBBAAABBBBBBBCDKBHFIBCCCCCCCCCCCCCCCCCCCCCCDCDIOIJBKABABABBBACCBBBA"
           "BCBAABCCCCCKGJIXPRPPRRRSRSSSSSTSTTRSTSSSSQRSRSSTRQPRRSSQSRRTQRSSQQRQSRSSPRRRSRRSVVPORSRUVVVWWVTUOQVWWVWTQQVVXWWW"
           "PTPQRQQSRRUUTTVSVWVVWWWWWXWWWWWVZ")
CODES, code, before = {}, 0, 5                            # Huffman: A = 5 bits ... Z = 30 bits, for the bytes 0 to 255 and the end
for symbol in sorted(range(257), key=lambda s: (LENGTHS[s], s)):
    bits = ord(LENGTHS[symbol]) - 60
    code, before = code << (bits - before), bits
    CODES[symbol], code = format(code, f"0{bits}b"), code + 1
SYMBOLS = {bits: symbol for symbol, bits in CODES.items()}


def number(value, prefix, first=0):
    """An integer that starts in the last bits of a byte. The bits in front of it are given in first."""
    full = (1 << prefix) - 1
    if value < full:
        return bytes([first | value])
    out, value = [first | full], value - full
    while value >= 128:
        out, value = out + [value % 128 + 128], value // 128
    return bytes(out + [value])


def read_number(data, at, prefix):
    value, shift = data[at] & ((1 << prefix) - 1), 0
    if value == (1 << prefix) - 1:
        while True:
            at += 1
            value, shift = value + ((data[at] & 127) << shift), shift + 7
            if shift > 28:
                raise ValueError("number too long")
            if data[at] < 128:
                break
    return value, at + 1


def text(words):
    bits = "".join(CODES[b] for b in words.encode())
    bits += "1" * (-len(bits) % 8)
    return number(len(bits) // 8, 7, 0x80) + int("1" + bits, 2).to_bytes(len(bits) // 8 + 1, "big")[1:]


def read_text(data, at):
    packed = data[at] & 0x80
    size, at = read_number(data, at, 7)
    raw = data[at:at + size]
    if len(raw) < size:
        raise ValueError("text is cut off")
    if packed:
        out, bits = bytearray(), ""
        for bit in "".join(format(b, "08b") for b in raw):
            bits += bit
            if bits in SYMBOLS:
                if SYMBOLS[bits] == 256:
                    raise ValueError("end sign inside a text")
                out.append(SYMBOLS[bits])
                bits = ""
        if len(bits) > 7 or "0" in bits:
            raise ValueError("bad filling")
        raw = bytes(out)
    return raw.decode("latin-1"), at + size


class Codebook:
    def __init__(self, room=4096):
        self.new, self.used, self.room = [], 0, room      # the newest phrase first: number 62

    def add(self, name, value):
        self.new.insert(0, (name, value))
        self.used += len(name) + len(value) + 32
        while self.used > self.room:                      # the oldest phrase falls out
            old = self.new.pop()
            self.used -= len(old[0]) + len(old[1]) + 32

    def get(self, n):
        if not 0 < n <= 61 + len(self.new):
            raise ValueError(f"no number {n} in the book")
        return (STATIC + self.new)[n - 1]


def encode(fields, book):
    out = b""
    for name, value in fields:
        lines = STATIC + book.new
        if (name, value) in lines:
            out += number(lines.index((name, value)) + 1, 7, 0x80)
            continue
        known = next((i + 1 for i, line in enumerate(lines) if line[0] == name), 0)
        keep = name != ":path"                            # a path hardly ever comes twice
        out += number(known, 6, 0x40) if keep else number(known, 4)
        out += (b"" if known else text(name)) + text(value)
        if keep:
            book.add(name, value)
    return out


def decode(data, book):
    fields, at = [], 0
    try:
        while at < len(data):
            first = data[at]
            if first & 0x80:
                n, at = read_number(data, at, 7)
                fields.append(book.get(n))
            elif first & 0xE0 == 0x20:                    # "the book gets smaller", only allowed at the start
                size, at = read_number(data, at, 5)
                if fields or size > 4096:
                    raise ValueError("bad size of the book")
                book.room = size
                while book.used > size:
                    old = book.new.pop()
                    book.used -= len(old[0]) + len(old[1]) + 32
            else:
                keep = bool(first & 0x40)
                n, at = read_number(data, at, 6 if keep else 4)
                name, at = (book.get(n)[0], at) if n else read_text(data, at)
                value, at = read_text(data, at)
                fields.append((name, value))
                if keep:
                    book.add(name, value)
    except IndexError:
        raise ValueError("block is cut off") from None
    return fields


def request(path, host="www.photos.example"):
    return [(":method", "GET"), (":scheme", "https"), (":authority", host), (":path", path),
            ("user-agent", "archive/2"), ("cookie", "user=ana")]


if __name__ == "__main__":
    bruno, edith, lost = Codebook(), Codebook(), sys.argv[1:] == ["lost"]
    telegrams = [request("/photos/42"), request("/photos/43"), request("/photos/44")]
    if lost:
        telegrams = [request(path, host)[:4] for path, host in (("/logo", "img.photos.example"), ("/photos/42", "www.photos.example"), ("/photos/43", "www.photos.example"))]
    for turn, fields in enumerate(telegrams, 1):
        block = encode(fields, bruno)
        print(f"telegram {turn}: {len(block)} bytes  {block.hex(' ')}")
        if lost and turn == 2:
            print("    Ana takes it back. Edith throws it away unread, with the new phrase in it")
            continue
        for name, value in decode(block, edith):
            print(f"    {name}: {value}")
    for who, book in ("Bruno", bruno), ("Edith", edith):
        print(f"{who}'s book:", "  ".join(f"{62 + i} = {value}" for i, (_, value) in enumerate(book.new)))
