# What the graphs show, computed with the sender programs of build/.
# Run: python3 graphs.py loss | queue | start | margin | far | ribbon | mill
import os, random, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "build"))
from step1 import Line, HOME, MILL
from step2 import Reno
from step3 import Cubic
from step4 import Bbr
from step5 import share
from formulas import reno_window, cubic_window

class Leaky(Line):                            # loses packets by chance, not because it is full
    chance, dice = 0.0, None
    def arrive(self, sender, number):
        if self.dice.random() >= self.chance:
            super().arrive(sender, number)

class Careful(Cubic):                         # CUBIC with the delay test of HyStart
    least = calm = float("inf")
    seen = ends = 0
    def news(self, number, lost):
        self.least = min(self.least, self.trip)
        if number > self.ends:
            self.ends, self.seen, self.calm = self.sent, 0, float("inf")
        self.seen, self.calm = self.seen + 1, min(self.calm, self.trip)
        late = self.least + min(0.016, max(0.004, self.least / 8))
        if self.window < self.limit == float("inf") and self.window >= 16 and self.seen >= 8 and self.calm >= late:
            self.left = (self.line.now, self.window)
            self.limit = self.top = self.window
            self.K, self.start, self.reno = 0.0, self.line.now, self.window
        super().news(number, lost)

def speed(sender, seconds):
    return sender.done * 1448 * 8 / seconds / 1e6

def loss_rows(seconds=30):
    rows = []
    for p in (0.0001, 0.001, 0.01, 0.05, 0.15):
        row = [p, min(47.1, reno_window(p) * 1448 * 8 / 0.04 / 1e6), min(47.1, cubic_window(p, 0.04) * 1448 * 8 / 0.04 / 1e6)]
        for kind in (Reno, Cubic, Bbr):
            line = Leaky(**HOME)
            line.chance, line.dice = p, random.Random(1986)
            sender = kind(line)
            line.run(seconds)
            row.append(speed(sender, seconds))
        rows.append(row)
    return rows

def queue_rows():
    rows = []
    for bdp in (0.25, 1, 2, 4, 8):
        room = round(162.5 * bdp)
        speeds, line, _ = share([Cubic, Bbr], room)
        rows.append((bdp, room, *speeds, line.dropped))
    return rows

if __name__ == "__main__":
    job = sys.argv[1:]
    if job == ["loss"]:
        print("lost by chance   Reno: formula, run   CUBIC: formula, run   BBR v1: run   (Mbit/s)")
        for p, rf, cf, r, c, b in loss_rows():
            print(f"{p:13.2%} {rf:14.1f} {r:6.1f} {cf:15.1f} {c:6.1f} {b:13.1f}")
    elif job == ["queue"]:
        print("queue in BDP   packets   CUBIC   BBR v1 (Mbit/s)   BBR's share     lost")
        for bdp, room, c, b, lost in queue_rows():
            print(f"{bdp:12} {room:9} {c:7.1f} {b:8.1f} {b / (b + c):21.0%} {lost:8,}")
    elif job == ["start"]:
        print("                   slow start ends     lost in 3 s   arrived in 3 s")
        for name, kind in (("without a test", Cubic), ("with HyStart", Careful)):
            line = Line(**HOME)
            sender = kind(line)
            line.run(3)
            at, window = getattr(sender, "left", None) or next((t, w0) for (t0, w0, _), (t, w, _) in zip(sender.log, sender.log[1:]) if w < w0)
            print(f"{name:15} {at * 1000:6.0f} ms at {window:5.0f} {line.dropped:14,} {sender.done * 1448 / 1e6:13.1f} MB")
    elif job == ["margin"]:
        for margin in (0.99, 1.0):
            line = Line(**HOME)
            sender = type("B", (Bbr,), {"MARGIN": margin})(line)
            line.run(60)
            trips = [trip for t, _, trip in sender.log if t > 2]
            print(f"pace {margin:.2f} of the measured rate: {speed(sender, 60):.1f} Mbit/s, round trip {1000 * sum(trips) / len(trips):.0f} ms on average")
    elif job == ["far"]:
        print("queue of 162 packets     seconds   near, 40 ms   far, 200 ms    ratio")
        for name, kind, seconds in (("Reno", Reno, 100), ("CUBIC", Cubic, 500)):
            speeds, _, _ = share([kind, type("Far", (kind,), {"way": 0.200})], 162, seconds, 50)
            print(f"{name:24} {seconds:7} {speeds[0]:13.1f} {speeds[1]:13.1f} {speeds[0] / speeds[1]:8.1f}")
    elif job == ["ribbon"]:                   # the marking line of exercise 3, shared with a BBR that ignores marks
        import contextlib, io
        with contextlib.redirect_stdout(io.StringIO()):
            from answer3 import Marking, Reader
        for place, kind in ((Line, Reno), (Marking, Reader)):
            line = place(**HOME)
            a, b = kind(line), Bbr(line)
            line.run(60)
            before = a.done, b.done
            line.run(240)
            print(f"{place.__name__:8} Reno {speed(a, 180) - before[0] * 1448 * 8 / 180e6:.1f}, BBR {speed(b, 180) - before[1] * 1448 * 8 / 180e6:.1f} Mbit/s, {line.dropped} lost")
    elif job == ["mill"]:                     # Carmen and Esteban with whole baskets, half a day after the first four hours
        for room in (20, 1):
            line = Line(**{**MILL, "room": room})
            a, b = Reno(line, 2), Bbr(line, 2)
            line.run(15000)
            before = a.done, b.done
            line.run(60000)
            a, b = a.done - before[0], b.done - before[1]
            print(f"{room:2} places: Carmen {a / (a + b):.0%}, Esteban {b / (a + b):.0%}")
    else:
        sys.exit("python3 graphs.py loss | queue | start | margin | far | ribbon | mill")
