# Exercise 4: the network is down. Two exits check signed tickets, and one ticket is copied.
import hashlib
import hmac

KEY = b"an example, a real key is random"


def tag(body):
    return hmac.new(KEY, body.encode(), hashlib.sha256).digest()[:16].hex()


class OfflineExit:
    def __init__(self):
        self.left = set()                                 # the tickets that left here

    def let_out(self, paper):
        body, _, given = paper.rpartition("|")
        if not hmac.compare_digest(given.encode(), tag(body).encode()): return "not our ticket"
        if body in self.left: return "used here before"
        self.left.add(body)
        return "barrier up"


body = "central|1042|2|2026-11-01T05:50:00Z"
paper, east, west = body + "|" + tag(body), OfflineExit(), OfflineExit()
print("east:", east.let_out(paper), "/ again:", east.let_out(paper), "/ other hour:", east.let_out(paper.replace("05:50", "06:50")))
print("west, with a copy:", west.let_out(paper))
print("after the outage, in both lists:", [b.split("|")[1] for b in east.left & west.left])
