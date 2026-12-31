"""The board and the ticket as the garage stores them.   Run: python3 payload.py words     (or: ticket)"""
import hashlib
import hmac
import sys

sys.path.insert(0, __file__.rsplit("/", 1)[0] + "/build" if "/" in __file__ else "build")
from step1 import all_spots

ONES = (1 << 64) - 1
KEY = b"key of garage central, 32 bytes!"                  # an example: a real one is random and secret


def words(number):
    return [number >> 64 * w & ONES for w in range(8)]


def show_words():
    spots, free, compact, large = all_spots(), 0, 0, 0
    for n, (name, size, permit) in enumerate(spots):
        if size == 1 and not permit: compact |= 1 << n
        if size == 2 and not permit: large |= 1 << n
        if size != 1 or permit or name == "L2-117": free |= 1 << n      # 19:02: one compact spot is left
    print("word  spots      free at 19:02     & compact, no permit")
    for w, (all_free, usable) in enumerate(zip(words(free), words(free & compact))):
        print(f"{w:3}   {w * 64:3} to {min(499, w * 64 + 63):3} {all_free:016x}  {usable:016x}")
    for who in ("Thabo", "Bilal"):
        pool = compact if free & compact else large
        w, old = next((w, v) for w, v in enumerate(words(free & pool)) if v)
        bit = (old & -old).bit_length() - 1
        new = old & old - 1
        print(f"{who}: word {w}, w = {old:016x}, w & (w - 1) = {new:016x}, bit {bit}: spot {w * 64 + bit}, {spots[w * 64 + bit][0]}")
        free &= ~(1 << w * 64 + bit)


def sign(body):
    return hmac.new(KEY, body.encode(), hashlib.sha256).digest()[:16].hex()


def genuine(text):
    body, _, tag = text.rpartition("|")
    return hmac.compare_digest(tag.encode(), sign(body).encode())


def show_ticket():
    body = "central|1042|2|2026-11-01T05:50:00Z"
    ticket = body + "|" + sign(body)
    print(ticket, " ", len(ticket), "characters")
    forged = ticket.replace("05:50", "06:50")
    print("genuine:", genuine(ticket), "  an hour later written on it:", genuine(forged), "  cut:", genuine(ticket[:-1]), "  empty:", genuine(""))


if __name__ == "__main__":
    calls = {"words": show_words, "ticket": show_ticket}
    if len(sys.argv) != 2 or sys.argv[1] not in calls:
        sys.exit("Say which one: python3 payload.py words, or: python3 payload.py ticket")
    calls[sys.argv[1]]()
