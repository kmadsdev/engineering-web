# The office as a model without threads: who talks when, with 8 booths, 5 minutes of talking and 45 of music.
# Run: python3 office.py monday | wednesday     (1 minute of the scene is 1 ms in the computer)
import heapq
import sys

TALK, MUSIC, BOOTHS, TRAY = 5, 45, 8, 100


def day(files, first, most):
    """All files come at minute 0. `first` clerks begin, the tray holds 100, then more clerks up to `most`."""
    hand = list(range(1, min(files, first) + 1))
    tray = list(range(first + 1, min(files, first + TRAY) + 1))
    hand += range(first + TRAY + 1, min(files, most + TRAY) + 1)
    booths, clerks = [0] * BOOTHS, []
    talk = {}

    def begin(file, now):
        free = heapq.heappop(booths)
        talk[file] = max(now, free)
        heapq.heappush(booths, talk[file] + TALK)
        heapq.heappush(clerks, talk[file] + TALK + MUSIC)

    for file in hand:
        begin(file, 0)
    for file in tray:
        begin(file, heapq.heappop(clerks))
    return talk, files - len(talk)


def end(talk):
    return max(talk.values()) + TALK + MUSIC


def monday():
    print("clerks   100 files done after")
    for clerks in 8, 16, 40, 80, 300:
        talk, _ = day(100, clerks, clerks)
        print(f"{clerks:6}   {end(talk):4} minutes")
    fast = -(-100 // 8) * (TALK / 2 + MUSIC)
    print(f"8 clerks who talk twice as fast: {fast:g} minutes")
    assert end(day(100, 8, 8)[0]) == 13 * 50 == 650
    assert end(day(100, 80, 80)[0]) == 12 * 5 + 50 == 110


def wednesday():
    for name, first in ("eight first, helpers when the tray is full", 8), ("all eighty from the start", 80):
        talk, no = day(181, first, 80)
        print(name)
        for file in 1, 9, 80, 108, 109, 180:
            print(f"  file {file:3}: talks at minute {talk[file]:3}, done at {talk[file] + 50:3}")
        print(f"  refused: {no}, last one done at {end(talk)}")
    late, _ = day(181, 8, 80)
    assert late[109] == 5 and late[9] == 50 and end(late) == 160


if __name__ == "__main__":
    if sys.argv[1:] not in (["monday"], ["wednesday"]):
        sys.exit("usage: python3 office.py monday | wednesday")
    globals()[sys.argv[1]]()
