# Break it: the note is safe, the tray isn't open for ever. The broker closes it after 15 minutes.
from step1 import coins

LIMIT = 15 * 60                                      # seconds, the broker's transaction timeout

class Broker:
    def __init__(self):
        self.trays, self.topic = {}, []
    def write(self, name, rows, now):
        self.trays[name] = ("open", rows, now)
    def commit(self, name, now):
        state, rows, since = self.trays[name]
        if state == "open" and now - since > LIMIT:
            state = "aborted"                        # nobody asked for it: the broker cleaned up
        elif state == "open":
            state = "committed"
            self.topic += rows
        self.trays[name] = (state, rows, since)
        return state

def night(minutes_down, repair, crashes=1):
    broker, now = Broker(), 0
    broker.write("tray 43", coins[4200:4300], now)   # row 43 is written, but nobody may read it yet
    note = {"place": 4300, "tray": "tray 43"}        # the checkpoint is complete ...
    now += minutes_down * 60                         # ... and the job dies before it can say "commit"
    for start in range(crashes):                     # it starts, and with crashes=2 it dies again after the repair
        state = broker.commit(note["tray"], now)     # finish what the note promises
        if state != "committed" and repair:
            again = f"tray 43, attempt {start + 2}"
            broker.write(again, coins[4200:4300], now)    # read row 43 once more from the source
            if repair == "noted":
                note = {"place": 4300, "tray": again}     # first the note, then the commit
            broker.commit(again, now)
    broker.write("tray 44", coins[4300:4400], now)
    broker.commit("tray 44", now)
    return len(broker.topic), sum(broker.topic) - sum(coins[4200:4400])

if __name__ == "__main__":
    for text, args in (("down for 10 min, goes on", (10, None)), ("down for 20 min, goes on", (20, None)),
                       ("20 min, writes row 43 again", (20, "quick")), ("the same, and a second crash", (20, "quick", 2)),
                       ("notes the new tray first, second crash", (20, "noted", 2))):
        n, off = night(*args)
        print(f"{text:39} {n} results visible, 200 are right. Sum off by {off / 100:+.2f}")
