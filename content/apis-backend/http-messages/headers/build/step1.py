# Step 1: read the header lines of a request. Run: python3 step1.py
import string

TOKEN = set(string.ascii_letters + string.digits + "!#$%&'*+-.^_`|~")

class Bad(Exception):
    """The request is refused with 400."""

def read_head(raw):
    """Bytes up to the empty line -> (start line, [(name, value), ...]), in their order."""
    start, *lines = raw.decode("latin-1").split("\r\n\r\n")[0].split("\r\n")
    fields = []
    for line in lines:
        name, colon, value = line.partition(":")
        if not colon or not name or set(name) - TOKEN:
            raise Bad(f"400 bad name in {line!r}")
        if set(value) & set("\r\n\0"):
            raise Bad(f"400 control byte in {line!r}")
        fields.append((name.lower(), value.strip(" \t")))
    return start, fields

def values(fields, name):
    return [v for n, v in fields if n == name]

if __name__ == "__main__":
    head = "GET /v1/orders/ord_7Q2M9KX4 HTTP/1.1\r\n"
    start, fields = read_head((head + "Host: api.orchard.example\r\naccept:application/json\r\n"
                               "X-Forwarded-For: 192.0.2.66\r\nX-Forwarded-For:  198.51.100.7 \r\n\r\n").encode())
    for name, value in fields:
        print(f"{name:16} {value}")
    print("combined:       ", ", ".join(values(fields, "x-forwarded-for")))
    for wrong in ("Authorization : Bearer a", "no colon here", ": no name", " folded line", "Back: x\nSet-Cookie: admin=1"):
        try:
            read_head((head + wrong + "\r\n\r\n").encode())
            print("accepted", repr(wrong))
        except Bad as why:
            print(why)
