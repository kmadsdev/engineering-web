# Step 5: another link below. Real datagrams through this computer's own network code.
# Run: python3 step5.py
import socket
from step1 import novel, same
from step2 import Transport


class Datagrams:
    """The same one promise as Mail: carry(cards) brings some of them to the other side."""

    def __init__(self, lose_every=60):
        self.count, self.lose_every = 0, lose_every
        self.inbox = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        self.inbox.bind(("127.0.0.1", 0))
        self.inbox.settimeout(0.2)
        self.outbox = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

    def carry(self, cards):
        arrived = []
        for card in cards:
            self.count += 1
            if self.count % self.lose_every == 17:
                continue                            # lost on the way
            self.outbox.sendto(card, self.inbox.getsockname())
            try:
                arrived.append(self.inbox.recv(2048))
            except socket.timeout:
                pass                                # really lost: no answer, no complaint
        return arrived


if __name__ == "__main__":
    text = novel()
    result = Transport(Datagrams()).send(text)      # Transport hasn't changed by one letter
    print("the same novel:", same(text, result))
