# Step 1: who gets a vote? Five servers, no network and no clock yet.
class Server:
    CHECK_LOG = True                                  # step 5 switches this rule off

    def __init__(self, name):
        self.name, self.term, self.voted_for = name, 7, "S1"
        self.log = [(0, "")] + [(7, "old")] * 80      # (term, command), entries 1 to 80

    def last(self):
        return self.log[-1][0], len(self.log) - 1     # term and index of the last entry

    def vote(self, term, candidate, last):
        if term > self.term:                          # a new term: the vote is free again
            self.term, self.voted_for = term, None
        if term < self.term or self.voted_for not in (None, candidate):
            return False
        if self.CHECK_LOG and last < self.last():     # its log is older than mine
            return False
        self.voted_for = candidate
        return True


if __name__ == "__main__":
    servers = {name: Server(name) for name in ("S1", "S2", "S3", "S4", "S5")}
    for name in ("S1", "S2", "S3"):
        servers[name].log.append((7, "ana -100"))     # entry 81 reached three of them
    for term, name in ((8, "S4"), (9, "S3")):         # S1 can't be reached any more
        last = servers[name].last()
        yes = [s for s in ("S2", "S3", "S4", "S5") if servers[s].vote(term, name, last)]
        print(f"term {term}: {name} offers {last}, yes from {' '.join(yes)}: {len(yes)} of 5")
