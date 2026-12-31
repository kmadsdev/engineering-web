"""19:02 at two gates, moment by moment. Set: a claim and its commit take 5 ms, the printer one second.
Run: python3 slow.py gap     (or: lock, or: close, where Bilal presses 2 ms after Thabo)"""
import heapq
import sys

COMMIT, PRINT = 5, 1000                                    # milliseconds


def evening(kind, bilal):
    board, held, out = ["L2-117", "L1-133"], [], []

    def say(now, who, what):
        out.append((now, who, what, "yes" if "L2-117" in board else "no"))

    def gate(who):
        now = yield 0
        if kind == "gap":
            spot = board[0]
            say(now, who, f"looks: {spot} is free, starts printing")
            now = yield PRINT
            if spot in board: board.remove(spot)
            say(now, who, f"crosses {spot} off, hands out the paper")
            return
        if held: say(now, who, "finds the lock taken, waits")
        while held: now = yield held[0] - now              # until the other one is done
        held.append(now + COMMIT)
        spot = board.pop(0)
        say(now, who, f"takes the lock, looks, takes {spot}")
        now = yield COMMIT
        held.clear()
        say(now, who, "it's on disk: lets go of the lock, starts printing")
        now = yield PRINT
        say(now, who, f"hands out the paper for {spot}")

    turns = [(0, 0, gate("Thabo")), (bilal, 1, gate("Bilal"))]
    for _, _, machine in turns: next(machine)
    while turns:
        now, order, machine = heapq.heappop(turns)
        try:
            heapq.heappush(turns, (now + machine.send(now), order, machine))
        except StopIteration:
            pass
    return out


if __name__ == "__main__":
    modes = {"gap": ("gap", 400), "lock": ("lock", 400), "close": ("lock", 2)}
    if len(sys.argv) != 2 or sys.argv[1] not in modes:
        sys.exit("Say which one: python3 slow.py gap | lock | close")
    print("    ms  gate of  what it does                                         L2-117 on the board")
    for now, who, what, there in evening(*modes[sys.argv[1]]):
        print(f"{now:6,}  {who:7}  {what:51}  {there}")
