# Step 3: bodies in pieces, for a sender that doesn't know the length yet.
# Run: python3 step3.py
import socket
from step2 import Strip, by_length, lines, number, read_head, server

def by_pieces(strip, fields):                   # rule 2: each piece brings its own number
    if "transfer-encoding" not in fields:
        return by_length(strip, fields)
    if fields["transfer-encoding"].lower() != "chunked":        # don't guess, refuse
        raise ValueError("400 Bad Request: unknown coding")
    body = b""
    while True:
        line = lines(strip.until(b"\r\n"))[0]
        size = number(line.split(";")[0].rstrip(" \t"), "0123456789abcdefABCDEF", 16)  # hex, extensions ignored
        if size == 0:
            while lines(strip.until(b"\r\n"))[0]:         # fields may follow, then an empty line
                pass
            return body
        body += strip.take(size)
        if strip.take(2) != b"\r\n":            # the line end behind each piece
            raise ValueError("400 Bad Request: piece longer than its size")

def in_pieces(parts):
    return b"".join(b"%x\r\n%s\r\n" % (len(p), p) for p in parts) + b"0\r\n\r\n"

if __name__ == "__main__":
    log = []
    conn = socket.create_connection(server(by_pieces, log))
    body = in_pieces([b"Dear diary, ", b"today I saw a cat."])
    print("on the wire:    ", body)
    conn.sendall(b"POST /notes HTTP/1.1\r\nTransfer-Encoding: chunked\r\n\r\n" + body)
    answers = Strip(conn)
    first, fields = read_head(answers)
    print("answer:         ", first, by_length(answers, fields))
    print("the server read:", log[0][2])
