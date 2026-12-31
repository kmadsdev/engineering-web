# The answers to the exercises. Run: python3 answers.py 1 (or 2, 3, 4)
import sys
import step5
from step1 import END_HEADERS, END_STREAM, HEADERS, RST_STREAM, WINDOW_UPDATE, cut, frame
from step3 import Codebook, decode, encode, request


def one():
    for kind, flags, stream, payload in cut(bytearray.fromhex("000004 08 00 00000000 00004000")):
        assert (kind, stream) == (WINDOW_UPDATE, 0)
        print(f"type {kind} is WINDOW_UPDATE, stream {stream} is the whole connection: room for {int.from_bytes(payload, 'big'):,} bytes more")


if sys.argv[1:] == ["1"]:
    one()


def two():
    book = Codebook()
    decode(encode(request("/photos/42"), book), Codebook())
    for name, value in decode(bytes.fromhex("82 87 c0 84 bf be"), book):
        print(f"{name}: {value}")


if sys.argv[1:] == ["2"]:
    two()


def three():
    need = 100e6 / 8 * 0.2
    print(f"on the way at 100 Mbit/s and 200 ms: {need:,.0f} bytes")
    print(f"a receiver that reports only after half its window: {2 * need:,.0f} bytes to be safe")
    print(f"with 65,535 bytes the line is {65_535 / need:.1%} full at best")


if sys.argv[1:] == ["3"]:
    three()


class Polite(step5.Connection):
    """Resets the stream itself when somebody opens a window by 0, as the standard asks for."""
    def take(self, kind, flags, stream, payload):
        if kind == WINDOW_UPDATE and stream in self.jobs and payload == b"\0\0\0\0":
            self.open.discard(stream)
            self.sender.forget(stream)
            self.sock.sendall(frame(RST_STREAM, 0, stream, b"\0\0\0\x01"))
        elif not (kind == WINDOW_UPDATE and stream):
            super().take(kind, flags, stream, payload)


def four():
    step5.Connection = Polite
    for counted in (False, True):
        print("counts the work:" if counted else "counts the open streams:")
        c = step5.flood(counted, lambda n: frame(WINDOW_UPDATE, 0, n, b"\0\0\0\0"))
        assert c.most_jobs == (100 if counted else 1000)


if sys.argv[1:] == ["4"]:
    four()
