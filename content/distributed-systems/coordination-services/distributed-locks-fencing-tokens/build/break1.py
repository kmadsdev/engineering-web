# Break it 1: whoever is done takes down the slip that hangs there, without reading it.
# Five workers want the same file. Everybody needs 4 s, a slip lasts 10 s, and A oversleeps once.
# Run: python3 break1.py         blind release
#      python3 break1.py own     release only your own number
#      python3 break1.py late    blind release, and the number comes only with the write
import heapq, sys
from step1 import Locks
from step3 import CheckingStore


class BlindLocks(Locks):
    def release(self, name, number):
        return self.held.pop(name, None) is not None


def play(kind, show_first=True):
    now = [0.0]
    board, store = kind(lease=10, clock=lambda: now[0]), CheckingStore()
    waiting, inside, most, result = list("BCDE"), {}, 0, []
    events = [(0.0, 0, "try", "A"), (10.0, 1, "try", None)]
    while events:
        now[0], _, what, who = heapq.heappop(events)
        if what == "try" and (who or waiting):
            who = who or waiting[0]
            number = board.acquire("file-42", who)
            if number:
                if who in waiting:
                    waiting.remove(who)
                if show_first:
                    store.show("file-42", number)   # as in step 4
                inside[who] = number
                print(f"{now[0]:4.0f} s  {who} gets {number}.   Inside: {' and '.join(inside)}")
                heapq.heappush(events, (12.0 if who == "A" else now[0] + 4, number, "done", who))
        if what == "done":
            number = inside.pop(who)
            answer = store.write("file-42", f"version of {who}", number)
            result.append((who, answer))
            print(f"{now[0]:4.0f} s  {who} writes with {number}: {answer}")
            board.release("file-42", number)
            heapq.heappush(events, (now[0], 99, "try", None))      # the next one in line looks at the board
        most = max(most, len(inside))
    return result, most


if __name__ == "__main__":
    result, most = play(Locks if "own" in sys.argv[1:] else BlindLocks, "late" not in sys.argv[1:])
    print(f"stored: {', '.join(w for w, a in result if a == 'stored')}")
    assert len(result) == 5
