# Step 5: a server that speaks real HTTP/2, and a guest who takes everything back.
# Run: python3 step5.py ana (or: flood naive, flood counted, node, serve)
import os
import pathlib
import shutil
import socket
import subprocess
import sys
import threading
import time
from step1 import ACK, CONTINUATION, DATA, END_HEADERS, END_STREAM, GOAWAY, HEADERS, PING, RST_STREAM, SETTINGS, WINDOW_UPDATE, cut, frame
from step3 import Codebook, decode, encode, request
from step4 import Sender

PREFACE = b"PRI * HTTP/2.0\r\n\r\nSM\r\n\r\n"
PAGES = {"/photos/42": b"a cat", "/photos/13": b"a wolf", "/catalog": b"catalog " * 25_000}
AT_ONCE, REFUSALS, WORK = 100, 100, 1.0                   # streams at once, refusals until goodbye, seconds for a picture from the cellar
PROTOCOL, FLOW, COMPRESSION, REFUSED, CALM, SIZE = 1, 3, 9, 7, 11, 6
PUSH_PROMISE = 5


class Problem(Exception):
    """The whole connection has to end, with this code."""


class Connection:
    def __init__(self, sock, counted):
        self.sock, self.counted = sock, counted
        self.book, self.answers, self.sender = Codebook(), Codebook(0), Sender()
        self.open, self.jobs, self.newest, self.block = set(), {}, 0, None
        self.started = self.most_open = self.most_jobs = self.refused = 0

    def serve(self):
        buffer, self.sock_open = bytearray(), True
        self.sock.sendall(frame(SETTINGS, 0, 0, b"\0\x03" + AT_ONCE.to_bytes(4, "big")))
        try:
            greeted = False
            while self.sock_open:
                try:
                    self.sock.settimeout(0.02)            # listen only briefly, there are jobs to finish
                    data = self.sock.recv(65_536)
                    if not data:
                        return
                    buffer += data
                except socket.timeout:
                    pass
                self.sock.settimeout(5)                   # but be patient with a client that reads slowly
                if not greeted and len(buffer) >= 24:
                    if buffer[:24] != PREFACE:
                        return
                    del buffer[:24]
                    greeted = True
                if greeted:
                    for piece in cut(buffer):
                        self.take(*piece)
                    if len(buffer) >= 3 and int.from_bytes(buffer[:3], "big") > 16_384:
                        raise Problem(SIZE)               # don't wait for a piece that nobody may send
                self.finish_jobs()
        except Problem as problem:
            try:
                self.sock.sendall(frame(GOAWAY, 0, 0, self.newest.to_bytes(4, "big") + problem.args[0].to_bytes(4, "big")))
            except OSError:
                pass                                      # nobody is there any more
        except OSError:
            pass
        finally:
            self.sock.close()

    def take(self, kind, flags, stream, payload):
        if len(payload) > 16_384:
            raise Problem(SIZE)
        if self.block and (kind, stream) != (CONTINUATION, self.block[0]):
            raise Problem(PROTOCOL)                       # nothing may come between the parts of a header block
        if kind in (HEADERS, CONTINUATION):
            if kind == HEADERS:
                if stream % 2 == 0 or stream <= self.newest:
                    raise Problem(PROTOCOL)
                if flags & 8:                             # padding: its length in front, the padding at the end
                    if not payload or payload[0] >= len(payload):
                        raise Problem(PROTOCOL)
                    payload = payload[1:len(payload) - payload[0]]
                if flags & 32:
                    payload = payload[5:]                 # the old priority, read over
                self.newest, self.block = stream, [stream, b"", 0]
            elif not self.block:
                raise Problem(PROTOCOL)
            self.block[1] += payload
            self.block[2] += kind == CONTINUATION
            if len(self.block[1]) > 32_768 or self.block[2] > 8:          # a block without an end is refused, also one of empty parts
                raise Problem(CALM)
            if flags & END_HEADERS:
                block, self.block = self.block[1], None
                try:
                    self.order(stream, dict(decode(block, self.book)))    # decoded in every case, or the books differ
                except ValueError:
                    raise Problem(COMPRESSION) from None
        elif kind == RST_STREAM:
            if len(payload) != 4 or not stream or stream > self.newest:
                raise Problem(PROTOCOL)
            self.open.discard(stream)                     # the stream is closed, its job goes on
            self.sender.forget(stream)
        elif kind == WINDOW_UPDATE:
            step = int.from_bytes(payload, "big") & 0x7FFFFFFF
            if len(payload) != 4 or not step or stream > self.newest:
                raise Problem(PROTOCOL)
            if stream == 0 or stream in self.sender.windows:
                self.sender.more_room(stream, step)
            if max(self.sender.window, *self.sender.windows.values(), 0) > 0x7FFFFFFF:
                raise Problem(FLOW)
            self.send()
        elif kind == SETTINGS and not flags & ACK:
            if len(payload) % 6 or stream:
                raise Problem(PROTOCOL)
            for i in range(0, len(payload), 6):
                if payload[i:i + 2] == b"\0\x04":         # the first window of each stream, also of those that are open
                    size = int.from_bytes(payload[i + 2:i + 6], "big")
                    if size > 0x7FFFFFFF:
                        raise Problem(FLOW)
                    for n in self.sender.windows:
                        self.sender.windows[n] += size - self.sender.stream_window
                    self.sender.stream_window = size
            self.sock.sendall(frame(SETTINGS, ACK, 0))
            self.send()
        elif kind == PING:
            if stream or len(payload) != 8:
                raise Problem(PROTOCOL if stream else SIZE)
            if not flags & ACK:
                self.sock.sendall(frame(PING, ACK, 0, payload))
        elif kind == PUSH_PROMISE or kind == DATA and not 0 < stream <= self.newest:
            raise Problem(PROTOCOL)                       # only a server may promise, and content needs a request
        elif kind == DATA and payload:                    # we read no bodies, but the line stays open for the others
            self.sock.sendall(frame(WINDOW_UPDATE, 0, 0, len(payload).to_bytes(4, "big")))
        elif kind == GOAWAY:
            self.sock_open = False                        # kinds that nobody knows are read over, as the standard demands

    def order(self, stream, fields):
        busy = len(self.open | self.jobs.keys()) if self.counted else len(self.open)      # the whole cure: work counts too, not only open streams
        if busy >= AT_ONCE:
            self.refused += 1
            if self.refused > REFUSALS:
                raise Problem(CALM)
            self.sock.sendall(frame(RST_STREAM, 0, stream, REFUSED.to_bytes(4, "big")))
            return
        self.open.add(stream)
        path = fields.get(":path", "")
        self.jobs[stream] = (time.monotonic() + (WORK if path == "/photos/13" else 0), path)
        self.started += 1
        self.most_open, self.most_jobs = max(self.most_open, len(self.open)), max(self.most_jobs, len(self.jobs))

    def finish_jobs(self):
        for stream, (ready, path) in list(self.jobs.items()):
            if ready > time.monotonic():
                continue
            del self.jobs[stream]
            if stream in self.open:
                body = PAGES.get(path)
                fields = [(":status", "200" if body is not None else "404"), ("content-type", "text/plain")]
                self.sock.sendall(frame(HEADERS, END_HEADERS, stream, b"\x20" + encode(fields, self.answers)))
                self.sender.answer(stream, body if body is not None else b"no such picture")
        self.send()

    def send(self):
        for stream, piece, last in self.sender.pieces():
            self.sock.sendall(frame(DATA, END_STREAM if last else 0, stream, piece))
            if last:
                self.open.discard(stream)
                self.sender.forget(stream)


