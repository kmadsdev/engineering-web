# Step 4: nobody sends more than the other side has room for. Run: python3 step4.py arrival (or: python3 step4.py reading)
import sys
from collections import deque

FIRST_WINDOW, LARGEST_PIECE = 65_535, 16_384


class Sender:
    def __init__(self, window=FIRST_WINDOW, stream_window=FIRST_WINDOW):
        self.window, self.stream_window = window, stream_window
        self.windows, self.waiting = {}, deque()          # one window per stream, and the answers that wait

    def answer(self, stream, body):
        self.windows.setdefault(stream, self.stream_window)
        self.waiting.append((stream, body))

    def forget(self, stream):
        self.windows.pop(stream, None)
        self.waiting = deque(answer for answer in self.waiting if answer[0] != stream)

    def more_room(self, stream, count):                   # WINDOW_UPDATE. Stream 0 is the whole connection
        if stream:
            self.windows[stream] += count
        else:
            self.window += count

    def pieces(self):
        """In turn, one piece of each answer whose two windows are open."""
        blocked = 0
        while self.waiting and blocked < len(self.waiting):
            stream, body = self.waiting.popleft()
            size = min(len(body), LARGEST_PIECE, self.window, self.windows[stream])
            if body and size <= 0:
                blocked += 1
                self.waiting.append((stream, body))
                continue
            blocked = 0
            self.window, self.windows[stream] = self.window - size, self.windows[stream] - size
            if body[size:]:
                self.waiting.append((stream, body[size:]))
            yield stream, body[:size], not body[size:]


def play(open_again):
    """Ben (1) orders the catalog and goes to lunch without reading it. Then Ana (3) asks for her three words."""
    sender, unread = Sender(), 0
    sender.answer(1, bytes(1_638_400))
    for body in (None, b"a cat"):
        if body:
            sender.answer(3, body)
        for stream, piece, last in sender.pieces():
            if stream == 1:
                unread += len(piece)
            if stream == 3 or open_again == "arrival":    # room for the whole line again as soon as a piece is here
                sender.more_room(0, len(piece))
            print(f"stream {stream}: {len(piece):6,} bytes, line {sender.window:6,} left, stream {sender.windows[stream]:6,} left" + (", complete" if last else ""))
    print(f"unread in Ben's basket: {unread:,} bytes. Still waiting: {[stream for stream, _ in sender.waiting]}")


if __name__ == "__main__":
    play(sys.argv[1] if len(sys.argv) > 1 else "arrival")
