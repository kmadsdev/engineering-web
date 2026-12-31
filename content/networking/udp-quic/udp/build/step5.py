# A server that anybody can use as a slingshot, and the word that stops it. Run: python3 step5.py
import hashlib
import hmac
import os
import socket
import time

from step1 import mailbox

SECRET, SHEETS, SHEET = os.urandom(32), 60, b"S" * 200
WORD = 16                                                   # length of the word, in hex digits


def word_for(address, slot):
    """Computed from the address, so the server has to remember nobody."""
    return hmac.new(SECRET, f"{address[0]}:{address[1]}:{slot}".encode(), hashlib.sha256).hexdigest()[:WORD].encode()


def trusting(question, address):
    return [SHEET] * SHEETS if question.startswith(b"LIST") else []


def careful(question, address, now=None):
    slot = int(time.time() if now is None else now) // 30   # a word is good for 30 to 60 s
    if not question.startswith(b"LIST "):
        return []
    said = question[5:5 + WORD]
    if any(hmac.compare_digest(said, word_for(address, s)) for s in (slot, slot - 1)):
        return [SHEET] * SHEETS
    answer = b"WORD " + word_for(address, slot)
    return [answer] if len(question) >= len(answer) else []  # never more bytes than came in


def ask(server, rule, client, question):
    """One question from the client's mailbox, and everything that lands there because of it."""
    client.sendto(question, server.getsockname())
    data, address = server.recvfrom(2048)
    for answer in rule(data, address):
        server.sendto(answer, address)                      # to whoever is written on the note
    client.settimeout(0.1)
    got = []
    try:
        while True:
            got.append(client.recvfrom(2048)[0])
    except socket.timeout:                                  # nothing more within 0.1 s
        return got


def show(label, question, got):
    print(f"{label:34}{len(question):4} bytes in  {len(got):3} datagrams, {sum(map(len, got)):6} bytes out")


if __name__ == "__main__":
    nerys, dunnes, anton = mailbox(), mailbox(), mailbox()
    blank = b"LIST ".ljust(5 + WORD, b".")                  # filled up to the length of the answer
    short = b"LIST "                                        # the right form, but shorter than any answer
    forged = b"LIST"                                        # sent from the Dunnes' own mailbox: to Nerys it looks the same
    show("trusting, forged question", forged, ask(nerys, trusting, dunnes, forged))
    show("careful,  forged, short", short, ask(nerys, careful, dunnes, short))
    show("careful,  forged, filled up", blank, ask(nerys, careful, dunnes, blank))
    first = ask(nerys, careful, anton, blank)
    show("careful,  Anton asks", blank, first)
    second = b"LIST " + first[0][5:]
    show("careful,  Anton with his word", second, ask(nerys, careful, anton, second))
    show("careful,  Anton's word, forged", second, ask(nerys, careful, dunnes, second))