def listen(counted, port=0):
    door, connections = socket.create_server(("127.0.0.1", port)), []

    def welcome():
        while True:
            connections.append(Connection(door.accept()[0], counted))
            threading.Thread(target=connections[-1].serve, daemon=True).start()

    threading.Thread(target=welcome, daemon=True).start()
    return door.getsockname()[1], connections


def knock(port):
    sock = socket.create_connection(("127.0.0.1", port), timeout=5)
    sock.sendall(PREFACE + frame(SETTINGS, 0, 0))
    return sock


def frames_from(sock, until):
    buffer = bytearray()
    while True:
        data = sock.recv(65_536)
        if not data:
            return
        buffer += data
        for piece in cut(buffer):
            yield piece
            if until(*piece):
                return


def ana():
    port, _ = listen(True)
    sock, mine, theirs = knock(port), Codebook(), Codebook()
    sock.sendall(b"".join(frame(HEADERS, END_HEADERS | END_STREAM, stream, encode(request(path), mine))
                          for stream, path in ((1, "/catalog"), (3, "/photos/42"))))
    baskets = {1: b"", 3: b""}
    for kind, flags, stream, payload in frames_from(sock, lambda kind, flags, stream, _: kind == DATA and stream == 1 and flags & END_STREAM):
        if kind == HEADERS:
            print(f"stream {stream}: {dict(decode(payload, theirs))}")
        if kind == DATA:
            baskets[stream] += payload
            if flags & END_STREAM:
                print(f"stream {stream}: complete, {len(baskets[stream]):,} bytes, {baskets[stream][:7]}. The other basket holds {len(baskets[4 - stream]):,}")
            for n in (0, stream):                         # read, so there's room again
                if payload:
                    sock.sendall(frame(WINDOW_UPDATE, 0, n, len(payload).to_bytes(4, "big")))


def flood(counted, take_back=lambda n: frame(RST_STREAM, 0, n, b"\0\0\0\x08")):
    port, connections = listen(counted)
    sock, book, orders = knock(port), Codebook(), 1_000
    wave = b"".join(frame(HEADERS, END_HEADERS | END_STREAM, n, encode(request("/photos/13"), book)) + take_back(n)
                    for n in range(1, 2 * orders, 2))
    goodbye = None
    try:
        sock.sendall(wave + frame(PING, 0, 0, b"finished"))
        for kind, flags, _, payload in frames_from(sock, lambda kind, *_: kind in (PING, GOAWAY)):
            goodbye = int.from_bytes(payload[4:8], "big") if kind == GOAWAY else None
    except OSError:                                       # the server may hang up while we still talk
        pass
    c = connections[0]
    print(f"{orders:,} orders, each taken back at once, in {len(wave):,} bytes")
    print(f"open streams at once:  {c.most_open}")
    print(f"pictures looked for:   {c.started}, at the same time {c.most_jobs}")
    print(f"refused:               {c.refused}, " + ("the line stays open" if not c.refused else "then GOAWAY with code 11 (ENHANCE_YOUR_CALM)"))
    return c


if __name__ == "__main__":
    what = sys.argv[1:] or ["ana"]
    if what[0] == "ana":
        ana()
    elif what[0] == "flood":
        flood(what[1:] == ["counted"])
    elif what[0] == "node":
        node = shutil.which("node", path=os.environ.get("PATH", "") + ":/opt/homebrew/bin:/usr/local/bin") or sys.exit("Node.js isn't installed")
        subprocess.run([node, "partner.mjs", f"http://127.0.0.1:{listen(True)[0]}"], cwd=pathlib.Path(__file__).parent, timeout=20, check=True)
    elif what[0] == "serve":
        print(f"http://127.0.0.1:{listen(True, int(what[1]) if what[1:] else 8052)[0]}/photos/42, stop with Ctrl+C", flush=True)
        try:
            time.sleep(3600)
        except KeyboardInterrupt:
            pass
