# Step 2: keep what has arrived, cut off one message at a time, stay on the line.
# Run: python3 step2.py
import socket
from step1 import answer, picture, start

class Strip:                                    # bytes that have arrived and aren't used yet
    def __init__(self, conn):
        self.conn, self.left = conn, b""

    def more(self):
        data = self.conn.recv(65536)
        if not data:
            raise EOFError                      # the other side has hung up
        self.left += data

    def until(self, mark):                      # cut after a mark, such as an empty line
        while mark not in self.left:
            self.more()
        part, self.left = self.left.split(mark, 1)
        return part

    def take(self, n):                          # cut off exactly n bytes
        while len(self.left) < n:
            self.more()
        part, self.left = self.left[:n], self.left[n:]
        return part

def lines(data):                                # CR LF ends a line, neither may stand alone
    parts = data.decode("latin-1").split("\r\n")
    if any("\r" in part or "\n" in part for part in parts):
        raise ValueError("400 Bad Request: CR or LF alone")
    return parts

def read_head(strip):
    first, *rest = lines(strip.until(b"\r\n\r\n"))
    fields = {}
    for line in rest:
        name, colon, value = line.partition(":")
        if not colon or not name or " " in name or "\t" in name:    # "Name : x", or a folded line
            raise ValueError(f"400 Bad Request: {line!r} is no field")
        name = name.lower()
        if name in fields and name in ("content-length", "transfer-encoding"):
            raise ValueError(f"400 Bad Request: {name} twice")
        fields[name] = value.strip(" \t")
    return first, fields

def number(text, digits, base):                 # int() alone would also take "+5", "-5" and "1_0"
    if not text or set(text) - set(digits):
        raise ValueError(f"400 Bad Request: {text!r} is no length")
    return int(text, base)

def by_length(strip, fields):                   # rule 1: the number stands in front
    return strip.take(number(fields.get("content-length", "0"), "0123456789", 10))

def server(read_body, log):
    def handle(conn):
        strip = Strip(conn)
        try:
            while True:                         # one connection, many requests
                first, fields = read_head(strip)
                method, path, version = first.split(" ")
                body = read_body(strip, fields)
                log.append((first, fields, body))
                conn.sendall(picture(path) if method == "GET" else answer("200 OK", b"noted"))
        except ValueError as error:             # can't be read for sure: refuse and hang up
            conn.sendall(answer("400 Bad Request", str(error).encode()))
            conn.close()
        except (EOFError, OSError):             # nobody is there any more
            conn.close()
    return start(handle)

if __name__ == "__main__":
    log = []
    conn = socket.create_connection(server(by_length, log))
    requests = (b"POST /notes HTTP/1.1\r\nContent-Length: 5\r\n\r\nhello"
                b"GET /photos/42 HTTP/1.1\r\nHost: www.photos.example\r\n\r\n")
    for i in range(len(requests)):              # one byte at a time, as badly as it can come
        conn.sendall(requests[i:i + 1])
    answers = Strip(conn)
    for _ in range(2):
        first, fields = read_head(answers)      # answers are cut by the same rules
        print(first, by_length(answers, fields))
    print("the server read:", [(entry[0], entry[2]) for entry in log])
